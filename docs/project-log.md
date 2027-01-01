# Project log

## 2026-12-22 – Discovery started

- The author's brief: Book 4 of the Drupal Open University series ("the fourth book of the trilogy"), *Creating Commerce Sites with Drupal*. Cover the basics of Drupal Commerce, then all the submodules it offers. The store sells everything: clothes (colors, sizes), food (weight, perishables), books, music, computer parts (different kinds of attributes), digital goods; Views, facets and more. A section on theming the store's components, and a basic store theme shipped with the book.
- Discovery documents written: `README.md`, `discovery/01-size-estimate.md`, `discovery/02-draft-outline.md`, `discovery/03-the-store.md`, `discovery/04-lessons-from-real-stores.md`, `research/commerce-ecosystem.md`.
- Sources looked at: Books 1–3 (sizes, structure, working rules), and the author's Commerce sites (car-parts store, board-game association, musician's sites, lesson platform).
- Carried over from Books 1–2 (not yet confirmed for this book): one line per paragraph, US spelling, "we" not "I"; code only from tested files; never mention the author's own projects or clients without their OK; one chapter at a time, grilled first.
- No Drupal site in this folder yet, so no config drift to check.
- Ecosystem research done (`research/commerce-ecosystem.md`): Commerce 3.4.0 (2026-12-03) has no Drupal 12 support (only the unreleased 4.x branch); Kickstart 5 is recipes plus the Belgrade theme; no contrib for perishables, preorders or donations; `commerce_product_bundle` is dead (`commerce_variation_bundle` / `commerce_vado` instead). Outline and size estimate updated to match.

## 2026-12-22 – First decisions

