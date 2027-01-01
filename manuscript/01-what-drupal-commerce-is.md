# What Drupal Commerce Is, and the Store We'll Build

On the main street of Clooraghan, a small town on the west coast of Ireland, there's a shop with a green front and a painted sign over the door: **Dunmore & Daughters**.

Patrick Dunmore opened it in 1937 as a general store: groceries at the long counter, work clothes on the shelves, a rack of books and newspapers, and a gramophone in the corner that played whatever records had come in on the Friday bus. Patrick had four daughters, Mary, Margaret, Bridget and Niamh (say "Neeve"), and no sons. When he retired, he handed the shop to them, and the sign painter came round to change the sign. "Dunmore & Sons?" he asked, because that's what every second sign in Ireland said back then. "Dunmore & Daughters," he was told. The sign is still there.

Ninety years later, the shop is run by Patrick's great-grandchildren, four cousins. Aoife runs the shop and the pantry: local bread, cheese, honey, and coffee roasted in town. Orla runs the clothing, in the corner where her grandaunt Margaret sold knitwear. Ciarán runs the books and the records, and knows which customers want the vinyl and which want the download (he's the first son behind the counter in ninety years, and the family's running joke is that he'll never get his name on the sign). And Saoirse (say "Seer-sha"), the youngest, started the computer corner and the downloads.

In 2027 the shop turns ninety, and Saoirse has a plan for the anniversary: a web store. Not a page with the opening hours and a phone number, but a real store, where people can buy everything the shop sells, from a kilo of coffee to a graphics card, from a hoodie to a ticket for the céilí. She's asked us to build it, and that's what this book does. Saoirse is our client: at the start of most chapters, she tells us what she needs next.

In this chapter we look at:

- What Drupal Commerce is, where it came from, and who looks after it.
- What Commerce does for a store, and what it leaves to you.
- Commerce's building blocks: stores, products, variations, orders, payments and the rest, and how one order moves through them.
- The store we build in this book, department by department, and why every upcoming date in it is in 2037.
- If you know WooCommerce or Shopify: what things are called here.
- What you need to follow along, and which parts you can skip.

There's nothing to install in this chapter. Get yourself a cup of coffee (Aoife would insist on the local roast), and let's get the big picture first. We install Drupal and Commerce in the next chapter.

## What is Drupal Commerce?

**Drupal Commerce** is a set of modules that turn a Drupal site into an online store. It gives Drupal the things a store needs and a website doesn't: products with prices, a shopping cart, a checkout, orders, payments, taxes and promotions. Everything else, the pages, the menus, the users, the search, the look of the site, is the Drupal you already know.

That's the first thing worth understanding about Commerce: **it isn't a shop with a website bolted on, it's a website that can sell**. The store and the rest of the site are the same thing. A page about Aoife's bread can have a button that puts the bread in the cart. A blog post about the céilí can sell the tickets. A product is content like any other: it has fields, it has a page, it can be listed in a view, it can be searched, and it can be translated. If you've built a Drupal site, you already know most of what you need to build a store; this book is about the rest.

Commerce is **open source**, under the GNU General Public License, like Drupal itself. It's free to download and use, there's no license fee, and there's no percentage of your sales going to anyone. You host the store where you like, you own every product, every customer record and every order, and if you want to move your store somewhere else one day, nothing stops you. For a shop that has been in the same family for ninety years, that matters: the Dunmores don't rent their shop front, and they shouldn't have to rent their web store either.

> **Drupalism:** In Drupal Commerce, a **store** isn't the website. It's a thing *inside* the website: a record with a name, an address, the currencies it accepts and the countries where it charges tax. A site can have one store or many. Dunmore & Daughters starts with one, in Ireland, and opens a second one in the UK late in the book, on the same site.

### A short history

Drupal has had online stores for almost as long as it has had modules.

The first widely used store module was **Ubercart**, in the days of Drupal 5 and 6 (its 1.0 release came out in 2008). Ubercart was a complete shop in a box: products, a cart, a checkout and payments, all in one package, with its own way of doing things. It was very popular, and it showed that people wanted to sell things with Drupal. It also showed the limits of the shop-in-a-box approach: when a store needed something Ubercart hadn't planned for, it was hard to bend.

