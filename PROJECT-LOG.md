# Project log

Decisions, history, and open items for *Building Online Stores with Drupal*. `README.md` has the layout, the commands, and the chapter status; `OUTLINE.md` has what goes in each chapter. Keep both up to date at the end of every chapter.

Last updated: 2027-01-01.

## Where we are

Read this first when picking the work up in a new session.

### Resume here (2027-01-01)

- **Chapter 3 drafted (2027-01-01)** on `feature/chapter-03-products-and-variations`, waiting for the author's review: `manuscript/03-products-and-variations.md` (about 6,500 words, 24 screenshots, steps `code/chapter03/steps/01-media` to `06-urls`, tested from `start` forward; the screenshot walk takes the site to step 04 and back to 06).
- **Found while building** (all in the chapter or fixed): Drupal 11.5's Standard makes no content types or Tags and turns on no front-end theme (Default Admin for everything; Olivero and Claro deprecated), so Chapters 1 and 2, the outline and the skill were corrected; variations without attributes get nothing to choose from the Add to cart form's default widget (every customer got the first variation), fixed with the **Product variation title** widget on the Default order item type; a variation's title is what the cart and the order call the line, so the print's titles name the product too ("Shopfront Print, A4 (21 × 29.7 cm)"); `/cart` works already; `dr php:script` defines `$extra` (a test script set a title to an empty array).
- **Chapter 1's figures** recolored (slate blue for sand), and the product drawings in cool neutrals, at the author's request (no warm beige).
- **Author's answers (2027-01-01):** the Default order item type's widget stays for now, Chapter 4 decides; the hoodie moves to a Clothing product type in Chapter 4; the rough Default Admin "before" page stays; the Chapter 1 and 2 corrections go in the Chapter 3 PR. Pathauto's and Redirect's usage numbers (485,395 and 314,664) are in `data/numbers.yml`. Figures 3.10 and 3.11 had the sidebar's Configuration flyout over them; `shot()` now parks the mouse, and all 24 figures were checked against their captions.
- **Next:** PR text for Chapter 3 (it carries the Chapter 1 and 2 corrections); the author pushes and merges. Then Chapter 4.
- **Chapters 1 and 2** are reviewed and merged; their facts and sources are in the History.

## How we work

Same as the other books.

- **The author** (Hilmar Kári Hallbjörnsson) decides what goes in, reviews every chapter, and pushes and merges. Claude drafts, builds, tests, and commits.
- **One chapter at a time.** Before drafting a chapter, Claude asks the author questions about what to include and leave out ("grilling"); the author asked for many questions where they're vague. The author reviews the draft before the next chapter starts.
- **Branches**: one branch per unit of work, created only after the author says yes in the conversation. Claude never commits to `main` without asking, and never pushes, opens pull requests, or merges.
- **No Claude attribution lines in commits.**
- **No dependencies on the other books** (the author, 2027-01-01): the book may quote and point to them, but its site, scripts and files stand alone.
- **Structure like the other books**: the same layout, tools and conventions as *Building Websites with Drupal* and *Theming Drupal*, so the four books feel the same to work on (the author, 2027-01-01).
- **Chapter numbers and cross-references** are checked once, at the end.

## Decisions