- The author decided: Drupal 11 with Commerce 3.4 (Drupal 12 later, when comfortable); a Drupal core book entirely, no Drupal CMS, and the preface says so; one chapter per department, more added when needed; Belgrade as the starter theme, but the book explains how to theme Commerce's items; modules that don't exist yet are written and published on drupal.org as projects of their own, and the book mentions that we found them missing and wrote them.
- Open: the country. Recommended Ireland (VAT with 23%, 13.5%, 9% and 0% rates that split departments; the euro; English, with Irish for the multilingual chapter), then a second store in the UK with its own stock and shipping, as one chapter late in the book (`discovery/05-country-and-stores.md`).
- Photos: CC0, CC BY and CC BY-SA from Commons/Openverse plus the author's own; Unsplash/Pexels/Pixabay can't go in the readers' repository; books, records and brands fictional (`research/product-photos.md`).
- Outline updated: a preface, Chapter 30 "A Second Store: the UK Shop", companion modules. Estimate now ~220,000 words, ~810 pages.
- Later the same day: the theme is our own from core's Starterkit with a simple design (not generated from Belgrade); the basics (layout, header, footer, text, colors) are supplied from the book's code so Part 5 spends its pages on Commerce's components. Ireland and the UK confirmed. No multilingual chapter, only a mention. Estimate now ~212,000 words, ~790 pages, 31 chapters.
- The store is **Dunmore & Daughters** (the author: it moves away from "& Sons", too common back in the day, and gives a back story). A back story proposed in `discovery/03-the-store.md`.
- The founder is **Patrick Dunmore**, with four daughters: **Mary, Margaret, Bridget and Niamh** (Niamh for its pronunciation). The author searched for "Dunmore & Daughters" and found nothing, nor did our web search.
- Founded in **1937**, so the web store is built for the 90th anniversary (2027). The town: **Clooraghan**, Co. Clare (fictional, after the *clúracán*). Claude picked the rest at the author's request: the daughters' departments, and the fourth generation, the cousins Aoife (pantry), Orla (clothing), Ciarán (books and records) and Saoirse (computers, downloads, the web store: the reader's client).

## Resume here (2027-01-01)

Discovery is done and the grilling questions are answered (see "2027-01-01 – Scope decisions"). The outline and size estimate are revised (34 chapters, ~237,000 words, ~880 pages). Next: the author reads the revised outline and the new departments' stories, check each companion module candidate for an existing module to contribute to, then set the repository up like Book 2's when the author says go.

## 2026-12-26 – Title and repository

- The title is **Building Online Stores with Drupal** (the author), matching Book 1's *Building Websites with Drupal*; "Creating Commerce Sites with Drupal" was the working title. The repository and folder are named after it: `building-online-stores-with-drupal`.
- Git repository initialized; the first commit (the discovery documents) is on `main`, by the author's choice.

## 2027-01-01 – Scope decisions

- The author wants the book to cover almost everything, with context, because that's missing from so many books. All three optional departments go in: tickets, donations ("choose your price") and services (bookings, lessons, gift cards).
- Payments: Stripe and PayPal, both as full sections (not PayPal in a box), plus the manual gateway. If Chapter 9 grows too long, it is split in two.
- Companion modules are no issue for this book. Contributing to an existing module comes first (patch, Drupal 11 port, co-maintainership); a new module only when that's better. Each module gets its own git repository and goes on drupal.org in the end.
- Product photos as proposed: Commons/Openverse plus the author's own; fictional books, records and brands.
- The author's real stores: the problems found on them go into the book in general terms; the car-parts store, the board-game association and the musician's sites are not named. The lesson studio may be named, because it will become a module on drupal.org when done.

## 2027-01-01 – Outline revised

- Three new department chapters in Part 3: 20 Services (lessons and workshops, with the lesson studio module), 21 Tickets (the 90th anniversary céilí), 22 Donations and "Choose Your Price" (the anniversary fund for the town hall's roof). Parts 4–6 renumbered (23–34); the UK store is now Chapter 32.
- Chapter 9 now covers Stripe and PayPal in full (~14,000 words); the split into 9 Payments and 10 Stripe and PayPal is sketched in the outline, to decide when drafted.
- New companion module candidates: time slots (delivery slots and lesson bookings, one module for both), and `commerce_choose_price` to help to a Drupal 11 release before writing a donations module.
- Estimate: ~237,000 words, ~880 pages (range 815–980), 34 chapters.

## 2027-01-01 – Time slots and tickets researched

- `research/time-slots-and-tickets.md`. No new companion module needed for these: `commerce_timeslots` (Drupal 11, 9 installs, open bugs) for the pantry's delivery slots, to contribute fixes to; `commerce_registration` 3.4.0 on Entity Registration for tickets and dated lessons (shared capacity to test); PDF tickets with Entity Print and Barcodes, or `commerce_ticketing` once ported to Drupal 11 (a contribution: #3428512); `commerce_bat` (3.0.0-rc4, 4 installs) in a box for booked time slots.
- Dates: Book 2's upcoming hikes expired within weeks and had to move to 2037. Proposed: every upcoming date in this book in 2037 (clear of the year-2038 timestamp limit, matching Book 2), the céilí as the store's centenary céilí in 2037, and a box explaining it. Awaiting the author.
- The author decided: 2037 and the centenary céilí. `commerce_bat`: they tried it once on a real store and it didn't work there, but it's still worth researching and trying.

## 2027-01-01 – Client names out of the repository

- Before the first push, the author's client sites' names and local paths were removed from the documents and from the whole git history (rewritten; nothing had been pushed). The Icelandic payment gateway, `commerce_valitor` (Commerce Rapyd), may be named (the author), but not the store that uses it.

## 2027-01-01 – Book 3 renamed

- The author renamed Book 3 **Extending Drupal**, to match *Theming Drupal* and the "… with Drupal" titles (was *Drupal Module Development for Drupal 11 and 12*). A web search found no published book with that title; a Packt cookbook has a chapter called "Extending Drupal with Custom Code". The author plans to rewrite it from the ground up in a new GitHub repository, outside this book.
