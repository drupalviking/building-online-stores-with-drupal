# Installing Commerce and Setting Up the Store

Saoirse has cleared a corner of the stockroom for the web store: a desk, a laptop, and a box of her grandaunt Niamh's old price tickets, for luck. "So where do we start?" she asks. "With an empty site," we tell her, "and by the end of the day the store will exist. Nothing to sell yet, but it'll have a name, an address on Main Street and a currency, and Drupal will know it's a shop."

That's this chapter. We start from nothing and end with a store in the admin pages:

- A new Drupal 11 site in DDEV, built with Composer and installed in the browser.
- Drupal's new command-line tool, `dr`, and what happened to Drush.
- Settings for every computer: `settings.php` and `settings.local.php` in git, and the secrets outside it.
- The project in git.
- The site's country and the first day of the week, set before Commerce arrives (and why the order matters).
- Drupal Commerce with Composer: what comes with it, and what each part does.
- Commerce's modules: which we turn on now, and which wait for their own chapters.
- A first look around Commerce's admin pages.
- Currencies, store types and number formats, as much as the store needs to get started.
- The store itself: Dunmore & Daughters, Main Street, Clooraghan, County Clare.
- Commerce Kickstart, Commerce's ready-made starting point, and why we build by hand.
- How the book's code and test site work, if you want to jump ahead or start over.

If you've built Drupal sites before, the first part is familiar ground. Read it anyway: Drupal 11.5 changed the installer and the command line in ways that trip up old habits.

## A new Drupal site

We build the store on a new site, not on an existing one. Commerce can go on any Drupal site, and in your own work it often will, but a new site means your screens match ours, and nothing from another project gets in the way.

The site runs in **DDEV**, the local development environment we mentioned in the first chapter. DDEV runs the web server, PHP and the database in containers on your computer, so you don't install any of them yourself, and every reader gets the same setup. If you haven't installed DDEV yet, its documentation at ddev.com walks you through it for macOS, Windows and Linux. We used DDEV 1.25.6.

### The project and the codebase

Open a terminal, go to the folder where you keep your projects, and make a folder for the store:

```bash
mkdir dunmore-and-daughters
cd dunmore-and-daughters
ddev config --project-type=drupal11 --docroot=web --php-version=8.4
ddev start
```

`ddev config` writes DDEV's settings for the project into a `.ddev` folder: a Drupal 11 site, with its web root in `web/`, on PHP 8.4. Drupal 11 needs PHP 8.3 or newer and recommends 8.4. `ddev start` starts the containers, and prints the site's address, `https://dunmore-and-daughters.ddev.site`. (If another program on your computer already uses the usual ports, DDEV picks others, and the address gets a port number, such as `:8443`. Use the address DDEV prints.)

Now the codebase. Drupal sites are built with **Composer**, PHP's package manager: it downloads Drupal, the modules we ask for, and every library they need, in versions that work together. DDEV has Composer inside its container, so we run it through DDEV:

```bash
ddev composer create-project "drupal/recommended-project:^11"
ddev composer require drush/drush
```

The first command makes the project from `drupal/recommended-project`, the template the Drupal project maintains, with Drupal core in `web/core/` and everything else where Composer expects it. Note the `:^11`. Drupal 12 is out, and without it, Composer would give you Drupal 12. This book is on Drupal 11 with Commerce 3, because most of the contributed modules a store needs don't support Drupal 12 yet; we explain the move to Drupal 12 as we go, where it matters. We used Drupal 11.5.1.

The second command adds **Drush**, the command-line tool most Drupal developers have used for twenty years. It works differently now, though.

> **Drush is now `dr`**
>
> For most of Drupal's history, you ran `drush` to clear caches, install modules and export configuration. Drupal 11.4 brought a command-line tool of its own, called **`dr`** (short for *Doctor*), with a few commands: installing Drupal, rebuilding caches, running a PHP script. Drush 15.0.1, the version Composer gives you on Drupal 11.5, doesn't run on its own any more: it adds its commands to Drupal's `dr`. So you install Drush, and then you call `dr`:
>
> ```bash
> ddev dr cache:rebuild
> ```
>
> Calling `drush` gives you a message that says to call `dr` instead. Most commands kept their names, and many their short forms (`dr cr` for `cache:rebuild`, `dr cim` for `config:import`), but not all: `cex` is gone, so we write `dr config:export` in full. Some commands are gone altogether: `site:install`, site aliases, and the commands for languages, fields and views. Many tutorials, and answers on forums, still say `drush`; put `dr` in its place, and it mostly works.
>
> We use `dr` because it's where Drupal is going: on Drupal 12, Drush 15 is the only Drush there is. DDEV knows about it, so `ddev dr` runs it inside the container.

### Settings for every computer

Drupal reads its settings from `web/sites/default/settings.php`: where the database is, where the configuration files go, which addresses the site answers to. `ddev start` made one for us, a long copy of Drupal's example file with DDEV's database settings included at the end. It works, but we'll replace it with something we can keep in git and use on every computer the store runs on: yours, a staging server, and the live server.

The idea is to split the settings by where they belong:

- **`settings.php`** holds what every copy of the site shares, and **never a secret**: no database password, no API key. That's why it can go in git. At the end, it picks the settings file for the computer it's running on.
- **`settings.local.php`** holds the settings for development, on DDEV: show every error, don't bundle CSS and JavaScript, answer to DDEV's addresses. It has no secrets either, and goes in git too, so everyone working on the store develops with the same settings.
- **`settings.ddev.php`** is DDEV's own: the database and the *hash salt* (a random string Drupal uses to make one-time links and tokens hard to guess). DDEV writes it, and it stays out of git.
- **`settings.production.php`**, and `settings.staging.php` if there's a staging server, hold the live site's database, its hash salt and any API keys. They're made on the servers when the store goes live, never leave them, and never go in git. That's in the going-live chapter, at the end of the book.

Replace `web/sites/default/settings.php` with this. (If your editor says the file is read-only, make it writable first, with `chmod u+w web/sites/default web/sites/default/settings.php`.)

`code/start/web/sites/default/settings.php` ([source](../code/start/web/sites/default/settings.php))

```php
<?php

/**
 * @file
 * Dunmore & Daughters: the settings every copy of the site shares.
 *
 * This file is in git, so it never holds a secret: no database password, no
 * hash salt, no API key. Those are in the settings file of each environment,
 * which the end of this file picks:
 *
 * - on DDEV: settings.ddev.php (DDEV writes it: the database and the hash
 *   salt), then settings.local.php (our development settings, in git);
 * - on a staging server (STAGING_SERVER=true): settings.staging.php;
 * - anywhere else, the live site: settings.production.php.
 *
 * settings.staging.php and settings.production.php are made on their servers,
 * when the store goes live, and never go in git.
 */

// The site's configuration, outside the web root.
$settings['config_sync_directory'] = $app_root . '/../config/sync';

// Private files (downloads, invoices), outside the web root.
$settings['file_private_path'] = $app_root . '/../private';

// update.php only for an administrator who's logged in.
$settings['update_free_access'] = FALSE;

$settings['container_yamls'][] = $app_root . '/' . $site_path . '/services.yml';

$settings['file_scan_ignore_directories'] = [
  'node_modules',
  'bower_components',
];

$settings['entity_update_batch_size'] = 50;
$settings['entity_update_backup'] = TRUE;
$settings['state_cache'] = TRUE;

if (getenv('IS_DDEV_PROJECT') == 'true') {
  $environment_files = ['settings.ddev.php', 'settings.local.php'];
}
elseif (getenv('STAGING_SERVER') == 'true') {
  $environment_files = ['settings.staging.php'];
}
else {
  $environment_files = ['settings.production.php'];
}
foreach ($environment_files as $environment_file) {
  if (file_exists($app_root . '/' . $site_path . '/' . $environment_file)) {
    require $app_root . '/' . $site_path . '/' . $environment_file;
  }
}
```

From the top:

- **`config_sync_directory`**: Drupal keeps the site's setup, its *configuration*, in the database, and can export it to files: one YAML file for each piece, such as the site's name, a content type, a view, or (soon) a currency. This is the folder they go to, `config/sync/` next to `web/`, outside the web root: configuration isn't for the public. (DDEV would otherwise put it in `web/sites/default/files/sync`.) The book's steps are exactly those files, after each section.
- **`file_private_path`**: private files, which Drupal serves only to those allowed to see them, outside the web root too. The store needs them later for downloads that only buyers may have, and for invoices.
- **`update_free_access`** and the lines after it are Drupal's usual settings, the same as in Drupal's example file.
- **The end** picks the environment. On DDEV (DDEV sets `IS_DDEV_PROJECT`), it loads DDEV's file and then ours, so ours wins where both set something. On a server where `STAGING_SERVER` is set, it loads the staging settings. Anywhere else, it's the live site. `require` stops everything when a file isn't there, so `file_exists()` looks first: a file that's missing is skipped, and nothing breaks. If a site ever shows you Drupal's installer when it's installed already, check this first. The file with the database's address is probably missing.

Then make `web/sites/default/settings.local.php`:

`code/start/web/sites/default/settings.local.php` ([source](../code/start/web/sites/default/settings.local.php))

```php
<?php

/**
 * @file
 * Dunmore & Daughters: development settings, for DDEV on your own computer.
 *
 * settings.php includes this file after DDEV's settings.ddev.php, only on
 * DDEV. It's in git, like settings.php, and like it, it holds no secrets.
 * Nothing here changes the site's configuration: these are overrides, so a
 * configuration export stays the same on every computer.
 */

// Show every error and warning on the page, with a backtrace.
$config['system.logging']['error_level'] = 'verbose';

// Send CSS and JavaScript as separate files, so the browser's developer tools
// show where each rule and function comes from.
$config['system.performance']['css']['preprocess'] = FALSE;
$config['system.performance']['js']['preprocess'] = FALSE;

// Drupal's development services (web/sites/development.services.yml).
$settings['container_yamls'][] = $app_root . '/sites/development.services.yml';

// Drupal's caches. They stay on: a store depends on them (carts, prices that
// differ per customer, pages that differ per store), and we want to see the
// same caching on this computer as on the live site. To switch them off
// while you work on templates, remove the // in front of these three lines;
// put it back before you test the store.
// $settings['cache']['bins']['render'] = 'cache.backend.null';
// $settings['cache']['bins']['dynamic_page_cache'] = 'cache.backend.null';
// $settings['cache']['bins']['page'] = 'cache.backend.null';

// The addresses this site answers to: DDEV's.
$settings['trusted_host_patterns'] = [
  '^.+\.ddev\.site$',
];
```