One of Ubercart's lead developers, Ryan Szrama, co-founded a company called **Commerce Guys** in 2009, to build a new kind of store for Drupal 7. The idea was the opposite of Ubercart's: instead of a finished shop, a **framework** for building shops, made of Drupal's own building blocks. Products would be entities with fields, like any other content on the site. Listings would be views. Rules would decide what happened when an order was placed. **Drupal Commerce 1.0** came out in August 2011.

When Drupal 8 arrived, with its new object-oriented core, the Commerce team rebuilt Commerce from the ground up for it. **Commerce 2.0** came out in September 2017, and it's the Commerce this book is based on: nearly everything in it is an entity, the checkout is made of plugins you can rearrange, and libraries for addresses, currencies and taxes (written by the same team, and used well outside Drupal) do the hard international work.

Along the way, the company changed too. In 2016 it spun off its hosting business (which became Platform.sh), and in 2019 Commerce Guys renamed itself **Centarro**. Centarro still maintains Drupal Commerce, and many of the contributed modules around it, as open source. It also sells support and services, which is how it pays for the work.

**Commerce 3.0** came out in January 2025. Despite the new number, it isn't a rewrite: it's Commerce 2 made ready for Drupal 10.3 and Drupal 11, with old, deprecated code removed. A Commerce 2 store upgrades to 3 without rebuilding anything, as long as its own custom code kept up with the changes. This book uses Commerce {{ number:commerce_version }} on Drupal {{ number:drupal_version }}.

And the next one is on its way: **Commerce 4**, for Drupal 12, had its first alpha releases in December 2026. We'll come back to it in the last chapter, when we look at where to go next.

Today, drupal.org counts about {{ number:commerce_usage }} sites using Drupal Commerce. Interestingly, about {{ number:commerce7_usage }} of them still run Commerce 1 on Drupal 7, which reached its end of life in January 2025. Stores live a long time, and moving one is work. That's one of the reasons this book pays so much attention to keeping things up to date.

## What Commerce does, and what it leaves to you

Commerce itself is one project on drupal.org, with a set of modules inside it. Here's what comes in the box, in the order we meet them in this book:

- **Stores** (Commerce Store): the store entity, its address, currencies and tax registrations.
- **Prices** (Commerce Price): currencies, the price field, and the rules for showing a price in the right format for each country (1.234,50 € in Germany, €1,234.50 in Ireland).
- **Products** (Commerce Product): products, variations, attributes, and the **Add to cart** form.
- **Orders** (Commerce Order): orders, order items, the order workflows, and the order receipt email.
- **The cart** (Commerce Cart): the cart, the cart block and the cart page.
- **Checkout** (Commerce Checkout): checkout flows, made of steps and panes you can rearrange.
- **Payments** (Commerce Payment): payment gateways, stored payment methods, payments and refunds, plus an example gateway for learning.
- **Promotions** (Commerce Promotion): offers, conditions and coupons.
- **Taxes** (Commerce Tax): tax types, with the EU's VAT rules built in, and prices with or without tax.
- **Number patterns** and the **log**: order numbers, and a history of what happened to each order.

That's a lot, and it's enough to run a simple store. But a look at Saoirse's plans shows what isn't on the list:

- **Shipping.** Commerce core doesn't know what a parcel is. Weights, shipping methods and rates come from a contributed module, Commerce Shipping, which the same team maintains.
- **Stock.** Commerce core doesn't count how many hoodies are left. Stock tracking comes from contributed modules, or from a little code of our own, and we look at both.
- **Subscriptions, licenses, downloads, gift cards, tickets, bookings.** All contributed modules, of very different ages and states of health.
- **Payment providers.** Commerce knows what a payment gateway is, but the gateways for Stripe, PayPal and hundreds of others are contributed modules, one per provider.
- **Search and facets.** Drupal's own Search API and Facets modules, which work with any content, products included.
- **Accounting.** Commerce keeps the orders, and with a contributed module it makes invoices, but it doesn't keep your books. Getting orders, payments and refunds into an accounting system is a job for an integration, and there are as many accounting systems as there are accountants. Part 6 has a chapter on how to go about it, whatever system yours uses.

