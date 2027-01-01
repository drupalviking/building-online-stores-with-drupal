#!/usr/bin/env bash
# Build the book's test site, Dunmore & Daughters, from nothing.
#
# Usage: tools/setup.sh
#
# The site is made next to this book's folder, in ../dunmore-and-daughters,
# as a DDEV project. It's the site as Chapter 2 starts it: Drupal 11 with the
# Standard profile, Olivero and Claro, no Commerce yet. The book's steps
# (tools/use-step.sh) build the store on it from there.
#
# What you need: DDEV (with Docker or another container runtime it supports)
# and an internet connection: Composer downloads Drupal.
#
#   1. a new DDEV project (PHP 8.4, MariaDB) with code/start/'s composer.json
#      and composer.lock, and `composer install`: the same versions of Drupal
#      and Drush the book was written with;
#   2. settings.php with the configuration folder outside the web root
#      (config/sync/, next to web/);
#   3. Drupal installed from code/start/config/sync/ with tools/install.php,
#      so the site has the same UUIDs as the book's steps and their
#      configuration imports cleanly (Drush 15 has no site:install);
#   4. a DDEV snapshot called `start`.
#
# For the authors:
#   BASE=/some/folder   make the site somewhere else
#   SUFFIX=-test        add this to the DDEV project's name (the folder keeps
#                       its name), to build a second site next to the first
#
# An existing site is left alone: delete it first to rebuild it
# (ddev delete -O dunmore-and-daughters, then remove the folder).
# Log in with admin / 12345.
set -euo pipefail

cd "$(dirname "$0")/.."
REPO=$(pwd)
BASE=${BASE:-$(dirname "$REPO")}
PROJECT=dunmore-and-daughters
DIR=$BASE/$PROJECT

if ! command -v ddev >/dev/null; then
  echo "This script needs DDEV: see https://ddev.com." >&2
  exit 1
fi
if [[ -d "$DIR" ]]; then
  echo "$DIR already exists; leaving it as it is"
  exit 0
fi

echo "== $PROJECT in $DIR"
mkdir -p "$DIR"
cp code/start/composer.json code/start/composer.lock "$DIR/"
mkdir -p "$DIR/config"
cp -R code/start/config/sync "$DIR/config/sync"
mkdir -p "$DIR/book-tools"
cp tools/install.php "$DIR/book-tools/"

cd "$DIR"
ddev config --project-type=drupal11 --docroot=web --php-version=8.4 \
  --database=mariadb:11.8 --project-name="$PROJECT${SUFFIX:-}"
ddev start
ddev composer install --no-interaction

# DDEV makes settings.php on start (with its own settings.ddev.php for the
# database). The configuration folder goes outside the web root.
chmod u+w web/sites/default web/sites/default/settings.php
if ! grep -q "config/sync" web/sites/default/settings.php; then
  cat >> web/sites/default/settings.php <<'SETTINGS'

// The site's configuration, outside the web root (the book's steps import it).
$settings['config_sync_directory'] = '../config/sync';
SETTINGS
fi

ddev exec php book-tools/install.php --existing-config
ddev dr cache:rebuild
ddev snapshot --name=start
url=$(ddev describe -j | sed -n 's/.*"primary_url": *"\([^"]*\)".*/\1/p' | head -1)
cd "$REPO"
echo "Ready: $url (admin / 12345; DDEV snapshot 'start' is the site before Chapter 2)"