Two things in it are worth a closer look. The settings are **overrides**: Drupal uses them instead of what's in the configuration, without changing the configuration itself. So aggregation is off on your computer, and on in the exported configuration, where the live site reads it. And the three **cache** lines are there but switched off with `//`. Many Drupal developers turn Drupal's caches off while they build. For a store, we'd rather keep them on: carts, prices that differ from customer to customer, and pages that differ from store to store all depend on Drupal's caching being right, and we want to see the caching the live site will have. Turn them off for an afternoon of work on templates, if it helps, and back on before you test the store.

### Installing in the browser

Now open the site:

```bash
ddev launch
```

Drupal isn't installed yet, so the browser opens Drupal's installer. It's a short one on DDEV, because DDEV has told Drupal about the database already:

1. **Choose language**: English, then **Save and continue** (Figure 2.1).
2. **Choose profile**: **Standard**, then **Save and continue** (Figure 2.2). Standard gives us a working base: the admin sidebar, text formats with an editor, the administrator and content editor roles, taxonomy, Views, and the new **Default Admin** theme, which Drupal 11.5 uses for the public pages too. If you've installed Drupal before, you'll notice what's gone: Standard no longer makes the Article and Basic page content types or the Tags vocabulary, and it doesn't turn on a front-end theme. Those are now *recipes* that come with core, added when a site needs them, and the Olivero and Claro themes are on their way out of core. That suits a store: we add what it needs, starting with media in Chapter 3, and our own theme comes in Part 5. *Minimal* would leave us to add even the base ourselves, and *Umami* is a demonstration site.
3. **Verify requirements** and **Set up database** go by on their own: DDEV has everything Drupal checks for.
4. **Install site** shows a progress bar while Drupal installs its modules.
5. **Configure site** (Figure 2.3): the site's name and email, and the first user, the site's administrator.

