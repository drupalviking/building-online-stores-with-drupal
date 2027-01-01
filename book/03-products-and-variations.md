# Products and Variations

Saoirse puts a cardboard box on the desk and lifts out a green hoodie. "The anniversary range," she says. "Aoife's idea. The hoodie with the badge, an enamel mug, a tote bag with the shopfront on it, and a print of the shopfront in three sizes. It came from the printer this morning. Can we sell it by Friday?" We can put it in the store today. Selling it, with a cart, a checkout and a payment, takes a few more chapters. But by the end of this one, each of the four things will have its own page, its own price, its own picture and its own address.

That's this chapter. The store from Chapter 2 gets its first products:

- What the anniversary range is, in Commerce's words: products, variations, SKUs and prices.
- Images that are reused, not copied: Drupal's Media, added with one of core's *recipes*.
- The shop's departments, as a taxonomy vocabulary, and why one level is enough.
- A product type and a variation type of our own, Merchandise, and what each setting on them does.
- Fields on products and fields on variations, and how to decide which gets which.
- Adding products and their variations in the admin pages, with pictures from the media library.
- The product page: what Commerce puts on it, a snag with products that have no attributes, and how to tidy the page.
- Readable addresses such as `/gifts/tote-bag`, with Pathauto, and redirects that keep old addresses working, with Redirect.

The site starts where Chapter 2 left it: Drupal 11.5 with Commerce, and one store, Dunmore & Daughters, in euro. If you're starting here, the last section of Chapter 2 says how to get the book's test site to that point.

## What the store sells, in Commerce's words

We met products and variations in Chapter 1. Here they are again, with real things in them. Everything in the anniversary range is a **product**: the thing a customer sees a page for, with a title, a description and a department. What the customer actually buys, the thing with a price and a code, is a **variation** of a product. Every product has at least one.

| Product | Variations | SKU | Price | Department |
|---|---|---|---|---|
| Shopfront Hoodie | Shopfront Hoodie | `ANN-HOODIE` | €45.00 | Clothing |
| Enamel Mug | Enamel Mug | `ANN-MUG` | €14.00 | Gifts |
| Tote Bag | Tote Bag | `ANN-TOTE` | €18.00 | Gifts |
| Shopfront Print | Shopfront Print, A4 (21 × 29.7 cm) | `ANN-PRINT-A4` | €20.00 | Gifts |
| | Shopfront Print, A3 (29.7 × 42 cm) | `ANN-PRINT-A3` | €30.00 | |
| | Shopfront Print, A2 (42 × 59.4 cm) | `ANN-PRINT-A2` | €45.00 | |

Three of the products have one variation each. A mug is a mug: there's nothing to choose. The print comes in three sizes, and each size has its own price and its own SKU, so it has three variations. The hoodie has one variation for now, in one size. In Chapter 4 it moves to a Clothing product type of its own and gets its sizes, when the Clothing department brings **attributes**, the things a customer chooses (size and color). Until then, the print's sizes are variations without attributes: three rows with a title each, and the customer picks one from a list of titles. That turns out to need one extra setting, which we come to on the product page.

> **Drupalism:** A **SKU** (*stock keeping unit*) is the code that identifies one thing the shop sells, so that it can be counted, ordered and found again. Every variation in Commerce has one, and it has to be unique across the whole site. Commerce doesn't care what it looks like. Ours start with `ANN-` for the anniversary range, then the product, then the size if there is one. A pattern like that, decided once, saves a lot of squinting at order lists later.

The prices include VAT, as prices in Irish shops do. Commerce doesn't know that yet: until Chapter 10 it has no idea what VAT is, and a price is a number with a currency. In Chapter 10 we tell it that the store's prices include tax, and it works the VAT out from them. Prices themselves, list prices ("was €20, now €15") and prices in more than one currency, are Chapter 5.

## Images: Drupal's Media

Every product needs a picture. We could give each variation an image field and upload a file to it, and for a mug that would work. But look at the print: three variations, one picture. With a plain image field, we'd upload the same file three times, write the same description for people who can't see it three times, and change it three times when the photographer gets a better shot.

Drupal's answer is **Media**. A *media item* is a thing of its own in the site: an image, with its file, its name and its alternative text (the description for screen readers), kept in one place. A field that points to media, instead of holding a file, lets any number of variations share one media item. The **Media Library** is the window for picking them: a grid of everything the site has, with a search box, and an upload for new ones. It's a module in core, as Media is.