This is the honest part: **Commerce is a toolkit, and we assemble the store ourselves**. That means choosing modules, judging whether each one is healthy, and keeping all of them up to date. Some of the modules we need are in excellent shape. Some are small, or slow, or not yet ready for the newest Drupal. And a few things Saoirse wants don't exist at all yet.

It also means we can build exactly the store the Dunmores need, rather than the store a vendor decided everyone needs. Nothing is hidden: when a module misbehaves, we can read its code, find its issue queue, and fix it, for ourselves and for everyone else who uses it. That's what this book does. Every contributed module we use gets a short box the first time it appears, with its version, whether it's ready for Drupal 11 and 12, how many sites use it and who looks after it. When one falls short, we help fix it, and when something is missing altogether, we write it as a module of our own and publish it on drupal.org for anyone to use.

## Commerce's building blocks

Before we build anything, it helps to know the words. Commerce has a handful of building blocks, and almost all of them are **entities**: Drupal's general name for the things a site stores, like nodes, users and taxonomy terms. Being entities means they have fields, they can be listed in views, and they can be changed with the same tools as the rest of the site.

![A diagram of Commerce's building blocks: a store; a product with three variations, each with attribute values for color and size; an order with order items pointing at variations, adjustments for tax and a promotion, a payment through a payment gateway, a billing profile, and a shipment with a shipping profile](images/01-building-blocks.png)
*Figure 1.1: Commerce's building blocks, and how they connect. The shipment comes from Commerce Shipping, a contributed module.*

**The store.** As we saw above, the store is a record of the business itself: Dunmore & Daughters, Main Street, Clooraghan, selling in euro, registered for VAT in Ireland. Products belong to stores, and orders are placed in a store.

**Products and variations.** This is the one idea that trips up almost everyone at first, so let's take it slowly. What you see on a product page, a hoodie, is a **product**: it has a title, a description, photos, a department. But you can't buy "a hoodie". You buy a *green hoodie in size M*. That thing, the one you can actually put in a cart, with its own price and its own SKU (*stock keeping unit*, the code that identifies it), is a **product variation**. One product has one or more variations. A book has a hardback, a paperback and an e-book; a bag of coffee has 250 g, 500 g and 1 kg.

> **Drupalism:** In Commerce, the thing a customer buys is always a **variation**, never the product. Even a product that comes in only one form has exactly one variation. The product is the shop window; the variation is what goes in the bag.

**Attributes.** The differences between variations are **attributes**: color and size for the hoodie, format for the book, weight for the coffee. An attribute has **values** (Green, Navy, Grey; S, M, L, XL), and the **Add to cart** form turns them into the choices on the product page. Attributes have a cousin that looks a lot like them: ordinary **fields**. The author of a book is a field; whether you want the hardback or the paperback is an attribute. Knowing which is which, for every kind of product, is a question this book asks again and again, because getting it wrong is the most common way a Commerce store gets into a tangle.

**Product types and variation types.** Like Drupal's content types, Commerce has **product types** and **variation types**, each with its own fields and attributes. A hoodie and a graphics card have nothing in common except a price, so they get different types.

**Orders and order items.** When a customer adds something to the cart, Commerce creates an **order**, and in it an **order item**: one line of the order, saying "2 × green hoodie, size M, at €45 each". An order item points at the variation that was bought, but it keeps its own copy of the title and the price, so that the order stays correct even if the product changes later.

> **Drupalism:** In Commerce, **the cart is an order**. It's an order that hasn't been placed yet, in the *Draft* state, with a flag that says it's a cart. When the customer finishes checkout, the same order moves on to its next state. There's no separate "cart" thing that turns into an order at the end.

**Adjustments.** The price of an order isn't only the sum of its items. Taxes are added, promotions take something off, shipping adds a charge. Each of these is an **adjustment**: a line that changes the total, with a label ("VAT (23%)", "Anniversary sale", "Shipping") and an amount. Adjustments aren't entities; they live inside orders and order items. Commerce recalculates them whenever the order changes, so the total is always right.

**Payments.** A **payment gateway** is a connection to someone who moves money: Stripe, PayPal, a bank, or nobody at all (the *manual* gateway, for "pay by bank transfer" or "pay when you collect"). A **payment** is one movement of money for one order, with its own state: authorized, completed, refunded. A customer can store a card as a **payment method** for next time, but the card's details never reach our site: they stay with the payment provider.

**Profiles.** Addresses belong to **profiles**, from a module called Profile. An order has a billing profile, and a shipment has a shipping profile. Customers who have an account get an **address book**, with the profiles they've used before.

**Shipments.** With Commerce Shipping installed, an order that needs posting gets one or more **shipments**: what goes in each parcel, where it's going, and how it's sent.

### One order, from cart to parcel

Here's how those blocks work together when a customer buys a green hoodie from the web store.

![The life of one order, left to right: Add to cart creates a draft order marked as cart; checkout collects the customer's details, the shipping method and the payment; Place order moves the order from Draft to Fulfillment and takes the payment; the shop packs and posts the parcel, and the order moves to Completed](images/01-one-order.png)
*Figure 1.2: The life of one order, in the Fulfillment workflow.*

1. **Add to cart.** The customer picks Green and M on the hoodie's page and clicks **Add to cart**. Commerce finds the right variation, creates a draft order marked as a cart (or uses the one they already have), and adds an order item.
2. **The cart.** The cart page lists the order items. The customer can change quantities or remove things, and each change recalculates the adjustments.
3. **Checkout.** The customer goes through the checkout flow: logging in or continuing as a guest, giving a billing and shipping address, choosing a shipping method, reviewing the order, and paying. Each step is a page made of **panes**, and we can move panes between steps, remove them, or add our own.
4. **Place order.** When the payment goes through, the order is **placed**. It gets its order number, stops being a cart, and moves out of *Draft*. Which state it moves to depends on its **workflow**: in the simplest workflow, the order is *Completed* straight away; in the *Fulfillment* workflow, it waits in *Fulfillment* until someone has packed it. The customer gets a receipt by email.
5. **Fulfillment.** Orla packs the hoodie and posts it, marks the order as fulfilled, and the order becomes *Completed*.

Almost every chapter in this book changes something along that road: a new kind of product, a new pane in checkout, a new adjustment, a new payment gateway. Keep the picture in mind, and each new piece will have a place to go.

## The store we'll build

The web store of Dunmore & Daughters sells everything the shop sells, and that's on purpose. Every kind of product teaches something the others don't, so together they cover most of the kinds of online store you're likely to build one day.

The book is in six parts.

**Part 1, Foundations**, installs Drupal and Commerce, sets up the store, and creates the first products: the **clothing** department, Orla's T-shirts, hoodies and socks in colors and sizes, where we meet attributes properly. Then prices and currencies.

**Part 2, Selling**, builds everything between a product page and a parcel: the cart, checkout, orders, payments (the manual gateway for bank transfers, then Stripe and PayPal, all in test mode), taxes, promotions and coupons, shipping, and stock.

**Part 3, The departments**, takes one department per chapter, each with its own puzzle:

| Department | Who runs it | What it teaches |
|---|---|---|
| The pantry: coffee, cheese, honey, bread | Aoife | Products sold in packs or by weight, a lower VAT rate for food, best-before dates, delivery slots, and "local delivery only". |
| The bookshop | Ciarán | Fields against attributes once more, printed and digital versions of the same book, preorders. |
| The record shop | Ciarán | Vinyl, CDs and downloads as variations, track lists, audio previews, selling the band's T-shirt alongside. |
| The computer department | Saoirse | Many product types with their own specifications, the "too many attributes" trap and the way out, bundles, prices for business customers. |
| Downloads | Saoirse | Selling files and licenses: e-books, the shop's own photo pack, software. Orders with nothing to post. |
| Subscriptions and gift cards | Saoirse | Recurring payments, and gift cards as products and as a way to pay. |
| Lessons and workshops | Orla and Aoife | Selling time instead of things: Orla's knitting lessons, Aoife's bread and coffee workshops, places that run out, and online lessons. |
| Tickets | The whole family | The store's **centenary céilí**: tickets of several kinds that share one hall, attendee details, and a PDF ticket with the receipt. |
| Donations | The whole family | The anniversary fund for the town hall's roof: a price the customer chooses, and no VAT. |

**Part 4, Finding products**, builds the catalog with Views, then search with Search API, then facets: size and color for clothes, format for books and records, specifications for computer parts, and price everywhere.

**Part 5, The store theme**, gives the store a look of its own, a theme made from Drupal core's Starterkit. The general parts of the theme (the layout, header, footer, typography and colors) come ready-made with the book's code, so these chapters spend their pages on Commerce's own parts: product pages, product cards, the mini-cart, the cart, checkout and the emails. Until then, the store's public pages use Default Admin, the one theme Drupal 11.5 turns on, and every chapter shows what its screens look like there.

**Part 6, Running the store**, covers customers and their accounts, importing products, connecting the store to an accounting system, a **second store in the UK** (with its own currency, warehouse and tax rules), and going live.

%% A tour of the finished store with screenshots goes here once the store is built: the front page, a product page, the cart, checkout, the order in the admin, and the UK store. %%

> **About the dates in this book**
>
> Some of the things the Dunmores sell happen on a date: Orla's knitting lessons, Aoife's workshops, the céilí. And a date that has passed can't be sold any more: the lesson drops off the list of upcoming lessons, and its **Add to cart** button goes away.
>
> If we put those events in the months after this book was written, they would be gone by the time you read it, and your screens wouldn't match ours. (We learned this the hard way in *Theming Drupal*, whose hiking club's upcoming hikes had all happened within weeks.) So **every upcoming date in this book is in 2037**. That's why the store's centenary céilí, a hundred years after Patrick Dunmore opened the shop, is already selling tickets ten years ahead. The Dunmores like to plan. ;-)
>
> Why 2037, and not further away? Some software still stores times as a count of seconds since 1 January 1970, in a number that runs out on 19 January 2038: it's known as the *year 2038 problem*. Dates in 2037 stay clear of it, wherever they end up. On your own store, you'd use real dates.
>
> Dates that are counted from today, like the delivery slots in the pantry, and dates you create yourself, like the date you place a test order, are today's dates.