- [x] Every upcoming date in 2037 (clear of the year-2038 limit, matching Book 2), the céilí as the store's **centenary céilí in 2037**, and a box early in the book that explains why. (2027-01-01)
- [x] The author's real stores: the book explains the problems found on them in general terms and doesn't name the car-parts store, the board-game association or the musician's sites. The lesson studio may be named, because it will become a module on drupal.org. (2027-01-01)
- [x] The story: Dunmore & Daughters, Clooraghan, Co. Clare, 1937; the daughters and the cousins as in `discovery/03-the-store.md`. (2026-12-22)
- [x] All the optional departments go in: tickets, donations ("choose your price") and services (bookings, lessons, gift cards). Cover almost everything, with context. (2027-01-01)
- [x] Payment gateways: the manual gateway, Stripe and PayPal, both in test mode, each with a full section. If Chapter 9 gets too long, split it in two. (2027-01-01)
- [x] Companion modules: no issue to add them. First check whether an existing module can take a contribution (patch, Drupal 11 port, co-maintainership); write a new one only when that's better. Each module gets its own git repository and goes on drupal.org in the end. (2027-01-01)
- [x] Product photos: Commons/Openverse (CC0, CC BY, CC BY-SA) plus the author's own shots; fictional books, records and brands, with covers of our own. (2027-01-01)
- [x] Drupal 11 with Commerce 3.4; update to Drupal 12 later. (2026-12-22)
- [x] Drupal core only, no Drupal CMS; the preface says so. (2026-12-22)
- [x] One chapter per department; departments added when needed. (2026-12-22)
- [x] Missing modules are written and published on drupal.org, outside the book; the book mentions them. (2026-12-22)
- [x] Ireland, with a second store in the UK (one chapter, late in the book). (2026-12-22)
- [x] The store is Dunmore & Daughters. (2026-12-22)
- [x] No multilingual chapter; mentioned as an option. (2026-12-22)
- [x] The theme: our own from Starterkit with a simple design; the basics (layout, header, footer, text, colors) supplied from the book's code; Commerce's components explained in full; Belgrade only as a reference. (Replaces "Belgrade as the starter theme", 2026-12-22.)
- [x] A root `PROJECT-LOG.md` like the other books (replaces `docs/project-log.md` and `docs/backlog.md`); `book/` committed; the test site is `../dunmore-and-daughters`, a DDEV project outside the repository. (2027-01-01)
- [x] No dependencies on the other books: quote them, but nothing is built from them. (2027-01-01)
- [x] The book never says a hosted, proprietary shop service is the better option: owning your material and paying no fees to proprietary software is what open source is about. Be honest about what Commerce leaves to you (assembling, contrib, upkeep), not by recommending proprietary services. (2027-01-01, Chapter 1's grilling)
- [x] Chapter 31 split in two: 31 Importing Products, 32 Accounting and Other Systems (a full chapter: where to go and what to do for any system); the chapters after it move up one (33 UK store, 34 Going Live, 35 Where Next). `commerce_invoice` (invoices and credit notes) goes in Chapter 8, Orders. Chapter 32 only mentions specific accounting systems (Dolibarr, Odoo Community, ERPNext; modules for proprietary ones); its worked examples are generic, a CSV export and paid orders and refunds sent as JSON to a test endpoint, as the book's own example code, not a companion module, with the contrib `webhooks` module checked first. (2027-01-01)
- [x] The outline's word budgets are a rough guide, not a limit: a chapter that needs more words gets them. (2027-01-01)
- [x] Drush 15 and Drupal's `dr` in the book and the tools, not Drush 13: "we work with things going forward rather than pinning backwards". The reader installs Drupal in the browser; the tools install with `tools/install.php`. (2027-01-01, Chapter 2)
- [x] `tools/use-step.sh` may run `dr config:import` on the book's test site without asking each time; only that site. (2027-01-01, Chapter 2's grilling)
- [x] The test site: PHP 8.4, MariaDB 11.8, `admin` / `12345`, configuration in `config/sync/` outside the web root; a step carries all of the configuration, and the Composer files and custom code only when they change; content comes from a step's `content.php`. (2027-01-01)
- [x] Commerce Kickstart and Commerce's recipes explained in Chapter 2, not installed: the book builds by hand. (2027-01-01)
- [x] Chapter 3 (the grilling, 2027-01-01): the 90th anniversary range (Shopfront Hoodie with one variation until Chapter 4, enamel mug, tote bag, a shopfront print in A4/A3/A2 as variations without attributes); Merchandise product and variation types; **Media** (core Media and Media Library, the Image media type) for product images, on the variation; SKUs `ANN-...`; prices including VAT; product data in `data/products/`. Images: drawings of our own for the whole range, for one look and because the goods carry the shop's name (the author, 2027-01-01, after a usable Commons mug photo turned up; `design/products/anniversary.html`, `tools/product_drawings.py`); the shopfront print's three sizes share one image, which shows what Media's reuse is for. The WooCommerce/Shopify box short: the chapter is about Drupal. After review (the author, 2027-01-01): the hoodie moves to a Clothing product type in Chapter 4; the Default order item type keeps the variation title widget until Chapter 4 sorts out order item types; the rough Default Admin "before" page stays in.
- [x] Product URLs `/[department]/[product]` with Pathauto, one level only: deeper categories belong to catalog pages and facets, not to product addresses. A **Departments** vocabulary and a Department field on every product type from Chapter 3. A tenth department, **Gifts**, for the anniversary goods. **Redirect** with Pathauto in Chapter 3. (2027-01-01)
- [x] Cool neutral colors in every figure and drawing, no warm beige or sand (the author: "almost the Claude color"); Chapter 1's figures recolored with slate blue for the sand. (2027-01-01)
- [x] The store's public pages stay on **Default Admin** until Part 5: Drupal 11.5's Standard turns on no front-end theme, and Olivero and Claro are deprecated. Found while building Chapter 3: Standard 11.5 makes no content types and no Tags vocabulary either (they're core recipes now). Chapter 2's profile sentence, Chapter 1's Part 5 paragraph, the outline and the writing skill corrected; Chapter 2's store figure renamed `02-store-page.png`. (2027-01-01, for the author's review)
- [x] Settings like the author's own projects: a short `settings.php` (shared settings, no secrets, `config_sync_directory` and `file_private_path` outside the web root) that includes `settings.ddev.php` + `settings.local.php` on DDEV, `settings.staging.php` when `STAGING_SERVER=true`, otherwise `settings.production.php`; `settings.php` and `settings.local.php` in git; staging and production made on the servers at go-live (Chapter 34), never in git. `settings.local.php` keeps the cache lines commented out (a store depends on caching), with the reason. The reader's project goes into git in Chapter 2, with a `.gitignore`. The book doesn't name the company the layout comes from. (2027-01-01, the author: yes to all)

## History

### 2027-01-01 – Chapter 3 drafted

- Grilled and answered (see Decisions). Drawings for the whole anniversary range instead of photos, in cool colors (the author). Steps `01-media` (core recipe), `02-departments`, `03-product-types`, `04-products` (from `data/products/anniversary.yml`; `use-step.sh` now copies `data/products/` to the site for `content.php`), `05-display`, `06-urls` (Pathauto 1.16.0, Redirect 1.14.0, Chaos Tools 4.1.2). Renaming a product leaves a 301 from the old alias, and renaming it back removes the loop (tested).
- Corrections to merged chapters, on this branch: Chapter 2's sentence on what Standard installs; Chapter 1's "the store runs on Olivero"; Chapter 2's store figure renamed `02-store-page.png`; Chapter 1's figures recolored.

### 2027-01-01 – Chapter 2 drafted and reviewed

- Reviewed by the author the same day, with no changes.

- `manuscript/02-installing-commerce.md`, steps `01-commerce` (Commerce 3.4.2 with Composer, Product/Cart/Checkout and their dependencies turned on, Ireland as the default country, Monday as the first day) and `02-the-store` (the store, from `content.php`).
- New tools: `setup.sh`, `install.php`, `use-step.sh`, `screenshots.py` (with a walk for Chapter 2 that empties the test site's database, installs in the browser and puts the snapshot back). `code/start/` holds the site before Chapter 2 (Drupal 11.5.1, Drush 15.0.1), with Minimal as the profile in its configuration because Drupal can't install Standard from configuration (Standard has a `hook_install()`).
- Numbers added: the seven dependency modules' versions, `drush_version`, `kickstart_version`, `php_version`.
- Facts checked on the site and in the code: Commerce's `commerce_price.install` (imports the default country's currency, US when none), `DefaultLocaleResolver` (language + default country: `en-IE`), the formats of one price in five locales, Ireland's and the UK's address formats in `commerceguys/addressing`, the first store always being the default (`StoreForm`), the billing profile as an entity reference revision, Commerce's inbox fetched from centarro.io; Kickstart 5.2.5's template (Drush ^13, Drupal ^11, config_split, symfony_mailer, facets, Belgrade) from Packagist and the recipes' `recipe.yml` on git.drupalcode.org; Drush 15 from Moshe Weitzman's post and Drush's own docs in `vendor/`. docs.drupalcommerce.org's old paths 404: the links use `/v2/installation/` and `/v2/developer-guide/stores/getting-started/`.

### 2027-01-01 – Chapter 1 drafted and reviewed

- Reviewed by the author the same day, with no changes.
- **Facts checked** for Chapter 1: release dates from drupal.org's release feeds (Ubercart 5.x-1.0 2008-06-04, Commerce 7.x-1.0 2011-08-23, 8.x-2.0 2017-09-20, 3.0.0 2025-01-22, 4.0.0-alpha1/alpha2 2026-12-28), usage from drupal.org's API (36,562 sites, 9,730 on 7.x-1.x), the order workflows from Commerce 3.4.2's `commerce_order.workflows.yml`, Commerce Guys (2009), Platform.sh's spin-off (2016) and the rename to Centarro (2019) from The Drop Times' interview and drupal.org. drupal.org, Shopify's help center and The Drop Times refuse automated requests (403/406): their links were found through search, not opened.
- **Accounting (2027-01-01):** Chapter 31 split; Chapter 32 *Accounting and Other Systems* added to `OUTLINE.md`, and Chapter 1 now points to it. Decided: specific accounting systems are only mentioned; the worked examples are generic (a CSV export, and JSON sent to a test endpoint), as the book's own code, not a companion module; the contrib `webhooks` module is checked first.

- `manuscript/01-what-drupal-commerce-is.md`, two figures, `tools/design_figures.py` copied from *Theming Drupal*. Numbers added: `commerce_usage`, `commerce7_usage`.

### 2027-01-01 – Repository set up

- Pushed to GitHub by the author (`main`). On `chore/repository-setup`: the structure of the other books, adapted. `tools/build.py` from *Theming Drupal* with this book's step paths (a step mirrors the project: `config/sync/`, `composer.json`, `web/modules/custom/`, `web/themes/custom/dunmore/`); `tools/update_numbers.py` as it is; `data/numbers.yml` with Drupal and 24 Commerce and contrib modules, all fetched; `.obsidian/app.json`; the `write-chapter` skill rewritten for the store; `OUTLINE.md`; this log from `docs/`.

### 2027-01-01 – Book 3 renamed

- The author renamed Book 3 **Extending Drupal**, to match *Theming Drupal* and the "… with Drupal" titles (was *Drupal Module Development for Drupal 11 and 12*). A web search found no published book with that title; a Packt cookbook has a chapter called "Extending Drupal with Custom Code". The author plans to rewrite it from the ground up in a new GitHub repository, outside this book.

### 2027-01-01 – Client names out of the repository

- Before the first push, the author's client sites' names and local paths were removed from the documents and from the whole git history (rewritten; nothing had been pushed). The Icelandic payment gateway, `commerce_valitor` (Commerce Rapyd), may be named (the author), but not the store that uses it.

### 2027-01-01 – Time slots and tickets researched

- `research/time-slots-and-tickets.md`. No new companion module needed for these: `commerce_timeslots` (Drupal 11, 9 installs, open bugs) for the pantry's delivery slots, to contribute fixes to; `commerce_registration` 3.4.0 on Entity Registration for tickets and dated lessons (shared capacity to test); PDF tickets with Entity Print and Barcodes, or `commerce_ticketing` once ported to Drupal 11 (a contribution: #3428512); `commerce_bat` (3.0.0-rc4, 4 installs) in a box for booked time slots.
- Dates: Book 2's upcoming hikes expired within weeks and had to move to 2037. Proposed: every upcoming date in this book in 2037 (clear of the year-2038 timestamp limit, matching Book 2), the céilí as the store's centenary céilí in 2037, and a box explaining it. Awaiting the author.
- The author decided: 2037 and the centenary céilí. `commerce_bat`: they tried it once on a real store and it didn't work there, but it's still worth researching and trying.

### 2027-01-01 – Outline revised

- Three new department chapters in Part 3: 20 Services (lessons and workshops, with the lesson studio module), 21 Tickets (the 90th anniversary céilí), 22 Donations and "Choose Your Price" (the anniversary fund for the town hall's roof). Parts 4–6 renumbered (23–34); the UK store is now Chapter 32.
- Chapter 9 now covers Stripe and PayPal in full (~14,000 words); the split into 9 Payments and 10 Stripe and PayPal is sketched in the outline, to decide when drafted.
- New companion module candidates: time slots (delivery slots and lesson bookings, one module for both), and `commerce_choose_price` to help to a Drupal 11 release before writing a donations module.
- Estimate: ~237,000 words, ~880 pages (range 815–980), 34 chapters.

### 2027-01-01 – Scope decisions

- The author wants the book to cover almost everything, with context, because that's missing from so many books. All three optional departments go in: tickets, donations ("choose your price") and services (bookings, lessons, gift cards).
- Payments: Stripe and PayPal, both as full sections (not PayPal in a box), plus the manual gateway. If Chapter 9 grows too long, it is split in two.
- Companion modules are no issue for this book. Contributing to an existing module comes first (patch, Drupal 11 port, co-maintainership); a new module only when that's better. Each module gets its own git repository and goes on drupal.org in the end.
- Product photos as proposed: Commons/Openverse plus the author's own; fictional books, records and brands.
- The author's real stores: the problems found on them go into the book in general terms; the car-parts store, the board-game association and the musician's sites are not named. The lesson studio may be named, because it will become a module on drupal.org when done.

### 2026-12-26 – Title and repository

- The title is **Building Online Stores with Drupal** (the author), matching Book 1's *Building Websites with Drupal*; "Creating Commerce Sites with Drupal" was the working title. The repository and folder are named after it: `building-online-stores-with-drupal`.
- Git repository initialized; the first commit (the discovery documents) is on `main`, by the author's choice.

### 2026-12-22 – First decisions

- The author decided: Drupal 11 with Commerce 3.4 (Drupal 12 later, when comfortable); a Drupal core book entirely, no Drupal CMS, and the preface says so; one chapter per department, more added when needed; Belgrade as the starter theme, but the book explains how to theme Commerce's items; modules that don't exist yet are written and published on drupal.org as projects of their own, and the book mentions that we found them missing and wrote them.
- Open: the country. Recommended Ireland (VAT with 23%, 13.5%, 9% and 0% rates that split departments; the euro; English, with Irish for the multilingual chapter), then a second store in the UK with its own stock and shipping, as one chapter late in the book (`discovery/05-country-and-stores.md`).
- Photos: CC0, CC BY and CC BY-SA from Commons/Openverse plus the author's own; Unsplash/Pexels/Pixabay can't go in the readers' repository; books, records and brands fictional (`research/product-photos.md`).
- Outline updated: a preface, Chapter 30 "A Second Store: the UK Shop", companion modules. Estimate now ~220,000 words, ~810 pages.
- Later the same day: the theme is our own from core's Starterkit with a simple design (not generated from Belgrade); the basics (layout, header, footer, text, colors) are supplied from the book's code so Part 5 spends its pages on Commerce's components. Ireland and the UK confirmed. No multilingual chapter, only a mention. Estimate now ~212,000 words, ~790 pages, 31 chapters.
- The store is **Dunmore & Daughters** (the author: it moves away from "& Sons", too common back in the day, and gives a back story). A back story proposed in `discovery/03-the-store.md`.
- The founder is **Patrick Dunmore**, with four daughters: **Mary, Margaret, Bridget and Niamh** (Niamh for its pronunciation). The author searched for "Dunmore & Daughters" and found nothing, nor did our web search.
- Founded in **1937**, so the web store is built for the 90th anniversary (2027). The town: **Clooraghan**, Co. Clare (fictional, after the *clúracán*). Claude picked the rest at the author's request: the daughters' departments, and the fourth generation, the cousins Aoife (pantry), Orla (clothing), Ciarán (books and records) and Saoirse (computers, downloads, the web store: the reader's client).

### 2026-12-22 – Discovery started

- The author's brief: Book 4 of the Drupal Open University series ("the fourth book of the trilogy"), *Creating Commerce Sites with Drupal*. Cover the basics of Drupal Commerce, then all the submodules it offers. The store sells everything: clothes (colors, sizes), food (weight, perishables), books, music, computer parts (different kinds of attributes), digital goods; Views, facets and more. A section on theming the store's components, and a basic store theme shipped with the book.
- Discovery documents written: `README.md`, `discovery/01-size-estimate.md`, `discovery/02-draft-outline.md`, `discovery/03-the-store.md`, `discovery/04-lessons-from-real-stores.md`, `research/commerce-ecosystem.md`.
- Sources looked at: Books 1–3 (sizes, structure, working rules), and the author's Commerce sites (car-parts store, board-game association, musician's sites, lesson platform).
- Carried over from Books 1–2 (not yet confirmed for this book): one line per paragraph, US spelling, "we" not "I"; code only from tested files; never mention the author's own projects or clients without their OK; one chapter at a time, grilled first.
- No Drupal site in this folder yet, so no config drift to check.
- Ecosystem research done (`research/commerce-ecosystem.md`): Commerce 3.4.0 (2026-12-03) has no Drupal 12 support (only the unreleased 4.x branch); Kickstart 5 is recipes plus the Belgrade theme; no contrib for perishables, preorders or donations; `commerce_product_bundle` is dead (`commerce_variation_bundle` / `commerce_vado` instead). Outline and size estimate updated to match.

## The store's site

`../dunmore-and-daughters`, a DDEV project (DDEV 1.25.6, PHP 8.4, MariaDB 11.8), built by `tools/setup.sh` from `code/start/`; on this machine it answers at `https://dunmore-and-daughters.ddev.site:8443` (port 443 is taken). Log in with `admin` / `12345`. Snapshot `start` is the site before Chapter 2. **Now at Chapter 2's step 02** (the store), configuration clean.

- The site was installed with Minimal as the profile (see History), so it has no Standard welcome page: its front page (`/admin/welcome`) is a 404, and the sidebar has no Welcome item. Readers' sites, installed in the browser with Standard, have both; the Chapter 2 walk shows the reader's version.

## Backlog

### Bugs found in other projects

- `commerce_timeslots`: a fatal error when no slot is picked (#3524866), the widget not updating after a new date (#3392583), confusing labels (#3524774). To contribute fixes.
- `commerce_ticketing`: Drupal 11 port at "needs work" (#3428512), clean install fails (#3555659). To contribute the port.

### Other

- [ ] Check the Irish and UK VAT rates against Revenue and HMRC, and against the rates Commerce 3.4 ships.
- [ ] Decide whether Chapter 9 (payments, ~14,000 words) is split in two; the author's call: when it's drafted.
- [ ] Test on a DDEV site (Drupal 11, Commerce 3.4): `commerce_registration` with one capacity shared by adult, child and family tickets; `commerce_timeslots` in checkout; `commerce_bat` (the author tried it once on a real store and it didn't work there; worth a fresh try); whether Drupal's and Commerce's timestamps survive 2038.
- [ ] Contributions to plan: `commerce_timeslots` bug fixes (#3524866, #3392583, #3524774), `commerce_ticketing`'s Drupal 11 port (#3428512, #3555659).
- [ ] For each companion module candidate, check the issue queues and existing projects for a module to contribute to, before writing a new one.
- [ ] Check every contrib module the outline depends on against Drupal 11/12 on a test site (DDEV), not only on drupal.org.
- [ ] Decide on the store's brand for the theme (the shop sign as logo, colors, fonts) before Part 5: `design/`.
- [ ] `data/products/`: the example products and their photo credits, once the first department chapter is grilled.