![Drupal's installer, step 1: Choose language, with English selected](images/02-install-language.png)

*Figure 2.1: The installer's first step. We build the store in English.*

![Drupal's installer, step 2: Select an installation profile, with Standard selected, and Minimal and Demo: Umami Food Magazine below it](images/02-install-profile.png)

*Figure 2.2: Choosing the Standard profile.*

On **Configure site**, fill in:

- **Site name**: `Dunmore & Daughters`.
- **Site email address**: an address at the store's domain. Drupal sends its emails from it: password resets now, order receipts later. We use `shop@dunmore.example`, because `.example` is a domain that can never belong to anyone. Use a real one on your own store.
- **Username**, **Password** and **Email address** of the administrator. The book's site uses `admin` and the password `12345`, so the screenshots are simple to reproduce. That's fine on a site that only runs on your own computer, and nowhere else. Drupal agrees: it calls the password weak.
- **Default time zone**: **Dublin**, where the store is.
- **Update notifications**: leave both on. Drupal checks drupal.org for new releases of core and of every module, and tells you about security releases. A store, with customers' addresses and orders in it, needs every security release.

![Drupal's installer, Configure site: site name Dunmore & Daughters, site email shop@dunmore.example, the administrator account admin with a weak password, time zone Dublin, and update notifications on](images/02-install-configure.png)

*Figure 2.3: The site's name, the administrator, and the time zone.*

Click **Save and continue**, and Drupal takes you to its welcome page, logged in as the administrator (Figure 2.4).

![The Welcome to Drupal Core page in the Claro admin theme, with the new sidebar menu on the left: Create, Blocks, Content, Files, Welcome, Structure, Appearance, Extend, Configuration, People, Reports and Announcements](images/02-welcome.png)

*Figure 2.4: The welcome page of a new Drupal 11.5 site.*

Two things are new here if you last installed Drupal a while ago. The admin menu is now a **sidebar** on the left, from core's Navigation module, instead of the toolbar across the top. And the front page is this **welcome page**, which explains the difference between Drupal core and Drupal CMS and suggests what to do next.

> **Try it:** Open the site in a private window, where you aren't logged in. The front page says **Access denied**: the welcome page is for the site's administrators, and a new site's front page points to it. That's fine while we build. The store gets a front page of its own when we theme it, in Part 5.

The warning at the top of the page, about write permissions on `sites/default`, is about servers: on a live site, the web server shouldn't be able to change its own settings. On DDEV, you can leave it.

### Into git

The project is a folder of code and configuration, and from now on we keep it in **git**, so every change to the store can be seen, undone, and sent to the live server later. Not everything in the folder belongs in git, though: the code Composer downloads (Drupal core, contributed modules, `vendor/`) comes back with `composer install`, uploaded files are content, and the environment settings with secrets must never be in a repository. A `.gitignore` file at the top of the project lists what stays out:

`code/start/.gitignore` ([source](../code/start/.gitignore))

```
# Dunmore & Daughters: what stays out of git.

# Code that Composer installs (composer install brings it back).
/vendor/
/web/core/
/web/modules/contrib/
/web/themes/contrib/
/web/profiles/contrib/
/web/libraries/
/recipes/

# Files that Drupal's Composer scaffold writes.
/web/*.php
/web/*.txt
/web/.htaccess
/web/.ht.router.php
/web/example.gitignore
/web/web.config
/web/README.md
/web/.eslintrc.json
/web/.eslintignore
/web/.csslintrc
/web/modules/README.txt
/web/profiles/README.txt
/web/themes/README.txt
/web/sites/README.txt
/web/sites/*.php
/web/sites/*.yml
/web/sites/default/default.*

# Uploaded files, private files, and the settings that hold secrets.
# settings.php and settings.local.php are in git: they never hold a secret.
/web/sites/*/files/
/web/sites/*/settings.production.php
/web/sites/*/settings.staging.php
/web/sites/*/settings.ddev.php
/web/sites/simpletest/
/private/

# DDEV's local files, and database dumps.
.ddev/.global_commands/
.ddev/db_snapshots/
*.sql
*.sql.gz

# Editors and operating systems.
/.idea/
/.vscode/
.DS_Store
Thumbs.db
```

Save it as `.gitignore` in the project folder (next to `composer.json`), export the configuration for the first time, and make the first commit:

```bash
ddev dr config:export -y
git init
git add .
git commit -m "A new Drupal site for Dunmore & Daughters"
```

`git status` before the commit shows what goes in: `composer.json` and `composer.lock`, DDEV's `.ddev/config.yaml`, `config/sync/`, and the two settings files. Drupal core, the modules and `settings.ddev.php` don't. From here on, commit at the end of each section, or whenever the store works and you'd like to keep it that way.

## Before Commerce: the country

There's one setting to change before we add Commerce, and the order matters.

The installer used to ask for the site's **default country**. Drupal 11.5's installer doesn't any more: it asks for the time zone, and leaves the country empty. Commerce looks at the default country when it's turned on: it sets up the currency of that country, so the store has one to start with. With no country, it sets up the US dollar. We'd rather have the euro.

Go to **Configuration** > **Region and language** > **Regional settings** (`/admin/config/regional/settings`) and set:

- **Default country**: **Ireland**.
- **First day of week**: **Monday**. Drupal starts the week on Sunday, as it's done in the US. In Ireland the week starts on Monday, and the calendars in later chapters (delivery days in the pantry, lessons) should show it that way.

![The Regional settings page: Default country Ireland, First day of week Monday, Default time zone Dublin](images/02-regional-settings.png)

*Figure 2.5: The site's country, set before Commerce arrives.*

Click **Save configuration**.

The country does more than pick the first currency. Commerce formats prices for a *locale*, a language and a country together, and it builds the locale from the site's language and its default country: English and Ireland make `en-IE`. We come back to that in a moment, when we look at currencies.

## Getting Commerce

Drupal Commerce is a contributed project, so it comes with Composer, like Drush did:

```bash
ddev composer require drupal/commerce
```

Composer adds Commerce to `composer.json`, finds a version that works with our Drupal, and downloads it with everything it needs. Here's what changed in `composer.json`:

```diff
--- composer.json (before)
+++ composer.json (after)
@@ -16,6 +16,7 @@
     ],
     "require": {
         "composer/installers": "^2.3",
+        "drupal/commerce": "^3.4",
         "drupal/core-composer-scaffold": "^11.5",
         "drupal/core-project-message": "^11.5",
         "drupal/core-recipe-unpack": "^11.5",
```

One new line: `"drupal/commerce": "^3.4"`, Commerce 3.4 or any newer 3.x release. We used Commerce 3.4.2. The versions Composer actually installed are written in `composer.lock`, which you keep with the project, so every copy of the site gets exactly the same code.

Composer downloaded more than Commerce, though. Look at its output, and you'll see eight Drupal modules and three PHP libraries.

### What came with it

Commerce doesn't do everything itself. It builds on other modules, some of which are useful far beyond stores, and on libraries written by the same people:

| What | Version | What it does for the store | Drupal 12 |
|---|---|---|---|
| **Address** | 2.0.6 | Postal addresses for every country, each in its own format: the store's address, and the customers' billing and shipping addresses. | In its 2.1 beta |
| **Entity API** (`entity`) | 1.9.0 | Extras for the things Drupal stores: permissions, access checks and admin pages that Commerce's entities (stores, products, orders) share, so Commerce doesn't write them again for each. | Yes |
| **Inline Entity Form** | 3.1.0 | Lets you edit one thing inside the form of another: the items of an order inside the order's form in the admin pages, and, if you choose it, a product's variations inside the product's form. | Yes |
| **Profile** | 1.17.0 | Profiles are bundles of information about a user: Commerce keeps customers' addresses in them, and that's what makes an address book possible. | Yes |
| **State Machine** | 1.15.0 | Workflows: the states an order moves through (draft, placed, completed, canceled) and the transitions between them. | Yes |
| **Token** | 1.18.0 | Placeholders such as the order number in emails and in patterns. | Yes |
| **Entity Reference Revisions** | 1.15.0 | Points to a *revision* of something, not only the thing: an order keeps the billing address as it was when the order was placed, even if the customer moves house later. | Yes |
| `commerceguys/addressing` | 2.4 | A PHP library with the address formats of every country and their subdivisions (counties, states, provinces). | – |
| `commerceguys/intl` | 2.1 | A PHP library with currencies and how numbers and prices are written in every language and country. | – |
| `drupal/rat` | 1.0 | *Render Array Tools*, a small library that Inline Entity Form uses. | – |

Commerce itself doesn't support Drupal 12; Commerce 4 does, and it's in alpha as we write. Most of these modules are ready already. Address is the one to watch: its Drupal 12 support is in a beta release.

> **Contrib health:** These seven modules are among the most used on drupal.org, on far more sites than stores (Token and Entity Reference Revisions are on most Drupal sites you'll meet), and the people behind Commerce maintain several of them. They aren't a risk. We say this about every contributed module the book uses, the first time it appears: its version, whether it works on Drupal 12, how widely it's used and who keeps it going. A store lives for years, and the modules under it need to live as long.

> **Drupalism:** A **contributed module** ("contrib") is a module from drupal.org that isn't part of Drupal core. Commerce is one. So are all the modules above. They're as open as core, but each is looked after by its own maintainers, at its own pace.

## Turning Commerce on

Downloading a module doesn't turn it on. Commerce isn't one module but thirteen, and we turn on only what this chapter needs. Each of the others gets turned on in the chapter that explains it, so you see what it adds.

### Commerce's modules

| Module | What it does | Turned on |
|---|---|---|
| **Commerce** | What all of Commerce's modules share: the admin pages, the inbox, the base classes. | Now |
| **Commerce Price** | Currencies, the price field, and formatting prices. | Now |
| **Commerce Store** | Stores and store types. | Now |
| **Commerce Product** | Products, variations, attributes and their types. | Now (products come in the next chapter) |
| **Commerce Order** | Orders, order items, order types and their workflows. | Now |
| **Commerce Number Pattern** | Sequential numbers, such as order numbers and, later, invoice numbers. | Now |
| **Commerce Cart** | The cart, the **Add to cart** form, and the cart page. | Now |
| **Commerce Checkout** | Checkout flows: the steps from the cart to a placed order. | Now |
| **Commerce Log** | A log of what happened to each order and cart: who changed what, when. | With orders |
| **Commerce Payment** | Payment gateways, payments and stored payment methods. | With payments |
| **Commerce Payment Example** | Example gateways for developers to learn from. | Never: it's for developers |
| **Commerce Tax** | Tax types and rates, including EU VAT. | With taxes |
| **Commerce Promotion** | Promotions and coupons. | With promotions |

We turn on three of them, Product, Cart and Checkout, and Drupal turns on what they need: every module in the list marked "Now" is a dependency of one of those three.

### On the Extend page

1. Go to **Extend** (`/admin/modules`).
2. Type `commerce` in the **Filter** box, to see only Commerce's modules.
3. Tick **Commerce Cart**, **Commerce Checkout** and **Commerce Product** (Figure 2.6).
4. Click **Install**.

![The Extend page filtered on commerce, with Commerce Cart, Commerce Checkout and Commerce Product ticked, and the rest of Commerce's modules, from Commerce to Commerce Tax, not ticked](images/02-extend-commerce.png)

*Figure 2.6: Three of Commerce's modules ticked on the Extend page.*

Drupal answers with a page titled **Some required modules must be installed** (Figure 2.7): for each module we ticked, it lists the modules it needs. It's a long list, because the three share most of their dependencies: Address, Commerce, Commerce Price, Commerce Store and the rest. Click **Continue**.

![The page Some required modules must be installed, listing for Commerce Cart the modules Address, Commerce, Commerce Number Pattern, Commerce Order, Commerce Price, Commerce Store, Entity, Entity Reference Revisions, Inline Entity Form, Profile, State Machine and Token, and the same for Commerce Checkout](images/02-extend-dependencies.png)

*Figure 2.7: Drupal lists what the three modules need, and asks before installing it.*

A moment later, Drupal reports that **15 modules have been installed** (Figure 2.8): our three, the five other Commerce modules they need, and the seven contributed modules from the table earlier.

![The Extend page with the message 15 modules have been installed: Commerce Cart, Commerce Checkout, Commerce Product, Address, Entity, Inline Entity Form, Token, Commerce, Commerce Price, Commerce Store, Commerce Number Pattern, Entity Reference Revisions, Profile, State Machine, Commerce Order](images/02-extend-installed.png)

*Figure 2.8: Commerce is in.*

### Or from the command line

The same, with `dr`:

```bash
ddev dr en commerce_product,commerce_cart,commerce_checkout -y
```

`en` is short for `ex:install` ("install extensions"). Drush 15 takes the module names separated by commas, not spaces, and `-y` answers Drupal's question about the dependencies for you. We use the Extend page the first time, so you see what Drupal asks; from here on, we give both.

## A first look around

A new item has appeared in the sidebar: **Commerce**. Click it (Figure 2.9).

![The Commerce page: three cards, Orders, Products and Configuration; an Inbox with three unread messages, Welcome to Drupal Commerce!, Bookmark the Drupal Answers community support forum, and Join the community Slack channel; and a report with New carts 0, Placed orders 0, Gross sales and Average order, with buttons for today, this week, this month and this year](images/02-commerce-menu.png)

*Figure 2.9: Commerce's dashboard. Empty for now.*

This is Commerce's **dashboard**, and it's the page Saoirse will start her day on:

- **Orders**, **Products** and **Configuration**: the three places the store is run from. Orders and Products are empty; we fill them from the next chapter on.
- The **Inbox**: messages from the Commerce team, with news about releases and where to get help. Commerce fetches them from Centarro's website, and you can read or dismiss each one.
- A **report** of new carts, placed orders, gross sales and the average order, for today, this week, this month or this year. It comes alive when the first test orders come in, in the checkout chapter.

Click **Configuration** (Figure 2.10). This is where the store is set up, in three groups:

- **Store**: currencies, stores and store types. We use all three in this chapter.
- **Products**: product attributes, product types and product variation types. They're the next two chapters.
- **Orders**: order types, order item types, checkout flows, order settings and number patterns. They come with the cart, checkout and orders.

![Commerce's Configuration page with three groups: Store with Currencies, Stores and Store types; Products with Product attributes, Product types and Product variation types; Orders with Order types, Order item types, Checkout flows, Order settings and Number patterns](images/02-commerce-configuration.png)

*Figure 2.10: Commerce's Configuration page.*

Some of these are set up already. Turning on the modules made a product type called **Default**, an order type called **Default**, a checkout flow called **Default**, and a store type called **Online**, so the store works before we've changed anything. We look at each in its own chapter, and make our own where the store needs them.

## Currencies

Go to **Commerce** > **Configuration** > **Currencies** (Figure 2.11). There's one currency already: the **Euro**. That's the currency Commerce set up for Ireland when we turned it on, and the reason we set the country first.

![The Currencies page with one currency, Euro, code EUR, and the buttons Add currency and Add custom currency](images/02-currencies.png)

*Figure 2.11: The euro, set up because the site's country is Ireland.*

A currency in Commerce is **configuration**, like a content type or a view: it's exported to a file with the rest of the site's setup. This is the euro's:

`config/sync/commerce_price.commerce_currency.EUR.yml` ([source](../code/chapter02/steps/01-commerce/config/sync/commerce_price.commerce_currency.EUR.yml))

```yaml
uuid: 7590ccad-d08e-457d-923c-64e8f53d86c8
langcode: en
status: true
dependencies: {  }
currencyCode: EUR
name: Euro
numericCode: '978'
symbol: €
fractionDigits: 2
```

The code `EUR` and the number `978` are the euro's codes in ISO 4217, the international standard for currencies. `fractionDigits: 2` means the euro has cents: two digits after the decimal point. (The Japanese yen has none, and some currencies have three.)

There are two buttons at the top of the page:

- **Add currency** picks from every currency in the world: Commerce knows their codes, names, symbols and digits from the `commerceguys/intl` library. The pound sterling comes this way when the store opens its UK shop, near the end of the book.
- **Add custom currency** is for a currency that isn't in the standard: loyalty points, or a local currency. You rarely need it.

If your site's country was empty when you turned Commerce on, you have the US dollar instead. You can add the euro with **Add currency**, and delete the dollar.

### How prices are written

"Twelve euro fifty" is written differently around Europe. In Ireland it's `€12.50`; in Germany, `12,50 €`; in France, `12,50 €` with a narrow space. Commerce writes prices for the locale, and the locale comes from the site's language and its default country. Our site is in English, in Ireland: `en-IE`. We tried a few on the store's site, with the same price in euro:

| Locale | €1,234.50 is written |
|---|---|
| English, Ireland (`en-IE`) | €1,234.50 |
| Irish, Ireland (`ga-IE`) | €1,234.50 |
| German, Germany (`de-DE`) | 1.234,50 € |
| French, France (`fr-FR`) | 1 234,50 € |
| Icelandic, Iceland (`is-IS`) | 1.234,50 € |

You don't set number formats anywhere: they follow from the language and the country, and the formats themselves come from the Unicode consortium's CLDR, the same data your phone uses. If you build a store in another country, set that country before you turn Commerce on, and the prices look right from the first one. The prices chapter, later in Part 1, goes further: prices in several currencies, and converting between them.

## Store types

Go to **Commerce** > **Configuration** > **Store types** (Figure 2.12). There's one, **Online**.

![The Store types page with one store type, Online, ID online](images/02-store-types.png)

*Figure 2.12: The one store type Commerce makes, Online.*

A **store type** works like a content type: it's a kind of store, and each kind can have its own fields. Every store has a name, an email, a currency, a time zone and an address; a store type adds what's special to its kind. A business with shops in several towns might have a **Physical** store type with opening hours and a map, next to its **Online** one.

Dunmore & Daughters has one shop on Main Street and one web store, and the web store is the one Commerce is about. The Online type is all we need. Its configuration is short:

`config/sync/commerce_store.commerce_store_type.online.yml` ([source](../code/chapter02/steps/01-commerce/config/sync/commerce_store.commerce_store_type.online.yml))

```yaml
uuid: 82583b5e-b707-48ed-b910-e9ee2e373667
langcode: en
status: true
dependencies: {  }
_core:
  default_config_hash: FGYrs0ZrjxSzRQMODyYqquV1UW5MN7S5wUG0Dp_OxWU
id: online
label: Online
traits: {  }
locked: false
description: ''
```

> **Drupalism:** We met this one in the first chapter, and it's worth saying again: in Commerce, a **store** isn't the website. It's a record inside the site, with a name, an address, a currency, and the countries it sells to. One site can have many stores. Each product belongs to one or more stores, and each order to exactly one.

## The store

Now the store itself.

1. Go to **Commerce** > **Configuration** > **Stores**, and click **Add store**. With only one store type, Commerce goes straight to the form for an Online store.
2. Fill in the form (Figure 2.13), as described below.
3. Click **Save**.

![The Add store form: Name Dunmore & Daughters, Email shop@dunmore.example, Default currency Euro, Timezone Dublin, and the address with Country Ireland, Street address Main Street, Townland empty, City Clooraghan, County Co. Clare and Eircode empty; on the right, This is the default store, Billing countries with All countries selected, and URL path settings](images/02-store-add.png)

*Figure 2.13: Dunmore & Daughters, filled in.*

The fields:

- **Name**: `Dunmore & Daughters`. Customers see it in emails and on receipts.
- **Email**: `shop@dunmore.example`. The store's emails to customers (order receipts) come from this address. Leave it empty, and they come from the site's email.
- **Default currency**: **Euro**. Commerce doesn't pick it for you, even when there's only one currency. If you forget, the form tells you **Default currency field is required**.
- **Timezone**: **Dublin**. Commerce uses the store's time zone to decide when a promotion starts and ends, and which tax rate applies on a given day.
- **Address**: pick **Ireland** first. The form changes to Ireland's address format: **Street address**, **Townland**, **City**, **County** and **Eircode**. Fill in `Main Street`, `Clooraghan` and **Co. Clare**. Every country gets its own fields, in its own order, with its own names, from the Address module and the `commerceguys/addressing` library: the same form asks for a **State** and a **ZIP code** for the US, and for a **Town/City** and a required **Postcode** for the UK.
- **Billing countries**, on the right: leave **All countries**. This is the list of countries the store's customers may have their billing address in. We sell to anyone, anywhere; where we *ship* to is a different question, and the shipping chapter answers it.
- **This is the default store**: on, and you can't turn it off. The first store is always the default, because Commerce needs one to put new carts in. When the UK shop opens, we'll have to decide which is the default.

> **Why no Eircode?** Every address in Ireland has an **Eircode**, a seven-character code (three characters, a space, four more) that belongs to that one building. Ireland's address format makes it optional, and we leave it empty. Clooraghan is made up, and Main Street with it, but an Eircode that looks real could be someone's real home. On your own store, fill in your real one: couriers use it.

When you save, Commerce takes you back to the list of stores (Figure 2.14), with **Dunmore & Daughters (Default)** in it.

![The Stores page with the message Saved the Dunmore & Daughters store, and one store, Dunmore & Daughters (Default)](images/02-store-saved.png)

*Figure 2.14: The store exists.*

> **Try it:** Click **Edit** on the store, and change the country in the address to the United States, then to Japan, then to the United Kingdom, watching how the fields change. Don't save; put it back to Ireland, or click away.

### A store is content, not configuration

Here's a difference that matters later. Export the site's configuration now:

```bash
ddev dr config:export -y
```

Look in `config/sync/`. The euro is there (`commerce_price.commerce_currency.EUR.yml`), and so is the Online store type. The store isn't. A store is **content**, like a node or a user: it lives in the database, and moving the configuration from one copy of the site to another doesn't bring it. Products and orders are content too.

That's how Drupal separates the two: configuration is how the site works, and content is what's in it. It's the same split you know from content types and nodes. For a store, it means two things. On a live site, you set up the store once, on the live site itself, or with a script. And the book's own steps need to bring the store with them somehow. That's the next section.

## The book's code and the test site

Each section of this book that changes the site has a **step**: a folder in the book's repository with the site's configuration at the end of that section, and whatever else changed (the Composer files, our own modules and theme). This chapter has two:

- `code/chapter02/steps/01-commerce/`: Commerce downloaded and turned on, and Ireland as the site's country.
- `code/chapter02/steps/02-the-store/`: the same, and the store.

The store is content, so step 02 brings it with a small PHP script, `content.php`, which makes the store if it isn't there yet.

You don't need the steps to follow the book: you build the same store in the browser as you read. They're there for when something goes wrong and you want to compare, or when you want to start in the middle. The book's repository has two tools for that:

- `tools/setup.sh` builds the book's test site, `dunmore-and-daughters`, next to the book's folder, as this chapter starts it: Drupal installed with the settings files and `.gitignore` from this chapter, in a git repository, with no Commerce yet. Because Drush 15 has no `site:install`, it installs Drupal with a short script of its own (`tools/install.php`) that calls Drupal's installer the way Drush used to.
- `tools/use-step.sh` puts a step on the test site: `tools/use-step.sh 02 02` gives you the site at the end of this chapter. It copies the step's files in (the configuration, and the Composer files, settings files and our own code from the newest step that changed them), runs `composer install` if the code changed, imports the configuration, and runs the step's `content.php`.

> **A word of warning about configuration imports.** `use-step.sh` imports configuration with `dr config:import`, and an import makes the site's configuration exactly what's in the folder: anything the site has that the folder doesn't is deleted. That's what we want on a test site that only exists for the book. On a real site, never import without checking first what would change (`dr config:status`), and never with configuration you haven't exported from that site. We come back to this, at length, when the store goes live.

## Commerce Kickstart, and why we build by hand

There's a faster way to get a store, and you should know about it.

**Commerce Kickstart** is Centarro's ready-made starting point for a Drupal Commerce store. Kickstart 5 is a Composer project template (`centarro/commerce-kickstart-project`, version 5.2.5 as we write) that installs Drupal with a Kickstart profile and a set of recipes. The result is a working store, configured the way Centarro would set one up:

- Commerce with payments, promotions and taxes turned on, and shipping through its own recipe.
- **Belgrade**, a storefront theme made for Commerce, with product pages, a cart and a checkout that look finished.
- Contributed modules a real store usually wants: Pathauto for clean addresses, Facets for filtering the catalog, Config Split for different settings on development and live sites, and Symfony Mailer for HTML emails.
- An optional demo recipe with example products, so you can click around a store that looks real.

Kickstart's parts are also sold separately. Commerce's **recipes**, such as `commerce_recipe_core` (Commerce's main modules and their configuration) and recipes for the manual payment gateway, Stripe, user roles and a focused checkout, can be applied to any Drupal site with `dr recipe`. *Recipes* are Drupal's way of packaging a set of modules and their configuration, to apply in one go; the first book in this series explains them.

So why don't we use it? Three reasons:

- **This book is about what Kickstart does for you.** If Kickstart sets up taxes, we'd never see how taxes are set up. You'll meet every piece Kickstart would have given you, one chapter at a time, and by the end you'll understand what it would have done, and why. That's worth more than a store that appeared on its own.
- **Kickstart makes choices for you**, and some of them aren't ours. Its theme is Belgrade; ours is one we build ourselves in Part 5. Its email, search and configuration set-up are good choices, but they're not the only good ones, and a book should show where the choices are.
- **Kickstart is on Drupal 11 with Drush 13.** The project template asks for Drush 13, so it doesn't use `dr` yet, and it hasn't moved to Drupal 12. That will change, but it means Kickstart is a step behind core for now.

None of this makes Kickstart a bad choice for your own stores. Once you've built one by hand, starting the next one from Kickstart, or from a few of Commerce's recipes, saves days, and you'll know exactly what it set up. We look at Belgrade again when we build our theme, as an example of how a Commerce theme can be done.

## What the store looks like so far

Every chapter until the store's theme in Part 5 ends with a look at what its screens look like, so we have a "before" to compare with. In this chapter, there's not much to look at. Visitors get **Access denied** on the front page, and there's nothing to buy yet.

The store has a page of its own, though, at `/store/1` (Figure 2.15). Only administrators can see it: visitors don't need a store page, because they see the store through its products. It shows the store's address, in Ireland's format, in the admin theme.

![The store's own page, Dunmore & Daughters, with its address: Main Street, Clooraghan, Co. Clare, Ireland, and a Published label at the top](images/02-store-page.png)

*Figure 2.15: The store's own page, for the store's staff.*

## Summary

In this chapter, we built the site the rest of the book stands on, and set up the store. You can now:

- Make a Drupal 11 site in DDEV with Composer, and install it in the browser.
- Use `dr`, Drupal's command-line tool, with the commands Drush 15 adds to it.
- Split the settings into `settings.php` and `settings.local.php`, both in git and without secrets, and keep the configuration in `config/sync/`, outside the web root.
- Keep the project in git, with a `.gitignore` that leaves out Composer's code, uploaded files and the settings that hold secrets.
- Set the site's country before Commerce arrives, so the store starts with the right currency and prices are written the local way.
- Add Drupal Commerce with Composer, and explain what each of its dependencies does.
- Turn on Commerce's modules, and say which ones wait for later chapters and why.
- Find your way around Commerce's dashboard and configuration pages.
- Set up a store: its name, email, currency, time zone, address and billing countries.
- Tell configuration (currencies, store types) from content (stores, products, orders).
- Explain what Commerce Kickstart gives you, and when you'd use it.

In the next chapter, the store gets its first products: the Dunmore & Daughters hoodie that Saoirse has been waiting to sell, and the difference between a product and the variation a customer actually buys.

## Exercises

1. Make a second DDEV site for practice, say `practice-shop`, and install Drupal and Commerce on it, this time without setting the default country first. Which currency did you get? Add the euro, delete the other one, and make a store with it.
2. On the practice site, set the default country to Germany, and add a second store in Berlin with the euro. Look at how the address form changes. (You'll see prices in German formats once there are products, in the next chapter.)
3. Export the practice site's configuration with `ddev dr config:export -y`, and find the files for the store type and the currencies. Then search the folder for the stores' names. Why aren't they there?
4. Add a field to the Online store type: a **Phone** field (a plain text field is enough). Fill it in on the store. Where does it appear? Would you rather keep it on the store, or in the site's footer? Why?
5. (challenge) Read about **Commerce Kickstart** in Commerce's documentation, and look for Commerce's recipes on drupal.org (search for "commerce_recipe"). Which of Kickstart's parts would you use for your own next store, and which would you leave out?

## Want to know more?

- [Installing Drupal Commerce](https://docs.drupalcommerce.org/v2/installation/), in Commerce's documentation, with Commerce Kickstart.
- [Stores](https://docs.drupalcommerce.org/v2/developer-guide/stores/getting-started/), in Commerce's developer guide.
- [DDEV's documentation](https://docs.ddev.com/), with the quick start for Drupal.
- [Drush 15](https://weitzman.github.io/blog/drush-15), Moshe Weitzman's post about Drush becoming part of `dr`, and [Drush's documentation](https://www.drush.org/).
- [The Address module](https://www.drupal.org/project/address) and [commerceguys/addressing](https://github.com/commerceguys/addressing), for how addresses around the world are handled.
- [The Commerce Kickstart project template](https://packagist.org/packages/centarro/commerce-kickstart-project), and [Commerce's core recipe](https://www.drupal.org/project/commerce_recipe_core).
- [Eircode](https://www.eircode.ie/), for how Irish postcodes work.