## Coming from WooCommerce or Shopify?

If you've built a store before, it was quite possibly on WooCommerce or Shopify. Much of what you know carries over; some of it is called something else here, and a few things work differently enough to be worth a warning.

**WooCommerce** is open source too: a plugin for WordPress, under the GPL, like Drupal and Commerce. **Shopify** is a different kind of thing: a hosted, proprietary service. You rent the store from Shopify, on Shopify's servers, with Shopify's rules.

| In WooCommerce | In Shopify | In Drupal Commerce |
|---|---|---|
| Simple product | Product without options (it has one default variant) | A product with one variation |
| Variable product | Product with options | A product with several variations |
| Attributes, used for variations | Options (Size, Color) | Attributes and their values |
| Variation | Variant | Variation |
| Product categories and tags | Collections, product type, tags | Taxonomy terms, and views |
| Extensions and plugins | Apps | Contributed modules |
| Cart and checkout pages | Cart and checkout | The cart (a draft order) and checkout flows |
| Payment gateways | Payment providers | Payment gateways |
| Themes | Themes (in Liquid) | Themes (in Twig) |

A few differences to keep in mind:

- **Products are content.** In Commerce, a product is a Drupal entity, with as many fields as you like, its own display modes, and all of Drupal's tools for content. You don't need a plugin or an app for "custom fields on products": that's how products are built.
- **Product types.** WooCommerce has a few built-in kinds of product (simple, variable, grouped, external) and Shopify has one. In Commerce you make your own product types and variation types, each with its own fields and attributes. The computer department has several.
- **Nothing is hidden.** Every part of Commerce, every contributed module and every line of our own code can be read, changed and fixed. There's no part of the store that only a vendor can touch.
- **No fees to the software.** Neither Drupal nor Commerce takes a cut of your sales. Shopify charges a monthly plan and, if you use a payment provider other than its own, a transaction fee on top of what the provider charges. With Commerce, you pay for your hosting and your payment provider's fees, and that's all.
- **Hosting is yours.** The other side of the same coin: nobody runs the server for you unless you pay someone to. Part 6 covers what running a store means.

