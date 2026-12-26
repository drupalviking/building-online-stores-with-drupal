# Drupal Commerce ecosystem: state as of December 2026

Research for the book "Building Online Stores with Drupal". Compiled on 2026-12-22.

## How this was gathered

Release data (latest version, release date, core compatibility, security coverage, maintenance and development status) comes from drupal.org's machine-readable release feed, `https://updates.drupal.org/release-history/<project>/current`, fetched on 2026-12-22. Usage numbers come from the drupal.org API (`https://www.drupal.org/api-d7/node.json?field_project_machine_name=<project>`, field `project_usage`). They are totals across every branch, Drupal 7 included, so a big number can be mostly legacy D7 sites. Where it matters, the D8+ share is given. Module lists and template lists for Commerce Core 3.4.0, Commerce Shipping 3.0.7, Commerce Stock 3.0.0, Commerce License 3.1.2, Commerce File 8.x-2.4, Physical 8.x-1.6, Search API 8.x-1.44, Facets 3.0.7 and Belgrade 3.1.0 were read straight from the release tarballs on ftp.drupal.org. Anything else comes from the cited page. Anything not confirmed is marked "unverified".

drupal.org project pages currently redirect to `classic.drupal.org`. The URLs below use the canonical `www.drupal.org/project/<name>` form.

Key context: **Drupal 12.0.0 was released on 2026-12-11** (12.0.1 on 2026-12-16), and core's supported branches are now 10.6, 11.4, 11.5 and 12.0 (https://updates.drupal.org/release-history/drupal/current). Drupal 12 is less than two weeks old, so most of the Commerce ecosystem does not have a stable Drupal 12 release yet. This is the most important planning fact for the book.

## 1. Drupal Commerce core (drupal/commerce)

Source: https://www.drupal.org/project/commerce and https://www.drupal.org/project/commerce/releases/3.4.0

- **Latest stable:** 3.4.0, released 2026-12-03. The previous stable was 3.3.14 (2026-11-03). Supported branches are 3.3.x, 3.4.x and 8.x-2.x, and 2.x still gets releases (8.x-2.42 on 2026-12-03).
- **Drupal core:** `^10.3 || ^11`. **Commerce 3.4.0 does not install on Drupal 12.**
- **Drupal 12 work:** Drupal 12 support was committed to the **4.x branch** on 2026-11-23, in issue #3586548 "Drupal 12 compatibility" (https://www.drupal.org/node/3586548). There is a `4.x-dev` release requiring `^11.5 || ^12`, updated around 2026-12-21. The issue names `drupal/address`, `drupal/entity`, `drupal/profile` and `drupal/state_machine` as upstream dependencies that must also declare D12 support. Whether all four have done so is unverified. No Commerce 4.0 alpha, beta or stable release exists yet. The 3.4.0 release notes deprecate the `.module` helper functions "ahead of Commerce 4.0.0".
- **PHP:** `^8.1` with `ext-bcmath` (from `composer.json` in 3.4.0). Drupal 11 itself needs PHP 8.3+, so in practice the floor is 8.3.
- **Hard dependencies (3.4.0 composer.json):** address ^2.0, entity ^1.0, entity_reference_revisions ~1.0, inline_entity_form ^1.0@RC || ^3.0@RC, profile ^1.2, state_machine ^1.5, token ^1.7, commerceguys/intl ^2.1.0.
- **Usage:** 38,338 sites in total. 12,355 are on 3.3.x, 9,689 on 8.x-2.x and 9,799 on Drupal 7's 7.x-1.x.
- **Maintainer:** Centarro (sponsor and maintainer). The project is "Actively maintained / Under active development".

### Submodules shipped in Commerce 3.4.0

This is the complete list from `modules/` in the 3.4.0 tarball. The descriptions are from each `.info.yml`, expanded slightly.

- `commerce` (base module): defines common functionality for all Commerce modules, including the admin dashboard and shared services. It ships two Single Directory Components: `commerce-admin-card` and `commerce-status-badge`.
- `commerce_price`: defines the Currency entity, the price field type, formatters and the price resolver/rounder, on top of commerceguys/intl.
- `commerce_store`: defines the Store entity (address, currencies, tax registrations). 3.2.0 added a store status field.
- `commerce_product`: defines the Product, Product variation, Product attribute and Attribute value entities, plus the add-to-cart variation selection widgets, including the "Rendered attribute" element.
- `commerce_order`: defines the Order and Order item entities, order types, the order workflow (state_machine), adjustments, order refresh/processors, the customer profile (address book) and the receipt email.
- `commerce_cart`: implements the shopping cart system and the add-to-cart form, the cart block, the cart page and cart expiration.
- `commerce_checkout`: provides configurable checkout flows and panes (multistep default, with sidebar and completion message).
- `commerce_payment`: provides payment gateways, payment methods, payments, refunds and the payment checkout panes.
- `commerce_payment_example`: example onsite, offsite and manual gateways for learning and testing (not for production).
- `commerce_promotion`: promotions with offers, conditions and coupons, plus the coupon redemption pane.
- `commerce_tax`: tax types (EU VAT, Canadian, Swiss and other built-ins, plus custom), tax registrations and tax-included pricing.
- `commerce_number_pattern`: configurable patterns for generating sequential numbers (order numbers, and invoice numbers for commerce_invoice). This makes the old `commerce_order_number` module obsolete.
- `commerce_log`: activity logs for Commerce entities (order history, cart events, comments on orders).

There is **no `commerce_cart_api` submodule in core**. The cart REST API is the separate contrib project `commerce_cart_api`, and the JSON:API storefront API is `commerce_api` (see section 2). Product bundles are not in core either.

### Recent big changes in 3.x

