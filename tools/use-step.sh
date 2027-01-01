#!/usr/bin/env bash
# Put one of a chapter's steps on the test site.
#
# Usage: tools/use-step.sh <chapter> <step>
#   e.g. tools/use-step.sh 02 01      (or the full name: 01-commerce)
#        tools/use-step.sh start      (back to the site before Chapter 2)
#
# A step folder mirrors the site's project folder, and holds what the step
# changes, as the site is at the end of that step:
#
#   code/chapterNN/steps/NN-name/composer.json, composer.lock
#   code/chapterNN/steps/NN-name/config/sync/        (all of the configuration)
#   code/chapterNN/steps/NN-name/patches/
#   code/chapterNN/steps/NN-name/web/modules/custom/
#   code/chapterNN/steps/NN-name/web/themes/custom/
#
# The test site is a DDEV project outside this repository (tools/setup.sh).
# DDEV only mounts a project's own folder into its container, so the files are
# copied. The configuration folder is replaced as a whole (rsync --delete).
# A step only has Composer files, patches, custom code, the settings files and
# the .gitignore when it changes them: those come from the newest step, up to this one, that has them (then
# `composer install`, when the Composer files changed). Then the configuration is imported
# (`dr config:import`), and the caches rebuilt.
#
# The configuration import deletes anything the step's configuration doesn't
# have. That's what we want on this throwaway test site, and never what you
# want on a real one without checking `dr config:status` first.
#
# Content (the store, products, orders) isn't configuration, and an import
# can't bring it. A step that adds content has a content.php, which this script
# runs after the import (`dr php:script`). Each content.php only adds what's
# missing, so running a step again changes nothing. It adds that step's
# content only: a step from a later chapter doesn't bring the content of the
# chapters before it.
#
# The site's path can be changed with SITE_DIR (or BASE, as in setup.sh).
set -euo pipefail

cd "$(dirname "$0")/.."
REPO=$(pwd)
BASE=${BASE:-$(dirname "$REPO")}
SITE_DIR=${SITE_DIR:-$BASE/dunmore-and-daughters}

if [[ ! -d "$SITE_DIR/web" ]]; then
  echo "The test site isn't at $SITE_DIR (run tools/setup.sh, or set SITE_DIR)" >&2
  exit 1
fi

if [[ "${1:-}" == start ]]; then
  # Back to the beginning: the snapshot tools/setup.sh made, and start's
  # codebase. (Drupal won't uninstall a module while there's content for it,
  # such as the store, so going back with an import doesn't work.)
  copy() { rsync -a --no-times --checksum "$@"; }
  copy code/start/composer.json code/start/composer.lock code/start/.gitignore "$SITE_DIR/"
  chmod u+w "$SITE_DIR/web/sites/default" "$SITE_DIR"/web/sites/default/settings*.php 2>/dev/null || true
  copy code/start/web/sites/default/settings.php code/start/web/sites/default/settings.local.php "$SITE_DIR/web/sites/default/"
  copy --delete code/start/config/sync/ "$SITE_DIR/config/sync/"
  rm -rf "${SITE_DIR:?}/patches" "${SITE_DIR:?}/web/modules/custom" "${SITE_DIR:?}/web/themes/custom"
  cd "$SITE_DIR"
  ddev snapshot restore start
  ddev composer install --no-interaction
  ddev dr cache:rebuild
  echo "The test site is back at code/start (the snapshot 'start')"
  exit 0