## What you need

To follow this book, you need:

- **To know how to build a Drupal site**: content types, fields, views, blocks, menus, users and roles. We explain everything that's new for a store, but we don't explain Drupal itself from the beginning. If that's new to you, *Building Websites with Drupal*, the first book in this series, teaches it.
- **A computer where you can run DDEV**, the local development environment we use for the store's site, with Docker or another container runtime that DDEV supports. DDEV brings PHP, the database and the web server; you don't install them yourself.
- **Composer and Git**, through DDEV or on your computer. We install Drupal, Commerce and every module with Composer.
- **Free test accounts with Stripe and PayPal**, from the payments chapter on. Both have a test mode (PayPal calls it a *sandbox*) where nothing real is charged, and both are free to open.

You don't need to know PHP. A few chapters include a small module of our own, and we explain every line, but most of the store is built in Drupal's admin pages, the way a site builder works. Writing modules is the subject of a book of its own, *Extending Drupal*.

### What you can skip

The book builds one store in order, but you don't have to read every chapter to get something out of it:

- **Parts 1 and 2 are for everyone.** They build the store's foundations, and the later parts depend on them.
- **Part 3's departments stand on their own.** If you only sell clothes, read the clothing department in Part 1 and skip the pantry, the computer department and the rest. Each department chapter says at the start which earlier chapters it builds on.
- **Part 5 is for when you build your own theme.** If your store uses a ready-made theme, or someone else does the theming, skim it for the parts about Commerce's templates.
- **Part 6** is for when the store goes live, whoever builds it.

