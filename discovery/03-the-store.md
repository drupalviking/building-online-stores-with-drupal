# The store the reader builds

The author's brief (2026-12-22): the book's store sells everything, so that the book can cover many kinds of web stores: clothes with colors and sizes, food sold by weight (perishables too), books, music, computer parts with their own kinds of attributes, and digital goods. Views, facets and more on top. The store ships with a basic store theme, so the project looks good at the end.

Each department is chosen because it teaches something the others don't. This file maps departments to what they teach, so the outline (`02-draft-outline.md`) can give each feature one home and not repeat it.

## The store: Dunmore & Daughters

**Decided (the author, 2026-12-22): the store is Dunmore & Daughters**, in Ireland, with a second store in the UK later in the book (`05-country-and-stores.md`). The name breaks with "& Sons", which was on every second shop sign in its day, and that gives the store its story.

### The back story

Every person and place here is fictional. Decided by the author (2026-12-22): the founder, his daughters, the year. The rest was picked by Claude at the author's request; change anything.

- **1937.** **Patrick Dunmore** opens a general store in **Clooraghan**, a small fictional town on the west coast of Ireland, in County Clare. The town's name comes from the *clúracán*, the leprechaun's cousin in Irish folklore, who haunts wine cellars. Patrick sells groceries at the long counter, work clothes, a shelf of books, newspapers, and has a gramophone in the corner. A web search found no real place called Clooraghan; the nearest real name is the townland Cloonooragh ([logainm.ie](https://www.logainm.ie/en/34379)). "Ballylepreen" was ruled out, being too close to the real Ballyporeen.
- **The sign.** Patrick has four daughters, **Mary, Margaret, Bridget and Niamh**, and no sons. When he retires, he hands the shop to them. The sign painter asks "& Sons?" and is told "& Daughters". The sign is still over the door, and it's the store's logo. (Niamh is there for its pronunciation, "Neeve": a small, friendly moment for readers who don't know Irish names.)
- **The daughters' shop.** Each daughter takes a part of the shop: **Mary** the groceries at the long counter (the pantry's roots), **Margaret** the clothing (knitwear, later T-shirts and hoodies), **Bridget** the books, and **Niamh**, the youngest, the record corner (vinyl, later CDs).
- **Today, the fourth generation.** Patrick's great-grandchildren, four cousins, run the store, each with a department:
  - **Aoife** runs the shop and the **pantry**: local bread, cheese, honey, coffee roasted in town; perishables, sold by weight.
  - **Orla** runs the **clothing** department, Margaret's old corner.
  - **Ciarán** runs **books and records**, and knows which customers want the vinyl and which the download. He's the first son behind the counter in ninety years, and the family's running joke is that he'll never get his name on the sign.
  - **Saoirse** ("Seer-sha", another name to say out loud), the youngest, started the **computer corner** and the **downloads** (e-books, the shop's own photo pack of the coast, gift cards). She wants the web store, and she is the reader's client, who asks for each chapter's feature.
- **2027: ninety years.** The web store is built for the shop's 90th anniversary. That's why the reader builds it now, and it gives the store an anniversary sale for the promotions chapter.
- **After Brexit**, the web store's customers in Britain pay customs and wait for parcels. The family opens a small UK shop with its own warehouse in Britain: that's Chapter 33's second store.

### A brand for the theme

The store needs a brand for its theme (Part 5): the sign's lettering as the logo, a color or two from the shopfront, openly licensed fonts. Simple, made by us, CC BY-SA like the rest of the book. Example product data (names, photos, descriptions) must be openly licensed too: see `research/product-photos.md`.

## Departments

| Department | Products (examples) | What it teaches |
|---|---|---|
| **Clothing** | T-shirts, hoodies, socks | Product attributes (color, size), the variation matrix, the add-to-cart form and its attribute widgets (select, radios, rendered attributes, color swatches), images per color, stock per variation, a size guide. |
| **Pantry** (food) | Coffee beans, cheese, honey, fresh bread, frozen fish | Weight on variations (`physical`), packs as variations (250 g / 500 g / 1 kg) versus sold by weight (decimal quantities, price per kg), a reduced tax rate for food, perishables: best-before dates, delivery dates and time slots, "local delivery only" and chilled shipping as shipping restrictions, no returns. |
| **Books** | Novels, cookbooks, a local history book | Product fields versus attributes (author, ISBN, publisher are fields; format is the attribute), one product with physical and digital variations (hardcover, paperback, e-book), shippable and non-shippable variations in one order, preorders (release date), a different tax rate for e-books in some countries. |
| **Records** (music) | Vinyl, CDs, downloads, band T-shirts | Formats as variations (vinyl, CD, FLAC, MP3), track lists, audio previews with Media, digital downloads (files behind the purchase), cross-selling (the band's T-shirt from the clothing department). |
| **Computers** | CPUs, graphics cards, memory, storage, cables | Many product types with different attribute sets, "spec" fields versus customer-chosen attributes, the attribute explosion problem, faceted search on specs (socket, capacity, interface), compatibility between products, bundles ("build a PC"), price lists for business customers. |
| **Downloads** | Software licenses, e-books, a photo pack, a subscription, gift cards | Licenses (`commerce_license`), files (`commerce_file`), recurring billing (`commerce_recurring`), gift cards, orders with nothing to ship (a checkout without shipping), access granted by a purchase (a role). |

Added by the author's decision (2027-01-01: all of them, to cover almost everything with context). The people and events are proposals; change anything:

| Department | Products (examples) | What it teaches |
|---|---|---|
| **Services** | Orla's knitting lessons (Margaret's knitwear carried on), Aoife's bread and coffee workshops, online lessons | Selling time: dates, seats and booked time slots, access to online lessons (the lesson studio module, which the book may name), gift cards for lessons, cancellations and rescheduling. |
| **Tickets** | The centenary céilí in the town hall in 2037 (the store turns 100), on sale ten years ahead: adult, child and family tickets | A capacity shared across ticket types, attendee details in checkout, a PDF ticket attached to the receipt email, checking tickets at the door, sold out and waiting lists. Problems from real ticket stores, explained in general terms. |
| **Donations** | The anniversary fund for the town hall's roof; "pay what you want" for the photo pack | A price the customer sets (suggested amounts, a minimum), no VAT on donations, a donation added in the cart, recurring donations. |
| **Gifts** | The 90th anniversary range: the enamel mug, the tote bag and the shopfront print (the Shopfront Hoodie is in Clothing) | Added in Chapter 3 (2027-01-01) for goods that belong to no other department: product and variation types, variations without attributes, media for product images. |

## Things that cut across departments

These belong to the store, not to a department, and each gets one chapter or section:

- **The store entity(-ies)**: one store, or a second store to teach multi-store (an outlet store, or a store in another currency/country).
- **Currencies and prices**: one currency or several (the reader's country varies; the book can use one main currency and show a second).
- **Taxes**: VAT (EU/UK, with reduced rates for food and books) and US sales tax as the two models. Which one the store uses is a story decision.
- **Shipping**: flat rate, by weight, free over an amount, local delivery, pickup in store; shipping restrictions per product type.
- **Payments**: the manual gateway (bank transfer, pay on pickup, on account), the example gateway, and Stripe and PayPal in test mode, both in full (2027-01-01).
- **Customers**: guest checkout, accounts, the address book, wishlists, order history.
- **Promotions**: a sale on one department, coupons, "buy 2 get 1", free shipping over an amount.
- **Catalog and search**: categories per department, Views listings, Search API indexes, facets per department (size and color for clothes, specs for computers, format for books and records, price range everywhere).
- **The store theme**: product page, product cards, the catalog with facets, mini-cart, cart, checkout, order receipt emails; dark mode and accessibility as in Book 2.