elif [[ $# -ge 2 ]]; then
  step_dir=$(find "code/chapter$1/steps" -maxdepth 1 -type d -name "$2*" 2>/dev/null | sort | head -n 1)
  if [[ -z "$step_dir" ]]; then
    echo "No step matching '$2' in code/chapter$1/steps" >&2
    exit 1
  fi
else
  echo "Usage: tools/use-step.sh <chapter> <step>   or   tools/use-step.sh start" >&2
  exit 1
fi

# Every step's files have the same modification times, from the git checkout.
# Drupal caches parsed YAML (info and libraries files) and PHP caches compiled
# classes by path and modification time, so a copied file that keeps its time
# can look unchanged to them. --no-times gives each copied file the time of
# copying; --checksum compares contents.
copy() {
  rsync -a --no-times --checksum "$@"
}

# The steps in the book's order: code/start, then every chapter's steps.
all_steps() {
  echo code/start
  find code -path 'code/chapter*/steps/*' -maxdepth 3 -mindepth 3 -type d | sort
}
# The newest step, up to this one, that has the given file or folder: a step
# only carries the Composer files and custom code when it changes them.
latest_with() {
  local found=""
  while read -r dir; do
    [[ -e "$dir/$1" ]] && found=$dir
    [[ "$dir" == "$step_dir" ]] && break
  done < <(all_steps)
  echo "$found"
}

# Packages in the first composer.lock that the second one doesn't have.
removed_packages() {
  python3 -c '
import json, sys
names = lambda f: {p["name"] for p in json.load(open(f))["packages"]}
print(" ".join(sorted(names(sys.argv[1]) - names(sys.argv[2]))))' "$1" "$2"
}

composer_from=$(latest_with composer.json)
composer_changed=0
removes=""
if ! cmp -s "$REPO/$composer_from/composer.lock" "$SITE_DIR/composer.lock"; then
  composer_changed=1
  removes=$(removed_packages "$SITE_DIR/composer.lock" "$REPO/$composer_from/composer.lock")
fi
# Single files a step carries only when it changes them.
for file in .gitignore web/sites/default/settings.php web/sites/default/settings.local.php; do
  from=$(latest_with "$file")
  if [[ -n "$from" ]]; then
    mkdir -p "$(dirname "$SITE_DIR/$file")"
    chmod u+w "$(dirname "$SITE_DIR/$file")" "$SITE_DIR/$file" 2>/dev/null || true
    copy "$from/$file" "$SITE_DIR/$file"
  fi
done
for custom in patches web/modules/custom web/themes/custom; do
  from=$(latest_with "$custom")
  if [[ -n "$from" ]]; then
    mkdir -p "$SITE_DIR/$custom"
    copy --delete "$from/$custom/" "$SITE_DIR/$custom/"
  elif [[ -d "$SITE_DIR/$custom" ]]; then
    # No step up to this one has it: a later step's code goes.
    rm -rf "${SITE_DIR:?}/$custom"
  fi
done
copy --delete "$step_dir/config/sync/" "$SITE_DIR/config/sync/"

cd "$SITE_DIR"
# Going forward, Composer brings the new modules' code before the import
# installs them. Going back, the import uninstalls modules first, and then
# Composer removes their code: Drupal can't uninstall a module whose code is
# gone. (A step that both adds and removes packages would need both orders;
# the book has none. And Drupal won't uninstall a module while there's content
# for it: to go back past a step with content, use a DDEV snapshot, or
# `tools/use-step.sh start` and forward again.)
if [[ -n "$removes" ]]; then
  echo "Going back: uninstalling before Composer removes $removes"
  ddev dr config:import -y
fi
if [[ $composer_changed == 1 ]]; then
  copy "$REPO/$composer_from/composer.json" "$REPO/$composer_from/composer.lock" "$SITE_DIR/"
  ddev composer install --no-interaction
fi
# The web server's PHP can still run a class from the previous step; a graceful
# reload of PHP-FPM empties its opcache.
ddev exec 'killall -USR2 php-fpm' >/dev/null 2>&1 || true
ddev dr cache:rebuild
ddev dr config:import -y
if [[ -f "$REPO/$step_dir/content.php" ]]; then
  mkdir -p book-tools
  # The product data and images (data/products/) go along, for the steps
  # that make products: they read book-tools/products/.
  rsync -a --delete "$REPO/data/products/" book-tools/products/
  cp "$REPO/$step_dir/content.php" book-tools/step-content.php
  ddev dr php:script /var/www/html/book-tools/step-content.php
fi
ddev dr cache:rebuild
echo "The test site is now at $step_dir"
