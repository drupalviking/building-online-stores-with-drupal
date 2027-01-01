# Lessons from real stores

What the author's own Commerce sites teach, collected 2026-12-22 from their `composer.json`, exported config, custom modules and docs. **Background only:** the books never mention the author's own projects or clients without their explicit OK (a standing rule from Books 1–2). The lessons go into the book as generic problems and solutions. The author's decision (2027-01-01): the car-parts store, the board-game association and the musician's sites are never named; the lesson studio may be, because it will become a module on drupal.org.

## The sites

| Site | Commerce modules | What's interesting |
|---|---|---|
| A car-parts and fuel store | commerce, commerce_shipping, commerce_stock, commerce_variation_cart_form, commerce_add_to_cart_link, an Icelandic payment gateway (patched), search_api, facets | The most complete store. 8 product types (tires, rims, fuel, charging stations, car accessories, pet products, staff products, default) and ~40 product attributes. Separate Search API indexes for tires and rims, with facets on width, profile, rim size, manufacturer and type. Manual gateways for bank transfer and "charge to account". Custom modules for simple stock, extended attribute admin, an accounting-system (ERP) sync, and lookups by license plate. |
| A board-game association | commerce, commerce_pricelist, search_api, facets | Event tickets as a product type; a custom module that shares a daily capacity across ticket bundles; price lists for hotel rooms per season; a PDF ticket generated and attached to the receipt email; the variation's price and description shown in the add-to-cart form and updated by AJAX. |
| A musician's site | commerce (from a recipe), commerce_shipping | Commerce came in with a site recipe: T-shirts with color and size attributes, a header cart block. On a site that doesn't sell yet, the cart had to be hidden. Gift cards for lessons are planned. |
| A lesson platform (`lesson-studio-dev`) | commerce, commerce_giftcard, commerce_license | Selling access (licenses) and gift cards for lessons. |

## Lessons for the book

- **Attributes versus fields.** The car-parts store has attributes per manufacturer (`rim_finish_borbet`, `rim_model_moose`…): every manufacturer's finishes became their own attribute, because attribute values are shared across all products that use the attribute. That's the "attribute explosion", and the computers department should show it and the way out: attributes only for what the customer picks, fields (or taxonomy) for specs, facets on fields.
- **Search per product type.** Tires and rims got their own Search API indexes and facets, because their specs have nothing in common. The book can show one index for the whole store and per-department facets, then discuss when separate indexes are worth it.
- **Stock is harder than it looks.** One site wrote its own simple stock module rather than use `commerce_stock`; the other enforces a shared capacity across bundles. The stock chapter has to check `commerce_stock`'s state on Drupal 11/12 honestly and show a simple alternative.
- **Payment gateways get patched.** A local gateway needed a patch for the amount it sent. Gateways are the most country-specific part of Commerce; the book uses Stripe/PayPal in test mode plus the manual gateway, and a box on finding and judging a local gateway.
- **Manual gateways are real business.** Bank transfer and "on account" are common for small and B2B stores; the manual gateway deserves a proper section, not a footnote.
- **The receipt email carries business needs.** A PDF ticket attached to the receipt. The order emails chapter should show how to change the receipt and attach something to it.
- **Showing the selected variation.** Showing a variation's price and description in the add-to-cart form, updated by AJAX, needed custom code. Check what Commerce and contrib do today (variation field injection) before teaching custom code.
- **Recipes bring Commerce in with choices made.** A recipe that adds Commerce adds a header cart and product types the site may not want. The book can build the store by hand first and show recipes at the end (or the reverse), and should say how to remove what a recipe added.
- **Multilingual drift.** On an Icelandic site, the locale module re-translates ~18 Commerce and Metatag config objects after `config:import` ("Store" → "Verslun"), which shows as config drift. If the book's store is multilingual (Book 1 had English and Spanish), this belongs in the multilingual section.
- **ERP and accounting sync.** Real stores sync products, stock and orders with an accounting system. A chapter (or a box) on importing products and exporting orders (Migrate/Feeds, webhooks) is worth having.
- **Price lists for seasons and customer groups.** `commerce_pricelist` handled seasonal hotel prices; the computers department can use it for business customers.
