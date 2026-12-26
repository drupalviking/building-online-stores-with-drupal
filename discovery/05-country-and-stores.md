# The country, and a second store

**Decided (the author, 2026-12-22): Ireland, with a second store in the UK.** No multilingual chapter.

The question (the author, 2026-12-22): US or Europe? The store's country should show as many of the problems a real store meets as possible. And should the book show several stores, with their own stock and shipping, or is that too complicated?

## What the country decides

The country sets the currency, the tax model, the address format, the units (metric or imperial) and the payment gateways that make sense. Of these, **tax** decides the most, because Commerce handles the two big models very differently:

- **VAT** (EU, UK, and most of the world): Commerce's tax module has built-in VAT tax types with each country's rates, tax registrations, and prices with tax included. A reduced rate per product needs `commerce_product_tax`. All of it can be shown without paying for anything.
- **US sales tax**: rates change by state, county and city, and whether a store must charge it depends on where it has "nexus". Commerce has no built-in US sales tax; real stores use Avalara or TaxJar, both paid services. A US store would turn the tax chapter into "sign up for a paid service".

So: **Europe**, with US sales tax in a box.

## Recommendation: Ireland, then a second store in the UK

**An Irish store.** Ireland uses English and the euro, and its VAT has a rate for nearly every department. That makes the tax chapter a real lesson rather than one rate on everything ([Sage](https://www.sage.com/en-ie/blog/vat-rates-in-ireland/), [Ibec](https://www.ibec.ie/sfa/news-insights-and-events/insights/2026/07/14/vat-rates-in-ireland-2026---what-changed-from-1-july), [PwC](https://taxsummaries.pwc.com/Ireland/Corporate/Other-taxes)):

| Rate | What it covers in our store |
|---|---|
| 23% (standard) | Adult clothing, computer parts, records (vinyl, CDs, downloads), software, confectionery and soft drinks in the pantry |
| 13.5% | (Few retail goods; a box at most) |
| 9% | Hot food and drinks from 1 July 2026: hot takeaway in the pantry, if the author wants that case |
| 0% | Most basic food, **children's clothing and footwear** (under 11), printed books, e-books and audiobooks |

The clothing department alone has two rates (adult 23%, children's 0%), and so has the pantry (bread 0%, chocolate 23%). A store that sells e-books to other EU countries also meets the EU's One-Stop Shop rules: VAT at the customer's country's rate. Commerce's EU VAT tax type is built for exactly that.

The rates above must be checked against Revenue (Ireland's tax authority) and against the rates Commerce 3.4 ships (3.3.0 updated the EU rates) before the tax chapter is written.

Ireland has a second language, Irish. The book has no multilingual chapter (the author, 2026-12-22); "Where next" mentions an English–Irish store as an option.

**A second store in the UK.** After Brexit, many Irish shops opened a separate UK shop with its own stock in Britain, because shipping from Ireland to Britain now means customs. That is a real reason, not an invented one, to show Commerce's several stores:

- a second store with its own currency (GBP), its own VAT registration and rates, its own address formats;
- products available in one store or both;
- its own warehouse: stock locations with `commerce_stock_local`, which supports several locations;
- its own shipping methods (couriers in Britain, not An Post);
- which store a customer lands in, and carts per store.

**Too complicated?** Not if it comes once, late: the whole book builds the Irish store, and one chapter in Part 6 ("A Second Store: the UK Shop", about 8,000 words) adds the second store on top. Readers who only need one store skip it. Weaving several stores through every chapter would be too complicated.

**Leave Northern Ireland out.** It follows EU rules for goods and UK rules for services, so a store shipping there meets both. A footnote says so, and the UK store's warehouse is in Britain.

## Alternatives considered

- **US store**: the biggest audience, but sales tax means a paid service, imperial units and a weak story for "VAT on books". A box shows what changes for a US store.
- **Germany or the Netherlands**: rich VAT and payment culture (iDEAL, invoices), but the store would be in a language the book isn't written in, or an English store pretending to be German.
- **The UK alone** (continuity with Lens & Trail's Edinburgh): zero-rated food, books and children's clothes as in Ireland, but the euro and the EU's One-Stop Shop rules disappear, and so does the post-Brexit reason for a second store.

## A name

**Decided (the author, 2026-12-22): Dunmore & Daughters.** Neither our web search nor the author's own search found a shop of that name (2026-12-22). The back story is in `03-the-store.md`.