## Summary

In this chapter, we met Dunmore & Daughters, a ninety-year-old shop that wants a web store, and Drupal Commerce, the open source toolkit we'll build it with. You now know:

- What Commerce is: a set of Drupal modules that make a Drupal site into a store, where products are content like any other.
- Where it came from: from Ubercart, through Commerce 1 on Drupal 7 and Commerce 2 on Drupal 8, to Commerce 3 on Drupal 10 and 11, with Commerce 4 on its way for Drupal 12, all maintained by Centarro.
- What Commerce does out of the box, and what it leaves to contributed modules and to us: shipping, stock, payment providers, and much more.
- Commerce's building blocks: stores, products and variations, attributes, orders and order items, adjustments, payments and gateways, profiles and shipments, and how one order moves through them.
- The store we build, part by part, and why every upcoming date in it is in 2037.

In the next chapter, we install Drupal and Commerce, set up the store, and take a first look around.

## Exercises

1. Think of a shop you know well, a real one or an online one. List five things it sells. For each, write down what the *product* is and what its *variations* are. Does anything have only one variation?
2. Pick one of your five products, and sort everything a customer might want to know about it into two lists: what the customer **chooses** (attributes) and what **describes** it (fields). Is anything hard to place? Keep your answer; we come back to it in the clothing chapter.
3. Follow one order through Figure 1.2 for something from your own list. Which adjustments would it get? Would it need a shipment?
4. Look back at the list of what Commerce core doesn't include. For the shop from Exercise 1, which of those would it need on day one?
5. (challenge) Find Drupal Commerce's project page on drupal.org, and the page with its usage statistics. How many sites use Commerce 3 today, and how many still use Commerce 1? What does the difference tell you about how long stores stay on the same software?

## Want to know more?

- [Drupal Commerce on drupal.org](https://www.drupal.org/project/commerce): the project page, its releases and its issue queue.
- [Drupal Commerce documentation](https://docs.drupalcommerce.org/): the official user and developer guides.
- [Centarro's blog](https://www.centarro.io/blog): news about each Commerce release, from the people who maintain it.
- [Ubercart to Drupal Commerce and the birth of Centarro](https://www.thedroptimes.com/node/33364): an interview with Ryan Szrama in The Drop Times.
- [Commerce Shipping](https://www.drupal.org/project/commerce_shipping) and [Commerce Stock](https://www.drupal.org/project/commerce_stock): the two contributed modules we meet first, in Part 2.
- [WooCommerce's guide to variable products](https://woocommerce.com/document/variable-product/) and [Shopify's page on third-party transaction fees](https://help.shopify.com/en/manual/your-account/manage-billing/billing-charges/types-of-charges/third-party-charges/third-party-transaction-fees), for the comparison above.