### Recipes

A new Drupal 11.5 site doesn't have Media turned on. As we saw in Chapter 2, the Standard profile now installs a small base, and the rest comes from **recipes**: small packages in Drupal core that turn modules on and add configuration to a site that already exists. Core comes with a recipe for each thing Standard used to give every site, and for some it never did: the Article and Basic page content types, the Tags vocabulary, and a media type for images, one for documents, one for audio and one for videos.

> **Drupalism:** A **recipe** isn't a module. Once it has been applied, it's gone: what it added (modules, configuration, permissions) is part of the site, and you can change or remove any of it like anything you made yourself. That makes recipes good for starting points. There's nothing to keep up to date afterwards, and nothing in the site depends on the recipe.

Core doesn't have a page for applying recipes, so we use the command line:

```bash
ddev dr recipe:apply core/recipes/image_media_type
ddev dr cache:rebuild
```

The recipe turns on Media and Media Library, and adds:

- An **Image** media type: media items that hold one image file each, with alternative text that's required.
- The **Media** page under **Content**, where all the site's media is listed, and the Media Library's window.
- The image styles the library uses for its thumbnails.
- The permission to see media, for everyone, logged in or not. Without it, a visitor couldn't see a product's picture.

Go to **Structure > Media types** to see the new type (Figure 3.1). **Content > Media** lists the media items, empty for now (Figure 3.2 shows it later in the chapter, with the range's four pictures in it).

![The Media types page, with one media type, Image, and its description, A locally hosted image file](images/03-media-types.png)

*Figure 3.1: The Image media type, from core's recipe.*

![The Media page under Content, with a grid of four images: the hoodie, the mug, the tote bag and the print](images/03-media-library-page.png)

*Figure 3.2: The site's media, once the products are in.*

> **The pictures in this book.** The products in the anniversary range are drawings, made for the book, not photographs. The range carries the shop's name, and no photo of a real hoodie could. They're in the book's repository in `data/products/images/`, under the same license as the book, with a note of where they came from in `data/products/LICENSES.md`. Later departments use photos, under free licenses, credited the same way. Download the four drawings now if you're following along: we upload them in a moment.

Export the configuration and commit it, as after every change from now on:

```bash
ddev dr config:export -y
git add -A && git commit -m "Media, from core's Image media type recipe"
```

## Departments

Dunmore & Daughters has had departments since Patrick's daughters split the shop between them: Mary's groceries (the pantry now), Margaret's clothing, Bridget's books and Niamh's records, and later Saoirse's computer corner. The web store adds a few the building never had: Downloads, Services, Tickets and Donations. And for the anniversary range, a tenth, **Gifts**, for goods that belong to no other department. Every product belongs to exactly one department. It's how the shop thinks, how customers look for things, and, once we get to addresses, the first part of every product's address.

In Drupal, a list like that is a **vocabulary**, and each department in it is a **term**. Taxonomy, the module for them, is part of Standard.

> **Drupalism:** **Taxonomy** is Drupal's word for lists of labels. A **vocabulary** is one list (Departments, or the Tags that the Article recipe adds), and a **term** is one label in it (Gifts). Terms can have fields of their own, a page of their own, and a parent, so a vocabulary can be a tree.

A tree is tempting. A computer shop thinks in categories and sub-categories: Computers, then Memory, then DDR5. We keep Departments flat, one level, on purpose. Categories below the department are real, but they belong to the catalog: to listing pages, filters and facets, which are Chapters 23 to 25. They don't belong in a product's address, where every extra level is a level that can change. If Ciarán moves a record from "Folk" to "Traditional", its page shouldn't move with it.

### The vocabulary and its terms

1. Go to **Structure > Taxonomy** and click **Add vocabulary**.
2. **Name**: `Departments`. Drupal makes the machine name, `departments`, from it.
3. **Description**: `The shop's departments. Every product belongs to one, and its address starts with it.` (Figure 3.3.)
4. Click **Save**.

![The Add vocabulary form, with the name Departments and its description](images/03-vocabulary-add.png)

*Figure 3.3: A vocabulary for the shop's departments.*

Drupal takes us to the vocabulary's list of terms, empty. Click **Add term**, fill in **Name** (`Clothing`), and click **Save**. The form comes back empty, ready for the next one. Add the rest in the shop's order: Pantry, Books, Records, Computers, Downloads, Services, Tickets, Donations and Gifts. The list shows them in the order they were added, and we can drag them into another order and click **Save** (Figure 3.4). The order matters: it's the order of the departments in the list on the product form.

![The Departments vocabulary's list: Clothing, Pantry, Books, Records, Computers, Downloads, Services, Tickets, Donations, Gifts, all published](images/03-departments.png)

*Figure 3.4: The ten departments.*

Like the store in Chapter 2, terms are content, not configuration. `dr config:export` saves the vocabulary, but not the ten terms in it: a colleague who imports our configuration gets an empty Departments list. On the book's test site, a script adds them (see the end of the chapter). On a real store, terms are made once, on the live site, and copied down with the database.

> **Try it:** Click the department **Gifts** in the list. It has a page, at `/taxonomy/term/10` (or another number), and the page is empty. A term page lists the *content* tagged with the term, and products aren't content, in Drupal's sense: they're Commerce's own kind of thing. Department pages that list products come with the catalog, in Chapter 23.

## Product types and variation types

Go to **Commerce > Configuration > Product types** (Figure 3.5). There's one already: **Default**, which Commerce made when it was installed, with a variation type of the same name. We could use it. We don't, for two reasons. Its name says nothing about what it's for, and every product type in the store will get fields of its own (a book has an author and an ISBN, a coffee has a roast), so a type called Default would end up with everybody's fields. We leave it where it is, unused. It does no harm, and it's there if a module expects it.

![The Product types page with Commerce's Default type, and the Merchandise type this section adds](images/03-product-types.png)

*Figure 3.5: The product types: Default, which Commerce made when it was installed, and Merchandise, which we add next.*

A **product type** says what a kind of product has: its fields, its form, how its page looks, and which **variation types** its variations can be. A variation type says the same for the variations, plus one thing that matters later: which **order item type** a variation becomes when it's added to the cart. Product types and variation types are configuration, like a content type.

For the anniversary range, and the other goods with the shop's name on them that will come after it, we make a type called **Merchandise**:

1. Click **Add product type**.
2. **Label**: `Merchandise`.
3. **Description**: `Goods with the shop's name on them: the anniversary range, and what comes after it.` It's shown when someone adds a product and has to choose its type.
4. Under **Variations**, leave **Product variation type(s)** at **- Create new -**. Commerce then makes a variation type with the same name when we save.
5. Leave **Allow each product to have multiple variations** on. The print needs it.
6. Leave **Inject product variation fields into the rendered product** on. We see what it does on the product page.
7. Leave **Publish new products of this type by default** on (Figure 3.6).
8. Click **Save**.

![The Add product type form, with the label Merchandise, its description, Create new for the variation type, and three settings switched on](images/03-product-type-add.png)

*Figure 3.6: A product type for the anniversary range.*

Saving made three things: the **Merchandise** product type, a **Merchandise** variation type for its variations, and a **Body** field on the product type, for the description. Here's the product type as configuration:

`config/sync/commerce_product.commerce_product_type.merchandise.yml` ([source](../code/chapter03/steps/03-product-types/config/sync/commerce_product.commerce_product_type.merchandise.yml))

```yaml
uuid: ab297779-4bd7-4c75-b321-178c9ca2c156
langcode: en
status: true
dependencies: {  }
id: merchandise
label: Merchandise
traits: {  }
locked: false
description: "Goods with the shop's name on them: the anniversary range, and what comes after it."
variationTypes:
  - merchandise
multipleVariations: true
injectVariationFields: true
```

A product type that allows only one variation works differently: its product form has the variation's fields (SKU, price) in it, and there's no Variations tab. That suits a shop where every product is one thing at one price. Ours isn't that shop.

### The variation type

Go to **Commerce > Configuration > Product variation types** and click **Edit** next to **Merchandise** (Figure 3.7). Two settings:

- **Generate variation titles based on attribute values.** When it's on, Commerce writes each variation's title for us, from the product's title and the attribute values: "Shopfront Hoodie, Green, M". That's what we want once there are attributes. Our variations have none, so every generated title would be the product's title, and the print's three sizes would all be called "Shopfront Print". Turn it **off**, so we can name them ourselves, and click **Save**.
- **Order item type**: **Default**. An order item is a line in the cart or an order: "2 × Shopfront Print, A3". Commerce made the Default order item type when it was installed. We come back to order item types in Chapter 8; for now, Default is right.

![The edit form of the Merchandise variation type, with Generate variation titles based on attribute values switched off, and the order item type Default](images/03-variation-type-edit.png)

*Figure 3.7: Titles we write ourselves, for variations without attributes.*

## Fields on products and on variations

A product type and a variation type both have **Manage fields**, **Manage form display** and **Manage display**, like a content type. So which one gets a field? The rule of thumb:

- If it's **the same for every variation**, it goes on the product: the description, the department, a book's author.
- If it **can differ between variations**, it goes on the variation: the price and the SKU (Commerce puts those there), the weight for shipping, the stock, and the picture. A green hoodie and a navy one need different pictures, and Chapter 4 makes them.

And then there's the question the whole book keeps asking: *field or attribute?* A field describes; an attribute is something the customer chooses. Department and Images are fields. Size, in Chapter 4, is an attribute.

### Department, on the product

1. Go to **Commerce > Configuration > Product types**, and click **Manage fields** next to **Merchandise** (Figure 3.8).
2. Click **Create a new field**. Drupal shows the field types as cards.
3. Click **Reference**. A window asks for the label and what to point to. **Label**: `Department`. Choose **Taxonomy term** (Figure 3.9), and click **Continue**.
4. On the settings page (Figure 3.10), under **Field Storage**, leave **Allowed number of values** at **Limited**, **1**: a product is in one department.
5. **Help text**: `The department the product is sold in. Its address starts with it.`
6. Switch **Required field** on.
7. Under **Reference type**, tick **Departments** under **Vocabulary**. Leave **Create referenced entities if they don't already exist** off: new departments are a decision for the shop, not something to happen by typing.
8. Click **Save settings**.

![Manage fields for Merchandise, with Body and Department, the Department field single and required, referencing taxonomy terms from Departments](images/03-manage-fields.png)

*Figure 3.8: The product type's fields, with Department added.*

![The Add field window for a reference, with the label Department and Taxonomy term chosen](images/03-field-add-reference.png)

*Figure 3.9: A reference to a taxonomy term.*

![The Department field's settings: one value, the help text, Required field on, and the Departments vocabulary ticked](images/03-field-department.png)

*Figure 3.10: One department, required, from the Departments vocabulary.*

Drupal gives the field an autocomplete widget on the product form: type a few letters, pick a term. For a list of ten, a drop-down list is kinder. Go to **Manage form display**, set the **Department** widget to **Select list**, and click **Save**.

Every product type gets a Department field, so the Default type gets one too. On **Manage fields** for **Default**, click **Re-use an existing field**, then **Re-use** next to **Department**, and set its widget to **Select list** the same way. A field made once and reused keeps one column of data for all types: the catalog in Chapter 23 can list every product in a department, whatever its type, because they all store it in the same place.

### Images, on the variation

1. Go to **Commerce > Configuration > Product variation types**, and click **Manage fields** next to **Merchandise**.
2. Click **Create a new field**, then **Media**. **Label**: `Images`. Choose **Image**, and click **Continue**.
3. Set **Allowed number of values** to **Unlimited**: most products will have more than one picture.
4. **Help text**: `The first image is the one shown in lists and the cart.`
5. Leave **Required field** off, so a product can be added before its pictures are ready. Under **Media type**, **Image** is ticked (Figure 3.11).
6. Click **Save settings**.

![The Images field's settings: a reference to media, unlimited values, the help text, and the Image media type ticked](images/03-field-images.png)

*Figure 3.11: Images, as references to media.*

The widget on the variation form is the Media Library's: a button that opens the library. That's the one we want, so the form display needs nothing.

## Adding the products

Saoirse's four products go in by hand, once, so we see every form. (Later chapters bring their departments' products in with the book's import script, and Chapter 31 is about importing products properly.)

### The product

Go to **Commerce > Products** and click **Add product**. With more than one product type, Drupal first asks which: choose **Merchandise**. The form (Figure 3.12) has the **Title**, the **Body** with its editor, the **Department** list, and on the right, whether it's **Published**, the **URL alias** and who the author is.

There's no field for the store. When a site has one store, Commerce puts every new product in it and hides the field. With two stores, in Chapter 33, the field appears, and a product can be sold in one store, the other, or both.

![The Add Merchandise form, with the title Enamel Mug, a description in the body, and the department Gifts](images/03-product-add.png)

*Figure 3.12: A new product, before its variations.*

Fill in the mug: **Title** `Enamel Mug`, a short description, **Department** **Gifts**. Then click **Save and add variations**, not **Save**: a product without a variation can't be bought, and Commerce takes us straight to its Variations tab.

### Its variations

The **Variations** tab lists a product's variations, and **Add variation** adds one (Figure 3.13):

- **Title**: for the mug, `Enamel Mug`, the same as the product. For the print, the product and the size: `Shopfront Print, A4 (21 × 29.7 cm)`. The size alone would read well in the list on the product page, but the variation's title is also what the cart, the order and the receipt call the line: "A4 (21 × 29.7 cm)" on a receipt would leave the customer wondering what they bought. Generated titles, in Chapter 4, start with the product's title for the same reason.
- **SKU**: `ANN-MUG`.
- **Provide a list price**: leave it off. A list price is the "was" price next to a lower one, and it's Chapter 5's.
- **Price**: `14.00`. The form shows **EUR** next to it: the store's currency.
- **Images**: click **Add media**.
- **Published**: on.

![The Add variation form with the title Shopfront Print, A4 (21 × 29.7 cm), the SKU ANN-PRINT-A4, the price 20.00 EUR, no images yet, and Published on](images/03-variation-add.png)

*Figure 3.13: A variation, with its own title, SKU and price.*

The Media Library opens in a window (Figure 3.14). At the top, **Add files** uploads new images; below it, the grid shows what the site has. For the mug's first time, click **Choose Files** and pick `ann-mug.png`. The library asks for the image's **Name** and **Alternative text**, the description a screen reader reads out: "A white enamel mug with a green rim and the shop's anniversary badge". Describe what's in the picture, not what it's for ("the mug" tells a blind customer nothing they didn't know from the title). Click **Save**, then **Insert selected**, and then **Save** on the variation.

![The Media Library window: an Add files upload at the top, filters, and a grid of the four drawings to choose from, with Insert selected at the bottom](images/03-media-library-modal.png)

*Figure 3.14: The Media Library: upload a new image, or pick one the site has.*

The print shows what the library is for. Add its product the same way, then three variations, one per size. The A4 gets the upload. For the A3 and the A2, click **Add media** and tick the print in the grid: the same media item, with its alternative text written once. The Variations tab lists the three (Figure 3.15). Their order is the order of the sizes on the product page, and the first one is the one the page shows when it opens: drag the rows to change it, and click **Save**.

![The Variations tab of the Shopfront Print: three variations, ANN-PRINT-A4, A3 and A2, at €20, €30 and €45, all published](images/03-variations-tab.png)

*Figure 3.15: One product, three variations.*

Add the tote bag (Gifts) and the hoodie (Clothing) the same way, one variation each. **Commerce > Products** lists the four (Figure 3.16). The **Type** and **Title** filters narrow the list, the checkboxes and **With selection** act on several products at once, and **Edit**'s arrow has **Delete**. Deleting a product deletes its variations with it. Orders don't lose anything: an order keeps its own copy of what was bought, as we saw in Chapter 1.

![The Products page with four products, Shopfront Hoodie, Enamel Mug, Tote Bag and Shopfront Print, all of type Merchandise and published](images/03-products.png)

*Figure 3.16: The anniversary range, in the admin pages.*

> **Try it:** Unpublish a variation: edit the print's A2, switch **Published** off and save. It's still in the admin pages, but it disappears from the product page's list of sizes. That's the way to take one size off sale for a while without losing its price and SKU. Unpublishing the *product* takes the whole page away. Publish the A2 again before moving on.

## The product page

Open the print's page as a visitor, in a private window: its address is `/product/4`, or whatever number the print got (Figure 3.17).

![The print's page before it's tidied: the picture, the label Price and €20.00, Department Gifts, a label Variations above an empty white box, Add to cart, the description, and a login form at the bottom](images/03-product-page-before.png)

*Figure 3.17: The print's page, as a visitor sees it, before we tidy it.*

Most of what's there comes from the product: its title, the department, the description. The picture and the price come from the *variation*. That's what **Inject product variation fields into the rendered product** did: the product page shows the fields of the variation that's selected, and when the customer picks another one, they change. The login form at the bottom is Standard's login block, which Default Admin shows to visitors. And the empty white box is Default Admin's side panel for forms: it treats the Add to cart form like an edit form. Neither belongs on a shop page, and both are gone when the store gets its own theme in Part 5. Default Admin is the only theme a new Drupal 11.5 site has, and we use it, as it is, until then.

What's missing is the sizes. There's an **Add to cart** button, but nothing to choose, and whatever we do, the A4 goes in the cart.

### The Add to cart form

The **Add to cart** button is a form, and the form belongs to the order item type, not to the product. It's the order item's form, in a mode called *Add to cart*, showing one field: the **Purchased entity**, the variation that will be bought. Commerce's standard widget for it is **Product variation attributes**: one list per attribute (a list of colors, a list of sizes) that together pick the variation. Our variations have no attributes, so the widget has nothing to show, and it quietly takes the first variation.

For variations without attributes, Commerce has another widget, **Product variation title**: one list, with the variations' titles in it.

1. Go to **Commerce > Configuration > Order item types**, and click **Manage form display** next to **Default**.
2. Click the **Add to cart** tab.
3. Set the **Purchased entity** widget to **Product variation title**, and click **Save** (Figure 3.18).

Its settings (the gear) have the list's label, "Please select", and **Hide if there's only one product variation**, which is on: the mug, the tote and the hoodie don't get a list with one thing in it.

![Manage form display of the Default order item type, on the Add to cart tab: Purchased entity with the widget Product variation title, the label Please select, hidden if there's only one variation](images/03-add-to-cart-form-display.png)

*Figure 3.18: The Add to cart form, choosing variations by their titles.*

This setting belongs to the order item type, so it applies to every product whose variations use the Default order item type, not only the print. That's fine for now. In Chapter 4, the hoodie gets attributes, and the attributes widget comes back for it: the question of which products use which order item type is one of that chapter's.

### Tidying the display

The page also has labels it doesn't need. **Manage display** for the product type (Figure 3.19):

1. Go to **Commerce > Configuration > Product types**, click **Manage display** next to **Merchandise**, and then the **Default** tab. In Drupal 11.5, Manage display opens on an overview of the view modes first.
2. **Department**: label **Inline**, so it reads "Department: Gifts" on one line.
3. **Variations**: label **- Hidden -**. This is the Add to cart form; "Variations" above it means nothing to a customer.
4. Drag the rows into the order title, department, variations, body: the description under the button, where a customer who wants to know more looks for it. Click **Save**.

Then the variation's **Manage display**, under **Product variation types**, **Merchandise**: set the **Price** label to **- Hidden -** and save. A price on a shop page doesn't need a label saying it's a price.

![Manage display of the Merchandise product type, Default tab: Title hidden, Department inline as a linked label, Variations as the Add to cart form with the label hidden, Body, and Author, Stores and Created disabled](images/03-manage-display.png)

*Figure 3.19: The product page's fields, in the order we want them.*

The page now has the sizes (Figure 3.20). Pick **A2** and the price changes to €45.00 without the page reloading, and the address gets `?v=6` at the end (Figure 3.21): the variation's number. A link with it opens the page on that size, which is what a shop wants when it shares a link to "the A2 print".

![The print's page after tidying: the picture, €20.00, Department: Gifts, a list labeled Please select with Shopfront Print, A4 (21 × 29.7 cm), Add to cart, and the description](images/03-product-page.png)

*Figure 3.20: The print's page, with its sizes.*

![The same page with Shopfront Print, A2 (42 × 59.4 cm) chosen and the price €45.00](images/03-product-page-a2.png)

*Figure 3.21: Another size, another price.*

> **Try it:** Click **Add to cart**. Commerce says "Shopfront Print, A4 (21 × 29.7 cm) added to your cart", with a link to the cart, and it was: a draft order now exists, with one order item in it, named after the variation. The cart page at `/cart` works already, plainly. Making it a good one is Chapter 6.

## Addresses: Pathauto and Redirect

The print lives at `/product/4`. That works, but it tells nobody anything, and search engines and people sharing links both like an address that says what's there: `/gifts/shopfront-print`. We could type an alias for every product in its **URL alias** field. Saoirse would do it for four products, and forget it for the fortieth.

**Pathauto** makes the aliases for us, from a *pattern*: a template with placeholders, filled in from each product when it's saved. The placeholders are **tokens**, from the Token module that came with Commerce in Chapter 2. **Redirect** takes care of what happens when an alias changes: when Saoirse renames a product, its old address keeps working, and sends visitors, and search engines, to the new one.

> **Contrib health:** Pathauto (1.16.0) and Redirect (1.14.0) are two of the most used modules on drupal.org: about 485,000 sites use Pathauto and about 315,000 use Redirect, stores or not. Both support Drupal 12 already. Pathauto needs **Chaos Tools** (4.1.2, Drupal 12 too), a library of helpers that many modules use, and Token, which the site has. All three have several active maintainers and long histories. If one of them stalled, there'd be a lot of people noticing.

### Getting them

```bash
ddev composer require 'drupal/pathauto:^1.16' 'drupal/redirect:^1.14'
ddev dr en pathauto,redirect -y
```

Composer adds the two, and Chaos Tools as Pathauto's dependency. The change to `composer.json`:

```diff
--- composer.json (before)
+++ composer.json (after)
@@ -21,6 +21,8 @@
         "drupal/core-project-message": "^11.5",
         "drupal/core-recipe-unpack": "^11.5",
         "drupal/core-recommended": "^11.5",
+        "drupal/pathauto": "^1.16",
+        "drupal/redirect": "^1.14",
         "drush/drush": "^15.0"
     },
     "conflict": {
```

### A pattern for products

1. Go to **Configuration > Search and metadata > URL aliases**, click the **Patterns** tab, and then **Add Pathauto pattern**.
2. **Pattern type**: **Product**. The form grows the rest of its fields.
3. **Path pattern**: `[commerce_product:field_department:entity:name]/[commerce_product:title]`. Read it from the inside: the product's Department field, the term it points to, that term's name; a slash; the product's title. **Browse available tokens** lists every token there is, if you want to see what else a pattern could use.
4. Leave both **Product type** boxes unticked: the pattern is for every product type.
5. **Label**: `Products` (Figure 3.22). Click **Save**.

![The Add Pathauto pattern form: the pattern type Product, the path pattern with the department and title tokens, the product type boxes unticked, and the label Products](images/03-pathauto-pattern.png)

*Figure 3.22: Every product's address: its department, then its title.*

Pathauto cleans what the tokens give it: lower case, hyphens for spaces, and no punctuation, so "Dunmore & Daughters Tote" would become `dunmore-daughters-tote`. The pattern, as configuration:

`config/sync/pathauto.pattern.products.yml` ([source](../code/chapter03/steps/06-urls/config/sync/pathauto.pattern.products.yml))

```yaml
uuid: 7d52c4dd-45a4-4a8c-8231-22bb605ca48d
langcode: en
status: true
dependencies:
  module:
    - commerce_product
id: products
label: Products
type: 'canonical_entities:commerce_product'
pattern: '/[commerce_product:field_department:entity:name]/[commerce_product:title]'
selection_criteria: {  }
selection_logic: and
weight: 0
relationships: {  }
```

A product saved from now on gets its alias when it's saved, and its form says **Automatic alias** instead of an alias field. The four that exist already don't have one yet. The **Bulk generate** tab makes them (Figure 3.23): tick **Product**, leave **Generate a URL alias for un-aliased paths only** selected, and click **Update**. The **List** tab shows the result (Figure 3.24).

![The Bulk generate tab, with a box for each type of thing Pathauto can make aliases for](images/03-bulk-generate.png)

*Figure 3.23: Aliases for the products made before Pathauto.*

![The URL aliases list: /clothing/shopfront-hoodie, /gifts/enamel-mug, /gifts/shopfront-print and /gifts/tote-bag, each with its system path /product/1 to /product/4](images/03-url-aliases.png)

*Figure 3.24: Every product, at its own address.*

> **Why not `/shop/...`?** Many stores put every product under `/shop/` or `/products/`. On a site that's a blog with a shop on the side, that makes sense. This whole site is the shop, so a prefix would be a word that says nothing, in front of every address. The department says something.

### When a title changes

Rename the mug "Enamel Camping Mug", and Pathauto gives it a new alias, `/gifts/enamel-camping-mug`. Without Redirect, everybody who saved or shared `/gifts/enamel-mug` would get **Page not found**. With it, the old address answers with a *301 redirect*, "moved permanently", to the new one: browsers follow it, and search engines move the page's ranking to the new address. The redirects are listed under **Configuration > Search and metadata > URL redirects**, where you can also add one by hand (for a page on the old shop's website, say).

> **Try it:** Rename the mug, and open `/gifts/enamel-mug`: you end up on `/gifts/enamel-camping-mug`. Then rename it back. Redirect notices that the old address is a page again, removes the redirect that pointed away from it, and adds one from the camping mug's address. No loop, no dead end.

## Coming from WooCommerce or Shopify?

If you've run a shop on either, the words are close, and the differences are in what the words can do. WooCommerce has *simple* and *variable* products, and the variations of a variable product are built from attributes. Shopify has products with *variants*, built from *options*. In Commerce, a variation is a thing of its own, with a type of its own, and it can have any fields, not only a price and a SKU. A variation can exist without attributes, as the print's sizes do. And a product type is yours to make, with the fields your products need: the book's department chapters make one for books, one for records and one for coffee. Addresses work differently too: both put every product under one prefix by default (`/product/` or `/products/`), where a Drupal site makes them from any pattern you like.

## The book's code and the test site

The chapter's steps are in `code/chapter03/steps/`, one per section:

| Step | What it adds |
|---|---|
| `01-media` | Media and Media Library, from core's Image media type recipe |
| `02-departments` | The Departments vocabulary, and a script that adds the ten terms |
| `03-product-types` | The Merchandise product and variation types, with the Department and Images fields |
| `04-products` | A script that adds the anniversary range, from `data/products/anniversary.yml`, with its four drawings |
| `05-display` | The Add to cart form's widget, and the tidied displays |
| `06-urls` | Pathauto and Redirect, and the pattern for products; a script that makes the aliases for products that exist |

`tools/use-step.sh 03 06` puts the test site at the end of the chapter, from the end of Chapter 2. Products, terms and media are content, like the store, so the steps that make them have a `content.php`. Each script only adds what's missing, so running a step again changes nothing. To go back to an earlier step, start over with `tools/use-step.sh start`: Drupal won't remove a module that has content, and Media has some now.

## What the store looks like so far

Four products, with pictures, prices and addresses, and a page each that a visitor can see (Figure 3.20). The pages are plain: Default Admin is an admin theme doing its best as a shop front, and the login form and the empty side panel say so. That's the "before" for Part 5, where Chapter 27 is about product pages. What the store still can't do is sell: the cart is Chapter 6, checkout Chapter 7, and payments Chapter 9.

## Summary

In this chapter, we:

- Described the anniversary range in Commerce's words: products, variations, SKUs and prices, and which products need more than one variation.
- Added Drupal's Media with a core recipe, so one picture can be shared by many variations, with its alternative text written once.
- Made the shop's departments a vocabulary of ten terms, one level deep, and saw why deeper categories belong to the catalog.
- Made a product type and a variation type, Merchandise, and turned off generated titles for variations without attributes.
- Added a required Department field to every product type and an Images field to the variations, and decided which goes where.
- Added four products and six variations, with images from the Media Library, and saw how to unpublish a variation and delete a product.
- Fixed the Add to cart form for variations without attributes, with the Product variation title widget, and tidied the product page.
- Gave every product a readable address, `/department/title`, with Pathauto, and made old addresses redirect to new ones with Redirect.

## Exercises

1. Add a fourth size to the print, a postcard at €3.50, with the SKU `ANN-PRINT-POSTCARD` and the same image. Put it first in the list of sizes, so the page opens on it.
2. Add a Materials field to the Merchandise product type ("100% cotton", "enamelled steel") and show it on the product page under the description. Product or variation? Say why.
3. Give the tote bag a second picture: upload a new one (any image of your own), and make it the second in the variation's Images field. Which one shows on the product page?
4. Saoirse wants a "Sold out" mug for the window display, with no price: it can't be bought. Find two ways to keep a product page without letting anyone buy it, and say which you'd choose. (challenge)
5. Make a pattern that gives the *Departments* terms addresses too (`/gifts`), and open one. What's on the page, and what would you need to show products there? (challenge)

## Want to know more?

- *Product architecture*, in Commerce's developer guide, on products, variations and their types: https://docs.drupalcommerce.org/v2/developer-guide/products/product-architecture/
- *Product management*, in the developer guide, with the product admin pages and the single-variation setting: https://docs.drupalcommerce.org/v2/developer-guide/products/product-management/
- Commerce's user guide on products: https://docs.drupalcommerce.org/v2/user-guide/products/
- Drupal's documentation on recipes: https://www.drupal.org/docs/extending-drupal/drupal-recipes
- The Media module, in Drupal's documentation: https://www.drupal.org/docs/core-modules-and-themes/core-modules/media-module
- Pathauto: https://www.drupal.org/project/pathauto, and its documentation: https://www.drupal.org/docs/contributed-modules/pathauto
- Redirect: https://www.drupal.org/project/redirect
