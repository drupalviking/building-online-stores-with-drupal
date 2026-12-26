# Draft outline

A first chapter-by-chapter plan, proposed 2026-12-22, for the author to grill. Nothing here is decided. Each chapter has a word budget, measured against Book 2's average (~5,300 words a chapter at Book 1's level of detail: every step shown, many screenshots); the totals are in `01-size-estimate.md`.

**Decided** (the author, 2026-12-22): Drupal 11.x with Commerce 3.4 (Commerce has no Drupal 12 release yet; update when we're comfortable); **Drupal core only**, no Drupal CMS, and the preface says so; one chapter per department, more departments added later if needed; a theme of our own from core's **Starterkit** with a simple design (Belgrade only as a reference); the store is in **Ireland, with a second store in the UK** (`05-country-and-stores.md`); **no multilingual chapter**, only a mention that it's an option. **Assumptions** (questions in `docs/backlog.md`): the reader knows Book 1 (site building) and has met Book 2 (theming); custom code only where Commerce and contrib can't do it, and kept small (Book 3 is the module book); the departments of `03-the-store.md`; Stripe or PayPal in test mode as the real gateway.

**Running threads:**
- **Fields or attributes?** Every department asks it again; Chapter 4 gives the rule, Chapter 17 shows what happens when it's ignored.
- **Contrib health.** Every contrib module gets a box: its version, Drupal 11/12 status, who maintains it, and what to do if it stalls (`research/commerce-ecosystem.md`).
- **Test mode.** Nothing real is ever charged; every gateway is in test or sandbox mode, and the book says how to tell.
- **The store theme grows from Part 5**, but every earlier chapter ends with how its screens look in Olivero, so Part 5 has a "before".

## Part 1: Foundations

| # | Chapter | What's in it | Budget (words) |
|---|---|---|---|
| 0 | Preface | Who the book is for, what it covers, and that it is a **Drupal core book**: no Drupal CMS, no Canvas (Commerce has no Drupal CMS template or Canvas integration). Drupal 11 and Commerce 3.4, and the plan for Drupal 12. | 2,000 |
| 1 | What Drupal Commerce Is, and the Store We'll Build | Commerce's history and place (Commerce 1 → 2 → 3, Centarro), what it does and doesn't do, its architecture (entities everywhere: stores, products, variations, orders, order items, payments, profiles), a tour of the finished store, what the reader needs. Coming from WooCommerce/Shopify? | 5,000 |
| 2 | Installing Commerce and Setting Up the Store | Composer, the submodules and what each does, the store entity and store types, currencies, number formats, the dependencies (Address, Profile, Entity API, Inline Entity Form, State Machine). Commerce Kickstart 5 (now recipes and a project template, with the Belgrade theme), and why we build by hand. | 6,000 |
| 3 | Products and Variations | Product types and variation types, SKUs, fields on both, images, the product admin, the product page, publishing, the "one product, many variations" model. | 7,000 |
| 4 | Attributes: the Clothing Department | Attributes and their values, attribute fields on variation types, the variation matrix, the add-to-cart form's widgets (select, radios, rendered attribute), color swatches, images per color, a size guide. The rule: attributes for what the customer chooses, fields for what describes the product. | 7,000 |
| 5 | Prices and Currencies | The price field, list price, formatting, several currencies, how Commerce resolves a price (resolvers, in concept), price lists for customer groups (`commerce_pricelist`). | 6,000 |

## Part 2: Selling

| # | Chapter | What's in it | Budget |
|---|---|---|---|
| 6 | The Cart | Add to cart, the cart block and page, carts for anonymous users, combining carts at login, the cart's Views, quantity rules, "add to cart" links. | 6,000 |
| 7 | Checkout | Checkout flows and panes, steps, guest checkout and login, billing and shipping profiles, the address book, extra fields on the order, the review step, checkout completion. | 8,000 |
| 8 | Orders | Order types and order item types, workflows and transitions, number patterns, the order log, the admin screens, the customer's order history, order emails (receipt, and changing it). | 8,000 |
| 9 | Payments | Gateways (onsite, offsite, manual), the example gateway, the manual gateway (bank transfer, pay on pickup), Stripe and/or PayPal in test mode, authorize and capture, refunds, payment methods stored for customers, PCI in plain words. | 9,000 |
| 10 | Taxes | Tax types (VAT for EU/UK, sales tax for the US, custom), tax rates and reduced rates (food, books), prices with and without tax, tax registrations, external services (Avalara, TaxJar) in a box. | 6,000 |
| 11 | Promotions and Coupons | Offers and conditions, a department sale, coupons, "buy X get Y", free shipping over an amount, combining promotions, usage limits. | 6,000 |
| 12 | Shipping | `commerce_shipping` and `physical`: weight and dimensions on variations, shipment types, shipping methods (flat rate and per item are built in; by weight has no Drupal 11 module release, so conditions or a small plugin), free shipping, local delivery and pickup, packers, carriers' modules in a box. | 9,000 |
| 13 | Stock | What Commerce does out of the box (nothing), `commerce_stock` (3.0.0, no Drupal 12 release), a simple alternative, out-of-stock display, backorders and preorders (no module since Drupal 7: `commerce_stock` without enforcement, or a little code). | 6,000 |

## Part 3: The departments

| # | Chapter | What's in it | Budget |
|---|---|---|---|
| 14 | The Pantry: Food by Weight, and Perishables | Packs as variations versus sold by weight (decimal quantity, price per kg), the reduced tax rate, best-before dates, delivery dates and time slots in checkout, chilled shipping and "local delivery only" as shipping conditions, no returns. | 8,000 |
| 15 | The Bookshop | Fields versus attributes again (author, ISBN, publisher; format), physical and digital variations in one product, preorders and release dates, mixed orders (something to ship and something to download). | 6,000 |
| 16 | The Record Shop | Formats as variations (vinyl, CD, FLAC, MP3), track lists, audio previews, related products and cross-selling. | 6,000 |
| 17 | The Computer Department | Several product types with their own attributes and spec fields, the attribute explosion and the way out, compatibility between products, bundles ("build a PC": `commerce_variation_bundle`, or add-ons with `commerce_vado`; `commerce_product_bundle` is dead), prices for business customers. | 8,000 |
| 18 | Downloads: Files and Licenses | `commerce_file` and `commerce_license`: selling files, download limits, licenses that grant a role, software keys, orders with nothing to ship. | 7,000 |
| 19 | Subscriptions and Gift Cards | `commerce_recurring` (plans, billing periods, trials, dunning), gift cards (`commerce_giftcard`), selling access to lessons. | 7,000 |

## Part 4: Finding products

| # | Chapter | What's in it | Budget |
|---|---|---|---|
| 20 | The Catalog with Views | Department and category pages with taxonomy, product listings, sorting, Better Exposed Filters, "new arrivals", "on sale". | 6,000 |
| 21 | Search API for a Store | An index of products or of variations (the official docs index products, which can't facet on price or attributes per variation: the book should weigh both), the database backend (Solr in a box), what to index (prices, attributes, stock), search pages. | 6,000 |
| 22 | Facets | Facets per department (size and color, format, specs, price range), facet blocks, summaries, pretty paths, AJAX, facets and caching. | 7,000 |

## Part 5: The store theme

Builds on Book 2. The store theme is our own, generated from core's **Starterkit**, with a simple design of our own (plain CSS, design tokens, Single Directory Components, as in Book 2). The general parts (page layout, header, footer, typography, colors) are **supplied ready-made from the book's code**, with a short explanation and a pointer to Book 2: these chapters spend their pages on Commerce's own components, explaining each template on its own terms (what Commerce outputs and how to change it). Belgrade, Centarro's storefront theme, is mentioned as a reference: how another theme solved the same template. The finished theme ships in the readers' repository.

| # | Chapter | What's in it | Budget |
|---|---|---|---|
| 23 | A Theme for the Store | The store's simple design (brand, tokens), generating the theme with Starterkit, putting in the supplied basics (layout, header, footer, text, colors) from the book's code, what Commerce gives a theme (templates, theme hooks, libraries, its CSS), what Book 2 covers and what's new. | 6,000 |
| 24 | Product Pages and Product Cards | Product and variation templates (Belgrade's overrides as a reference), field injection (variation fields on the product page), attribute swatches ("Rendered attribute" plus `color_field` on the attribute values, themed in `commerce-product-attribute-value.html.twig`), the gallery, a product card component used everywhere, price display, badges (sale, new, out of stock). | 8,000 |
| 25 | The Catalog, Facets and the Mini-Cart | Listing grids, facet styling (checkboxes, color swatches, price slider), the mini-cart in the header, the empty states. | 6,000 |
| 26 | Cart, Checkout and Emails | The cart page, the checkout form and its panes, the progress indicator, order confirmation, the receipt email's template, accessibility of forms and errors. | 8,000 |

## Part 6: Running the store

| # | Chapter | What's in it | Budget |
|---|---|---|---|
| 27 | Customers | Accounts and guests, the address book, order history, wishlists, reorder. | 5,000 |
| 28 | Importing Products and Talking to Other Systems | Importing products and variations (Migrate or Feeds, CSV), exporting orders, webhooks, an accounting system in a box. | 6,000 |
| 29 | A Second Store: the UK Shop | Several stores in one site: a store in another country and currency (GBP), products available per store, its own warehouse (stock locations with `commerce_stock_local`), its own shipping methods and tax registration, which store a customer gets, carts per store. | 8,000 |
| 30 | Going Live | Performance and caching for carts, cron and queues, security, PCI, test orders, monitoring payments, legal pages, recipes for the store's setup. | 6,000 |
| 31 | Where Next | Commerce API and headless, marketplaces (many sellers), a store in several languages (what translating products, attributes and checkout takes, and the locale/config drift trap: an option, not a chapter), Commerce Kickstart, Drupal 12 and Commerce 4, the Commerce community. | 3,000 |

## Appendices

| | Appendix | Budget |
|---|---|---|
| A | Setting up the example store (scripts, the example product data, the readers' repository) | 2,000 |
| B | Answers to the advanced exercises | 4,000 |

## Companion modules on drupal.org

The author's decision (2026-12-22): where no contrib module exists, we write one and publish it on drupal.org as its own project, not as part of the book. The book uses it like any other contrib module and says, in a box, that we found it missing and wrote it (with the link). Before writing anything, check the issue queues and look for an abandoned project to adopt or a maintainer who'd take a patch or a co-maintainer: drupal.org discourages duplicate modules. Each module needs a release before its chapter is written, and someone to maintain it afterwards: these are commitments beyond the book.

| Candidate | Why | Chapter |
|---|---|---|
| Perishables: best-before dates and delivery dates/time slots in checkout | No module exists for modern Commerce. | 14 |
| Preorders | Only a Drupal 7 module exists. | 13, 15 |
| Donations / "choose your price" | No healthy module (the old ones are unsupported or dev-only); only if the book keeps donations. | optional |
| Shipping by weight tariff | `commerce_shipping_weight_tariff` exists but has no Drupal 11 release: help it get one (patch, co-maintainership) rather than write a new one. | 12 |

Not modules, to check in the chapter itself:

- Sold by weight with a price per kg: decimal quantities may be enough; maybe a formatter.
- Compatibility between computer parts: probably entity references and a Views relationship, no code.
- Changing the receipt email or attaching a file to it: a template and maybe a small hook (Book 3 territory).