- **3.0.0** was the first stable 3.x release, supporting Drupal 10.3+ and 11 (https://www.drupal.org/project/commerce/releases). Its exact date and full changelog were not checked: unverified.
- **3.1.0** (drupal.org release 2025-07-04; Centarro's post says 2025-07-17): the checkout completion page shows pane summaries and the order summary sidebar by default, order adjustments serialize correctly over JSON:API, there are performance fixes in order refresh, and the "Login or continue as guest" pane is easier to theme. Source: https://www.centarro.io/blog/commerce-core-310-release-brings-checkout-completion-improvements
- **3.2.0** (drupal.org release 2025-09-10; Centarro's post says 2025-10-03): a new order items widget replaces Inline Entity Form in the order edit form, there is a store status field, a currency resolver API in core, default payment methods for returning customers, and tax rates shown in adjustment labels such as "VAT (20%)". Source: https://www.centarro.io/blog/commerce-core-320-brings-streamlined-order-management
- **3.3.0** (2026-03-02): a single-page order management "dashboard" (add or edit order items, shipments and billing profiles in modal dialogs on the order view), hooks converted to Drupal 11.1 OOP hooks (with `#[LegacyHook]` for D10), updated EU VAT rates, anonymous-only cart expiration, coupon enable/disable links and Navigation module icons. Source: https://www.centarro.io/blog/commerce-core-330-significantly-improves-order-management
- **3.4.0** (2026-12-03): mainly fixes (tax-inclusive pricing for tax-exempt customers, stale cached orders, Drupal 11.5 compatibility). New product types get a body field. The `.module` helper functions are deprecated before 4.0. Field manager services take a new constructor argument. Source: https://www.drupal.org/project/commerce/releases/3.4.0
- **Product bundles:** these are not part of core 3.x. Contrib covers them (section 2).
- **Recipes and Kickstart:** Commerce Kickstart 5.0 (2025-03-26) rebuilt the distribution as recipes and a Composer project template. Centarro calls it "the first contrib site template". Its pieces:
  - `drupal/commerce_recipe_core` 1.0.0 (2025-03-26): installs Commerce Core and its dependencies.
  - `drupal/commerce_recipe_shipping` 1.1.0 (2026-02-17).
  - `drupal/commerce_kickstart_base` 1.1.0 (2025-10-17): requires belgrade ^3, commerce_recipe_core, commerce_kickstart_admin_ui, config_split, facets_pretty_paths and symfony_mailer.
  - `drupal/commerce_kickstart_demo` 1.3.1 (2026-12-11).
  - `centarro/commerce_kickstart` 5.1.0 (2025-10-18).
  - The project template `centarro/commerce-kickstart-project` 5.2.5 (2026-07-16) requires Drupal core ^11, PHP >=8.3 and Drush ^13.

  Install with `composer create-project centarro/commerce-kickstart-project kickstart`. **None of the Kickstart packages declares Drupal 12 yet.** The drupal.org project page says "There are currently no supported stable releases", because it is distributed through Packagist and the template rather than drupal.org releases. Sources: https://www.drupal.org/project/commerce_kickstart, https://packagist.org/packages/centarro/commerce-kickstart-project, https://www.drupal.org/project/commerce_recipe_core, https://www.drupal.org/project/commerce_kickstart_demo, https://www.thedroptimes.com/node/47636
- **Drupal CMS:** no official Drupal CMS commerce recipe or site template was found. Drupal CMS 2.x (released 2026-01-28) ships non-commerce templates. Centarro has said it plans vertical commerce site templates (digital goods, premium content, donations), but that is unverified as shipped. Source: https://www.thedroptimes.com/node/47636 (search excerpt)
- **Docs:** https://docs.drupalcommerce.org/ now presents "Drupal Commerce 3.x", but the content still lives under `/v2/` (user guide: store setup, products, orders, shipping, payment, promotions; developer guide: events, core, products, cart, checkout, pricing, promotions, shipping, recurring). It has no theming section and no stock section.

## 2. Contrib modules

Columns: latest stable (or latest pre-release if there is no stable), release date, core constraint, D12 status, maintenance status, usage (total; the D8+ share where relevant). "D12: no" means no release that declares `^12`. "D12: dev only" means only a `-dev` branch or a non-stable release declares it. All rows are from https://updates.drupal.org/release-history/<name>/current and the project page https://www.drupal.org/project/<name>.

### Shipping, physical, stock, subscriptions, digital

| Module | Latest | Date | Core | D12 | Maintenance | Usage |
|---|---|---|---|---|---|---|
| [commerce_shipping](https://www.drupal.org/project/commerce_shipping) | 3.0.7 (also 8.x-2.16) | 2026-11-02 | ^10.3 \|\| ^11 \|\| ^12 | **yes** (4.x-dev targets ^11.5 \|\| ^12) | Actively maintained | 15,559 (3.0.x: 4,822; 8.x-2.x: 7,096) |
| [physical](https://www.drupal.org/project/physical) | 8.x-1.6 | 2026-11-23 | ^10.3 \|\| ^11 \|\| ^12 | **yes** | Minimally maintained / maintenance fixes only | 14,333 |
| [commerce_stock](https://www.drupal.org/project/commerce_stock) | 3.0.0 | 2025-07-30 | ^10.2 \|\| ^11 | no | Actively maintained | 6,663 (3.0.x: 2,797) |
| [commerce_recurring](https://www.drupal.org/project/commerce_recurring) | 2.0.0-alpha1 / 8.x-1.0-rc4 (**no stable**) | 2026-12-03 | 2.x: ^11.5 \|\| ^12; 1.x: ^9.2 \|\| ^10 \|\| ^11 | alpha only | Actively maintained | 1,602 |
| [commerce_license](https://www.drupal.org/project/commerce_license) | 3.1.2 | 2026-11-11 | ^10 \|\| ^11 | no | Actively maintained | 2,892 |
| [commerce_file](https://www.drupal.org/project/commerce_file) | 8.x-2.4 | 2026-03-01 | ^10.3 \|\| ^11 | no | Actively maintained | 1,338 |

- commerce_shipping has shipments, shipping methods, packages and rates, plus the shipping checkout pane and shipment confirmation email. It ships two built-in method plugins, **FlatRate and FlatRatePerItem**, so a separate "commerce_flat_rate" is unnecessary (that project only has D7 releases).
- physical provides `physical_measurement` and `physical_dimensions` field types (weight, volume, length and so on, with unit conversion). Commerce Shipping uses it for product weight.
- commerce_stock submodules: `commerce_stock_ui`, `commerce_stock_local` (local database storage, stock locations), `commerce_stock_field` and `commerce_stock_enforcement` (prevents overselling). It is transaction based, with multiple locations. There is no built-in backorder support, and stock can go negative unless enforcement is on. The project page says the beta "was fully tested for a single Store and a single stock location".
- commerce_license is a framework for selling access to local or remote resources, with expiration and role grants. commerce_file builds on it to sell file downloads (download limits, `commerce-file-download-link` template).

### Bundles, pricing, cart and add-to-cart UX

| Module | Latest | Date | Core | D12 | Maintenance | Usage |
|---|---|---|---|---|---|---|
| [commerce_product_bundle](https://www.drupal.org/project/commerce_product_bundle) | 8.x-1.0-alpha3 | 2021-12-14 | ^8.9 \|\| ^9 | no | **unsupported** (no supported branch) | 89 |
| commerce_bundle | does not exist | | | | | |
| [commerce_variation_bundle](https://www.drupal.org/project/commerce_variation_bundle) | 1.0.3 | 2026-08-10 | ^10.3 \|\| ^11 | no | Actively maintained | 92 |
| [commerce_vado](https://www.drupal.org/project/commerce_vado) (Variation Add-on) | 3.0.4 | 2026-10-20 | ^10.3 \|\| ^11 | no | Actively maintained | 382 |
| [commerce_pricelist](https://www.drupal.org/project/commerce_pricelist) | 8.x-2.16 | 2025-07-18 | ^9.3 \|\| ^10 \|\| ^11 | dev only (3.x-dev: ^11.5 \|\| ^12) | Actively maintained | 1,853 |
| [commerce_wishlist](https://www.drupal.org/project/commerce_wishlist) | 8.x-3.0-rc1 (no stable) | 2025-07-18 | ^9.3 \|\| ^10 \|\| ^11 | no | Actively maintained | 2,648 |
| [commerce_giftcard](https://www.drupal.org/project/commerce_giftcard) | 2.0.0 | 2026-11-20 | ^10.3 \|\| ^11 | no | Actively maintained | 1,711 |
| [commerce_quantity_increments](https://www.drupal.org/project/commerce_quantity_increments) | 3.0.3 | 2025-07-21 | ^10 \|\| ^11 | no | Actively maintained / maintenance fixes only | 147 |
| [commerce_variation_cart_form](https://www.drupal.org/project/commerce_variation_cart_form) | 8.x-1.5 | 2024-11-21 | ^8 \|\| ^9 \|\| ^10 \|\| ^11 | no | Actively maintained | 2,885 |
| [commerce_ajax_atc](https://www.drupal.org/project/commerce_ajax_atc) | 1.0.0-rc4 (no stable) | 2025-03-16 | ^9.3 \|\| ^10 \|\| ^11 | no | Actively maintained | 1,511 |
| [commerce_cart_flyout](https://www.drupal.org/project/commerce_cart_flyout) | 8.x-1.12 | 2025-03-12 | ^10.3 \|\| ^11 | no | Minimally maintained / maintenance fixes only | 815 |
| [commerce_cart_redirection](https://www.drupal.org/project/commerce_cart_redirection) | 4.0.2 | 2026-11-12 | ^10.1 \|\| ^11 | no | Actively maintained | 1,823 |
| [commerce_variation_add_to_cart](https://www.drupal.org/project/commerce_variation_add_to_cart) | 2.0.0 | 2024-01-12 | ^9 \|\| ^10 | **no D11** | Minimally maintained / maintenance fixes only | 150 |
| [commerce_add_to_cart_link](https://www.drupal.org/project/commerce_add_to_cart_link) | 2.1.2 | 2026-05-06 | ^10.3 \|\| ^11.0 | no | Actively maintained | 2,651 |
| [commerce_cart_links](https://www.drupal.org/project/commerce_cart_links) | 1.4.0 (1.3.0 declares ^12) | 2026-12-11 | 1.4: ^10.1 \|\| ^11; 1.3: ^10.1 \|\| ^11 \|\| ^12 | partial (1.3.0 only) | Actively maintained | 173 |
| [commerce_choose_price](https://www.drupal.org/project/commerce_choose_price) | 8.x-1.3 | 2021-12-23 | ^8 \|\| ^9 (1.x-dev: ^9 \|\| ^10) | **no D11 stable** | Actively maintained / maintenance fixes only | 58 |
| commerce_donation | does not exist | | | | | |
| [commerce_donate](https://www.drupal.org/project/commerce_donate) | 8.x-1.1-alpha1 | 2021-10-05 | ^8.9 \|\| ^9 | no | unsupported | n/a |
| [commerce_recurring_donation_widget](https://www.drupal.org/project/commerce_recurring_donation_widget) | 1.0.x-dev only | 2025-06-04 | ^10.1 \|\| ^11 | no | Actively maintained | n/a |
| [commerce_fee](https://www.drupal.org/project/commerce_fee) | 1.1.0 | 2025-07-11 | ^10.2 \|\| ^11 | no | Actively maintained | 249 |
| [commerce_product_limits](https://www.drupal.org/project/commerce_product_limits) | 1.0.4 | 2024-10-01 | ^8.8 \|\| ^9 \|\| ^10 \|\| ^11 | no | Actively maintained | 1,017 |
| commerce_backorder | does not exist | | | | | |
| [commerce_abandoned_carts](https://www.drupal.org/project/commerce_abandoned_carts) | 2.0.1 | 2024-09-17 | ^9 \|\| ^10.1 \|\| ^11 | no | Actively maintained | 1,879 |
| [commerce_cart_reminder](https://www.drupal.org/project/commerce_cart_reminder) | 1.0.0 (not security covered) | 2025-07-25 | ^10 \|\| ^11 | no | Actively maintained | n/a |
| [commerce_order_number](https://www.drupal.org/project/commerce_order_number) | 8.x-1.0-alpha3 | 2018-02-13 | 8.x | n/a | **Unsupported / Obsolete** (replaced by core `commerce_number_pattern`) | 4 |
| [commerce_checkout_order_fields](https://www.drupal.org/project/commerce_checkout_order_fields) | 3.0.0 | 2024-08-23 | ^10.3 \|\| ^11 | no | Actively maintained / maintenance fixes only | 3,490 |
| [commerce_conditions_plus](https://www.drupal.org/project/commerce_conditions_plus) | 2.0.0-beta2 | 2026-02-16 | ^10.3 \|\| ^11.0 | no | Minimally maintained | n/a |
| [commerce_promo_bar](https://www.drupal.org/project/commerce_promo_bar) | 2.0.0 | 2026-11-13 | ^11 | no | Actively maintained | n/a |

Notes:
- **Bundles.** commerce_product_bundle is effectively dead (alpha3 from 2021, no D10). Use **commerce_variation_bundle** instead: a variation type with a "Variation bundles" trait referencing other variations with quantities, priced by percentage, by the default price or through pricelist, with a `bundle_saving` adjustment. A companion project, "Commerce Variation Bundle Stock", sets bundle stock from its items. The project page notes a known tax bug with Commerce Core tax (https://www.drupal.org/project/commerce_variation_bundle). commerce_vado (add-on variations, for example "add a warranty") is the other option.
- **Donations.** There is no `commerce_donation` project. Options are commerce_donate (unsupported, D9 alpha), commerce_recurring_donation_widget (dev only), `commerce_donation_flow` (not checked: unverified), and commerce_choose_price (no D11 stable). Centarro's `bojanz/donation_example` on GitHub is a code example (https://github.com/bojanz/donation_example). For the book, a custom "pay what you want" order item type with a price override is probably the most robust route.
- **Backorders and preorders** are covered in section 5.

### Payment gateways

| Module | Latest | Date | Core | D12 | Maintenance | Usage |
|---|---|---|---|---|---|---|
| [commerce_stripe](https://www.drupal.org/project/commerce_stripe) | 2.2.3 | 2026-10-28 | ^10.3 \|\| ^11 | no | Actively maintained | 4,725 (2.2.x: 2,675) |
| [commerce_paypal](https://www.drupal.org/project/commerce_paypal) | 2.2.1 | 2026-12-09 | ^10.3 \|\| ^11 \|\| ^12 | **yes** | Actively maintained | 9,433 |
| [commerce_braintree](https://www.drupal.org/project/commerce_braintree) | 8.x-1.10 | 2026-12-02 | ^10.3 \|\| ^11 \|\| ^12 | **yes** | Actively maintained | 651 |
| [commerce_square](https://www.drupal.org/project/commerce_square) | 8.x-1.8 | 2024-09-05 | ^9.2 \|\| ^10 \|\| ^11 | no | Actively maintained | 1,881 |
| [commerce_mollie](https://www.drupal.org/project/commerce_mollie) | 8.x-1.14 | 2026-12-18 | ^8.8 \|\| ^9 \|\| ^10 \|\| ^11 | no | Minimally maintained | 1,004 |
| [commerce_adyen](https://www.drupal.org/project/commerce_adyen) | 8.x-1.0 | 2025-11-14 | ^9 \|\| ^10 \|\| ^11 | no | Minimally maintained | 2 (as reported; D8+ usage not shown) |
| [commerce_authnet](https://www.drupal.org/project/commerce_authnet) | 2.2.0 | 2026-12-02 | ^10.3 \|\| ^11 \|\| ^12 | **yes** | Actively maintained | 1,844 |
| [commerce_klarna_checkout](https://www.drupal.org/project/commerce_klarna_checkout) (now "Kustom Checkout") | 3.0.0 | 2026-02-23 | ^10.3 \|\| ^11 | no | Actively maintained / maintenance fixes only | n/a |
| [commerce_klarna_payments](https://www.drupal.org/project/commerce_klarna_payments) | 3.0.0-beta8 | 2026-11-12 | ^9.4 \|\| ^10 \|\| ^11 | no | Minimally maintained | 31 |
| [commerce_saferpay](https://www.drupal.org/project/commerce_saferpay) | 8.x-1.4 | 2026-07-22 | ^8 \|\| ^9 \|\| ^10 \|\| ^11 | no | Actively maintained | 123 |
| [commerce_valitor](https://www.drupal.org/project/commerce_valitor) (now titled "Commerce Rapyd") | 2.0.0-alpha3 | 2026-07-16 | ^10.1 \|\| ^11 \|\| ^12 | alpha only | Actively maintained | 3 |

The core module `commerce_payment_example` is the teaching gateway (section 1). Also checked and found **not to exist** on drupal.org: commerce_borgun, commerce_teya, commerce_netgiro, commerce_rapyd, commerce_paypal_checkout (PayPal Checkout is part of commerce_paypal). commerce_dibs and commerce_vipps are Unsupported / Obsolete. Icelandic gateways are relevant to the author's region; Valitor/Rapyd is the only one found.

### Shipping rate providers

| Module | Latest | Date | Core | D12 | Maintenance | Usage |
|---|---|---|---|---|---|---|
| Flat rate / flat rate per item | built into commerce_shipping | | | yes | | |
| [commerce_ups](https://www.drupal.org/project/commerce_ups) | 4.0.2 | 2026-02-12 | ^9 \|\| ^10 \|\| ^11 | no (5.0.x-dev: ^10 \|\| ^11) | Actively maintained | 565 |
| [commerce_fedex](https://www.drupal.org/project/commerce_fedex) | 2.0.0-alpha2 (no D10+ stable) | 2026-05-15 | ^10 \|\| ^11 | no | Actively maintained | 315 |
| [commerce_usps](https://www.drupal.org/project/commerce_usps) | 2.0.0-beta2 / 8.x-1.8 stable | 2026-07-23 | 2.0: ^10.3 \|\| ^11 | dev only (3.x-dev: ^11.5 \|\| ^12) | Actively maintained | 1,914 |
| commerce_dhl | does not exist | | | | | |
| [commerce_dhl_express](https://www.drupal.org/project/commerce_dhl_express) | 1.0.0-beta1 | 2026-01-13 | ^9.3 \|\| ^10 (1.x-dev: ^10.3 \|\| ^11) | no | Seeking co-maintainer(s) | n/a |
| [commerce_easypost](https://www.drupal.org/project/commerce_easypost) (multi-carrier) | 3.0.0 | 2026-11-13 | ^10 \|\| ^11 | no | Actively maintained | n/a |
| [commerce_canadapost](https://www.drupal.org/project/commerce_canadapost) | 2.0.x-dev only (D10+) | 2026-12-22 | ^11.4 \|\| ^12 | dev only | Actively maintained | n/a |
| [commerce_shipstation](https://www.drupal.org/project/commerce_shipstation) | 2.1.0-beta3 | 2025-09-18 | ^9.1 \|\| ^10 \|\| ^11 | no | Minimally maintained | 70 |
| [commerce_shipping_weight_tariff](https://www.drupal.org/project/commerce_shipping_weight_tariff) | 3.0.0-alpha2 | 2024-06-22 | ^8 \|\| ^9 \|\| ^10 (3.x-dev adds ^11) | no; **no D11 tagged release** | Actively maintained | 243 |
| [commerce_shipping_price_matrix](https://www.drupal.org/project/commerce_shipping_price_matrix) | 8.x-1.0-rc3 | 2022-08-03 | ^8.7.7 \|\| ^9 | no | Seeking new maintainer | n/a |
| [commerce_pickup](https://www.drupal.org/project/commerce_pickup) | 1.0.0-beta3 | 2023-09-22 | ^8.8 \|\| ^9 \|\| ^10 | no D11 | Minimally maintained | n/a |
| [commerce_timeslots](https://www.drupal.org/project/commerce_timeslots) (delivery time slots) | 1.1.1 | 2025-05-15 | ^9 \|\| ^10 \|\| ^11 | no | Actively maintained | n/a |

For a book store with weight-based shipping, the most reliable approach is commerce_shipping FlatRate methods with conditions (weight and address conditions ship with commerce_shipping), because commerce_shipping_weight_tariff has no D11 tagged release.

### Tax, currency, reporting, invoicing, email, analytics

| Module | Latest | Date | Core | D12 | Maintenance | Usage |
|---|---|---|---|---|---|---|
| [commerce_avatax](https://www.drupal.org/project/commerce_avatax) | 8.x-1.5 stable; 2.0.0-beta1 | 2026-12-02 | 2.0: ^10.3 \|\| ^11 \|\| ^12 | beta only | Actively maintained | 626 |
| [commerce_taxjar](https://www.drupal.org/project/commerce_taxjar) | 2.1.0 | 2026-11-11 | ^10.3 \|\| ^11 | no | Actively maintained | 31 |
| [commerce_product_tax](https://www.drupal.org/project/commerce_product_tax) | 8.x-1.2 | 2024-11-26 | ^8.9 \|\| ^9.3 \|\| ^10 \|\| ^11 | no | Actively maintained | 1,822 |
| [commerce_currency_resolver](https://www.drupal.org/project/commerce_currency_resolver) | 2.1.0 | 2026-10-24 | ^11.1 \|\| ^12 | **yes** | Actively maintained | 1,022 |
| [commerce_exchanger](https://www.drupal.org/project/commerce_exchanger) | 2.0.3 | 2026-03-18 | ^10.3 \|\| ^11 | no | Actively maintained | 1,300 |
| [commerce_reports](https://www.drupal.org/project/commerce_reports) | 8.x-1.0-rc4 (no stable) | 2025-02-04 | ^9 \|\| ^10 \|\| ^11 | no | Actively maintained | 2,504 (8.x: 1,336) |
| [commerce_invoice](https://www.drupal.org/project/commerce_invoice) | 8.x-2.3 | 2026-10-19 | ^10.3 \|\| ^11 | no | Actively maintained | 1,634 |
| [commerce_email](https://www.drupal.org/project/commerce_email) | 8.x-1.8 | 2026-12-11 | ^10.2 \|\| ^11 | dev only (2.0.x-dev: ^11.1 \|\| ^12) | Actively maintained | 3,886 |
| commerce_google_tag / commerce_datalayer | do not exist | | | | | |
| [google_tag](https://www.drupal.org/project/google_tag) | 2.1.0 | 2026-11-17 | ^10.3 \|\| ^11 \|\| ^12 | **yes** | Actively maintained | 150,335 |
| [datalayer](https://www.drupal.org/project/datalayer) | 2.1.2 | 2026-01-20 | ^10.2 \|\| ^11 | no | Actively maintained | 9,782 |
| [commerce_google_analytics](https://www.drupal.org/project/commerce_google_analytics) | 3.0.1 | 2025-08-06 | ^10 \|\| ^11 | no | Actively maintained | n/a |
| [commerce_xero](https://www.drupal.org/project/commerce_xero) | 2.0.0-alpha2 | 2025-01-09 | ^10.3 \|\| ^11 | no | Actively maintained | n/a |

Commerce ecommerce events (GA4 `add_to_cart`, `purchase`) through google_tag 2.x are an assumption to check: google_tag 2.x has an events plugin system with Commerce events, but this is from memory and **unverified**.

### APIs, import/migration, admin, demo

| Module | Latest | Date | Core | D12 | Maintenance | Usage |
|---|---|---|---|---|---|---|
| [commerce_api](https://www.drupal.org/project/commerce_api) | 8.x-1.0-rc8 (no stable) | 2026-10-28 | ^9.4 \|\| ^10 \|\| ^11 | dev only (2.x-dev: ^11.5 \|\| ^12) | Actively maintained | 386 |
| [commerce_cart_api](https://www.drupal.org/project/commerce_cart_api) | 8.x-1.9 | 2025-03-12 | ^9.5 \|\| ^10 \|\| ^11 | no | Actively maintained | 1,528 |
| [commerce_feeds](https://www.drupal.org/project/commerce_feeds) | 8.x-1.0-alpha5 | 2024-10-10 | ^8.8 \|\| ^9 \|\| ^10 \|\| ^11 | no | Seeking co-maintainer(s) / maintenance fixes only | 3,878 (8.x: 1,476) |
| [commerce_migrate](https://www.drupal.org/project/commerce_migrate) | 4.0.1 | 2024-04-27 | >=9.3 \|\| 10 | no D11 constraint declared | Minimally maintained | 1,032 |
| [commerce_import](https://www.drupal.org/project/commerce_import) | 2.0.11 (not security covered) | 2026-12-20 | ^11 \|\| ^12 | **yes** (not covered) | Actively maintained | 0 reported |
| [commerce_bulk](https://www.drupal.org/project/commerce_bulk) (bulk variation creation) | 2.0.0-beta3 | 2023-09-13 | ^9 \|\| ^10 | no D11 | Seeking co-maintainer(s) | 223 |
| [commerce_inventory](https://www.drupal.org/project/commerce_inventory) | 8.x-1.0-alpha6 | 2018-10-29 | 8.x | no | **unsupported**, seeking new maintainer | 2 |
| [commerce_demo](https://www.drupal.org/project/commerce_demo) | 8.x-2.0 | 2020-09-17 | ^8.8 \|\| ^9 | **no D10/D11** | listed as actively maintained, but stale | 46 |
| [commerce_kickstart](https://www.drupal.org/project/commerce_kickstart) | no drupal.org stable; 5.1.0 on Packagist | 2025-10-18 | ^11 | no | Actively maintained | 781 (all D7) |
| [commerce_pos](https://www.drupal.org/project/commerce_pos) | 3.0.0-alpha3 | 2023-12-19 | ^9 \|\| ^10 | no D11 | Actively maintained | 601 |
| [commerce_purchase_order](https://www.drupal.org/project/commerce_purchase_order) | 2.1.0; 2.2.0-beta1 | 2026-10-10 | 2.2: ^11.2 \|\| ^12 | beta only | Actively maintained | 304 |
| [commerce_product_review](https://www.drupal.org/project/commerce_product_review) | 2.0.1 | 2026-04-21 | ^10.3 \|\| ^11 | no | Actively maintained | n/a |
| [commerce_registration](https://www.drupal.org/project/commerce_registration) (event tickets/registrations) | 3.4.0 | 2025-03-30 | ^10.3 \|\| ^11 | no | Actively maintained | n/a |
| [commerce_stock_notifications](https://www.drupal.org/project/commerce_stock_notifications) | 8.x-1.0-beta4 | 2026-11-23 | ^8.8 \|\| … \|\| ^11 | no | Actively maintained | 605 (mostly D7) |
| [commerce_order_note](https://www.drupal.org/project/commerce_order_note) | 1.0.0-alpha1 | 2026-02-22 | ^11 | no | Actively maintained | 0 |

Requested modules that **do not exist** on drupal.org: commerce_bundle, commerce_dhl, commerce_flat_rate (D7 only), commerce_donation, commerce_google_tag, commerce_datalayer, commerce_backorder, commerce_attribute_swatch, commerce_preorder (D7 only). commerce_search_api has D7 releases only.

## 3. Catalog and search

| Module | Latest | Date | Core | D12 | Maintenance | Usage |
|---|---|---|---|---|---|---|
| [search_api](https://www.drupal.org/project/search_api) | 8.x-1.44 | 2026-12-08 | ^10.3 \|\| ^11 \|\| ^12 | **yes** | Actively maintained | 204,651 |
| search_api_db | submodule of search_api (`modules/search_api_db`, plus `search_api_db_defaults`) | | same as search_api | **yes** | | |
| [search_api_solr](https://www.drupal.org/project/search_api_solr) | 4.4.0 / 4.3.14 | 2026-07-28 / 2026-08-11 | 4.4: ^11.3; 4.3: ^10.6 \|\| ^11.0 | no | Actively maintained | 65,646 |
| [search_api_autocomplete](https://www.drupal.org/project/search_api_autocomplete) | 8.x-1.13 | 2026-12-08 | ^10.6 \|\| ^11 \|\| ^12 | **yes** | Actively maintained | 45,735 |
| [facets](https://www.drupal.org/project/facets) | 3.0.7 | 2026-09-05 | ^10.1 \|\| ^11 | no | **Seeking co-maintainer(s)** / under active development | 64,812 (3.0.x: 36,486) |
| [facets_pretty_paths](https://www.drupal.org/project/facets_pretty_paths) | 2.0.4 | 2025-10-15 | ^10 \|\| ^11 | no | Actively maintained | 7,699 |
| [better_exposed_filters](https://www.drupal.org/project/better_exposed_filters) | 8.0.2 (and 7.2.2) | 2026-12-21 | 8.0: ^11.4 \|\| ^12; 7.2: ^10.3 \|\| ^11 | **yes** (8.0.x) | Actively maintained | 253,181 |
| [views_infinite_scroll](https://www.drupal.org/project/views_infinite_scroll) | 2.0.4 | 2026-11-13 | ^10.1 \|\| ^11 | no | Minimally maintained | 98,806 |

Facets 3.0.7 submodules, from the tarball:
- `facets_exposed_filters`: adds facets directly in Views as exposed filters. This is the new Facets 3 way, and it pairs with Better Exposed Filters.
- `facets_summary` (experimental): a summary block of the current search.
- `facets_range_widget`: range widget and slider, useful for price.
- `facets_searchbox_widget`.
- `facets_rest`.
- `facets_demo`: a full working example with Facets Exposed Filters and suggested contrib modules.

**Typical commerce catalog pattern.** The official guide "Marketing products" (https://docs.drupalcommerce.org/v2/developer-guide/products/marketing-products/) builds the catalog like this:
- One Search API index with **Product** as the datasource, not Product variation.
- Variation data pulled in through nested properties (variation SKU and title) and a Variations field, which renders the add-to-cart form in results.
- Processors: Entity status, HTML filter, Ignore case and Index hierarchy for the category taxonomy.
- search_api_db as the backend, with the note that most production sites would prefer Solr or Elasticsearch.
- A Views page at `/product-catalog` with Facets blocks for Brand and Categories.
- Views caching must be set to "Search API (tag-based)" or facets break.

The guide does not cover price facets or variation-level attributes (color and size). For those, the common alternative (unverified as a documented recommendation) is indexing **Product variation** as the datasource, so attribute values and price are per row and filter accurately, then grouping or deduplicating by product in the view. Indexing products keeps one card per product but makes multi-valued attribute and price facets approximate. The book should present both and pick one deliberately. Kickstart's base recipe ships facets_pretty_paths for SEO-friendly facet URLs.

## 4. Theming Commerce

**Templates shipped by Commerce Core 3.4.0** (from the tarball):
- Product: `commerce-product.html.twig`, `commerce-product-variation.html.twig`, `commerce-product-attribute-value.html.twig`, `commerce-product-form.html.twig`.
- Cart: `commerce-cart-block.html.twig`, `commerce-cart-empty-page.html.twig`. The cart page itself is a View (`commerce_cart_form`).
- Checkout: `commerce-checkout-form.html.twig`, `commerce-checkout-form--with-sidebar.html.twig`, `commerce-checkout-pane.html.twig`, `commerce-checkout-progress.html.twig`, `commerce-checkout-order-summary.html.twig`, `commerce-checkout-completion-message.html.twig`, `commerce-checkout-completion-register.html.twig`.
- Order: `commerce-order.html.twig`, `commerce-order--user.html.twig`, `commerce-order--admin.html.twig`, `commerce-order-item.html.twig`, `commerce-order-item-title.html.twig`, `commerce-order-total-summary.html.twig`, `commerce-order-edit-form.html.twig`, `commerce-order-add-list.html.twig`, `commerce-order-item-inline-operations.html.twig`, `commerce-order-dashboard-metrics-form.html.twig`, `views-view--commerce-order-item-table-admin.html.twig`.
- **Order receipt email:** `commerce-order-receipt.html.twig`, plus `commerce-order-receipt--entity-print.html.twig` for PDF via Entity Print.
- Payment: `commerce-payment-method.html.twig`, `commerce-payment-method--credit-card.html.twig`, `commerce-payment--order-view.html.twig`, `commerce-payment-total-summary.html.twig`, `commerce-payment-information-gateway-summary.html.twig`, `commerce-admin-payment-form.html.twig`.
- Price: `commerce-price-plain.html.twig`, `commerce-price-calculated.html.twig`.
- Promotion: `commerce-promotion.html.twig`, `commerce-promotion-form.html.twig`, `commerce-coupon-redemption-form.html.twig`.
- Store: `commerce-store.html.twig`, `commerce-store-form.html.twig`.
- Tax: `commerce-tax-resources.html.twig`.
- Dashboard: `commerce-dashboard-*.html.twig`, `commerce-copy-link.html.twig`.
- SDC: `components/commerce-admin-card` and `components/commerce-status-badge`. These are admin-side components, not storefront ones.

**Contrib templates:**
- commerce_shipping: `commerce-shipment.html.twig`, `commerce-shipment-confirmation.html.twig` (shipment email), `commerce-shipping-information.html.twig`, `commerce-shipping-rates-empty.html.twig`.
- commerce_license: `commerce_license.html.twig`, `commerce-license-expire.html.twig` (expiry email).
- commerce_file: `commerce-file-download-link.html.twig`.
- commerce_stock_local: `commerce-stock-location.html.twig`.
- commerce_cart_flyout: offcanvas and flyout templates, as overridden in Belgrade.

**Olivero and Claro:** no Commerce-specific Olivero or Claro templates were found in core 3.4.0. Commerce uses its own CSS libraries, and its admin UI (3.3+ order dashboard, SDC cards) is designed for Claro and Gin. Kickstart uses Gin as the admin theme, per The Drop Times (https://www.thedroptimes.com/node/47636). Specific Olivero glitches are unverified.

**Belgrade (Kickstart's storefront theme):** https://www.drupal.org/project/belgrade
- Latest 3.1.0 (2026-08-12), `^10 || ^11`, **no D12**. Maintained by Centarro. 1,283 sites.
- Bootstrap 5, standalone (`base theme: false`), with **`starterkit: true`**, so it can be cloned with core's `generate-theme` command.
- Ships SDCs in `components/` (teaser-card, teaser-zoom, teaser-belgrade, content-pane, fieldset-pane).
- Overrides most Commerce templates (product teasers and layout, attribute value `--size`, checkout focused and sidebar, cart flyout, payment method) and integrates with Layout Builder (`bootstrap_styles`, `commerce_kickstart_layout_builder`).
- commerce_kickstart_base requires `belgrade ^3`.

This makes Belgrade a natural reference for the book's "basic store theme". The book could either build a starterkit-derived theme from Belgrade or build an Olivero-based subtheme.

**Canvas / Experience Builder:** Drupal Canvas (formerly Experience Builder) is at 1.14.2 (2026-12-16), `^11.4.8 || ^12` (https://www.drupal.org/project/canvas). No Commerce-specific Canvas integration (for example, Commerce product or add-to-cart components) was found: unverified, and likely absent. The `experience_builder` project stopped at 0.7.4-alpha1 (2025-08-25).

## 5. Perishables, digital goods, preorders, attribute rendering

- **Perishable goods / best-before dates:** **no contrib module found.** These machine names returned no project: commerce_best_before, commerce_expiry, commerce_product_expiry, commerce_stock_expiry, commerce_lot, commerce_lots, commerce_batch. commerce_stock has no lot or expiry tracking. A book chapter would have to model this itself, for example:
  - a date field on variations, or on stock transactions through commerce_stock's transaction data;
  - an availability checker or order processor that blocks expired stock;
  - shipping restrictions (express-only methods through commerce_shipping conditions);
  - delivery dates through commerce_timeslots.

  Weight comes from physical (`physical_measurement` on the variation, using the shipping "weight" trait).
- **Digital downloads:** commerce_file 8.x-2.4 (on commerce_license 3.1.x) sells access to files with download limits and expiry. commerce_license also covers role and subscription-style access, and with commerce_recurring (2.0.0-alpha1, no stable for D11 on 2.x; 8.x-1.0-rc4 for D9–11) gives subscriptions. Shipping is skipped for non-shippable order item types, which is standard Commerce Shipping behavior.
- **Preorders:** **no D8+ module.** `commerce_preorder` has only D7 releases (https://www.drupal.org/node/2000436). An older feature request suggests commerce_stock might cover backorders (https://www.drupal.org/node/2834971). Practical approach: commerce_stock without enforcement (allowing negative stock acts as a backorder), plus a custom "available from" field and a checkout message, or a separate order type with its own workflow.
- **Backorders:** no `commerce_backorder` project. The same commerce_stock approach applies.
- **Attribute rendering:**
  - Core's attribute form offers three element types: select list, radio buttons, and **"Rendered attribute"** (`commerce_product_rendered_attribute`, in `ProductAttributeForm.php`). Rendered attribute renders each attribute value entity, so fields added to the attribute value bundle (an image, or a color field) show as clickable swatches. Template: `commerce-product-attribute-value.html.twig`. Belgrade adds `commerce-product-attribute-value--size.html.twig`.
  - **Color swatches:** use [color_field](https://www.drupal.org/project/color_field) on the attribute value bundle. Its latest stable is 3.0.2 (2025-03-31, `^9 || ^10 || ^11`); 3.1.0-beta1 came out 2026-06-30. It has **no D12** release, is minimally maintained, and has 50,085 sites. Then theme it through the rendered attribute template.
  - There is no `commerce_attribute_swatch` project. commerce_fancy_attributes (D7 and early D8) is obsolete because its feature moved into Commerce 2.x core (https://www.drupal.org/project/commerce_fancy_attributes).
  - For different attribute sets per product type (clothes: color and size; computer parts: socket, RAM type, capacity), Commerce core's per-variation-type attribute assignment covers it. No contrib is needed.

## Gaps and risks

- **Drupal 12 is two weeks old and Commerce Core has no D12 release.** D12 support exists only in `commerce` 4.x-dev, and 4.0 also removes deprecated APIs. The book should target **Drupal 11.x with Commerce 3.4** unless it is willing to wait for Commerce 4.0. The upstream dependencies (address, entity, profile, state_machine) also need D12 releases (unverified).
- Modules that already declare D12 in a release: commerce_shipping 3.0.7, physical 8.x-1.6, commerce_paypal 2.2.1, commerce_braintree 8.x-1.10, commerce_authnet 2.2.0, commerce_currency_resolver 2.1.0, commerce_import 2.0.11, commerce_cart_links 1.3.0, search_api 8.x-1.44, search_api_autocomplete 8.x-1.13, better_exposed_filters 8.0.x, google_tag 2.1.0 and canvas 1.14.x. Some are dev, alpha or beta only: commerce_recurring 2.x, commerce_pricelist 3.x, commerce_api 2.x, commerce_email 2.0.x, commerce_avatax 2.0, commerce_usps 3.x, commerce_canadapost 2.0.x, commerce_purchase_order 2.2 and commerce_valitor 2.0.
- **No D12 release at all yet:** commerce_stock, commerce_license, commerce_file, commerce_stripe, commerce_wishlist, commerce_giftcard, commerce_variation_bundle, commerce_vado, facets, facets_pretty_paths, views_infinite_scroll, search_api_solr, color_field, belgrade, the Kickstart recipes, commerce_invoice, commerce_reports, commerce_cart_flyout, commerce_ajax_atc and others.
- **No stable release on D10/D11:**
  - commerce_wishlist (rc1)
  - commerce_reports (rc4)
  - commerce_api (rc8)
  - commerce_ajax_atc (rc4)
  - commerce_recurring (rc4 / alpha1)
  - commerce_fedex (alpha2)
  - commerce_feeds (alpha5)
  - commerce_shipping_weight_tariff (alpha2, no D11 tag)
  - commerce_dhl_express (beta1, D10 only)
  - commerce_bulk (beta3, D10 only)
  - commerce_pos (alpha3, D10 only)
  - commerce_klarna_payments (beta8)
  - commerce_conditions_plus (beta2)
- **Abandoned, obsolete or unsupported:**
  - commerce_product_bundle (alpha3, 2021)
  - commerce_inventory (2018)
  - commerce_order_number (obsolete, use core number patterns)
  - commerce_demo (D9 max; superseded by commerce_kickstart_demo)
  - commerce_donate
  - commerce_rental
  - commerce_wishlist_api
  - commerce_vipps
  - commerce_dibs
  - commerce_shipengine
  - commerce_packaging
  - commerce_klaviyo (D8 only)
- **Stuck below D11:** commerce_variation_add_to_cart (^9 || ^10), commerce_choose_price (D9 stable), commerce_migrate (4.0.1 declares >=9.3 || 10), commerce_pickup and commerce_product_restriction.
- **Maintenance-capacity risks:** facets (seeking co-maintainers, and central to the catalog chapters), physical (minimally maintained, but central to weight-based shipping), commerce_cart_flyout, color_field and views_infinite_scroll (minimally maintained).
- **Content gaps that will need custom code in the book:** perishables and best-before dates, preorders and backorders, donations (no healthy module), DHL rates, and Commerce-aware Canvas components.
- Release date discrepancies: Centarro's blog dates for 3.1.0 and 3.2.0 differ from drupal.org's release timestamps by one to three weeks. This report uses drupal.org dates and gives Centarro's in brackets.
