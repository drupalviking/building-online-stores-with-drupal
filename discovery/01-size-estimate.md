# How big will the book be?

Estimated 2026-12-22, from the draft outline (`02-draft-outline.md`) and the measured size of the series' other books. Refine after the author's grilling and after `research/commerce-ecosystem.md` settles which modules can be taught on Drupal 11/12.

## The yardsticks

Measured on 2026-12-22 (`wc -w` over each manuscript's Markdown, and the built PDF):

| Book | Chapter files | Words | Images | Pages | Words per chapter |
|---|---|---|---|---|---|
| 1. *Building Websites with Drupal* | 29 | ~154,000 | ~450 | 570 (PDF) | ~5,300 |
| 2. *Theming Drupal* (drafted so far, Chapters 3–21 + 2 appendices) | 21 | ~112,000 | ~245 | not built yet | ~5,300 |
| 3. *Drupal Module Development* | 32 | ~205,000 | n/a | n/a | ~6,400 |

Book 1's PDF gives the density: about **270 words a page**, figures included (roughly 0.8 figures a page). Book 1 already covers two sites (core and Drupal CMS); its level of detail (every step shown, many screenshots) is the target here too.

## The estimate

The draft outline has **a preface, 34 chapters and 2 appendices** (updated 2026-12-22: a preface and a chapter on a second store added, the multilingual chapter dropped; updated 2027-01-01: services, tickets and donations added as departments, Stripe and PayPal both in full):

| Part | Chapters | Words |
|---|---|---|
| Preface | 0 | 2,000 |
| 1. Foundations | 1–5 | 31,000 |
| 2. Selling (cart, checkout, orders, payments with Stripe and PayPal, taxes, promotions, shipping, stock) | 6–13 | 63,000 |
| 3. The departments (pantry, books, records, computers, downloads, subscriptions and gift cards, services, tickets, donations) | 14–22 | 62,000 |
| 4. Finding products (Views, Search API, facets) | 23–25 | 19,000 |
| 5. The store theme (the basics supplied from the book's code) | 26–29 | 26,000 |
| 6. Running the store (incl. a second store) | 30–34 | 28,000 |
| Appendices | A–B | 6,000 |
| **Total** | **34 + preface + 2** | **~237,000** |

At Book 1's density that is **about 880 pages and 700–750 figures**: half as big again as Book 1, and bigger than Book 3. A realistic range is **220,000–265,000 words (815–980 pages)**: the departments are where it grows, because each new kind of store finds something the plan didn't foresee.

Besides the text, the book carries:

- **The store theme** (Starterkit, plain CSS, components), tested and shipped in the readers' repository, like Book 2's themes.
- **Example product data** for six departments (~60–100 products with variations and photos), openly licensed, plus setup and reset scripts like Book 1's.
- **Small custom modules** where contrib falls short (see the end of the outline), tested and under `code/`.
- A **test site per chapter step** (Book 2's `use-step.sh` pattern) so screenshots can be retaken when Commerce releases.

## What makes it bigger or smaller

| Choice | Effect |
|---|---|
| A multilingual store | Dropped (the author, 2026-12-22): mentioned as an option in "Where next". |
| Each department as its own chapter | Decided (the author, 2026-12-22). Each new department adds 6,000–8,000 words. |
| Services, tickets and donations | Decided (the author, 2027-01-01): all three in, +20,000 words. |
| Stripe and PayPal in full | Decided (the author, 2027-01-01): +5,000 words in Chapter 9, which may be split in two. |
| Headless / Commerce API in depth | +8,000 words. Recommended: a section in "Where next". |
| Drupal 11, not 12 | Decided (the author, 2026-12-22). Commerce 3.4.0 (2026-12-03) supports Drupal 10.3 and 11 only; Drupal 12 support is in the unreleased 4.x branch. Most of the contrib the outline needs (stock, license, file, Stripe, wishlist, gift cards, variation bundles, Facets) has no Drupal 12 release either. Targeting Drupal 12 now would stall the book; targeting Drupal 11.x with Commerce 3.4 doesn't. |
| Companion modules | Decided: written and published on drupal.org, not in the book. Their text in the book is small, but each is a module to build, release and maintain before its chapter. No contrib module exists for perishables/best-before dates, preorders or donations, and the weight-tariff shipping module has no Drupal 11 release. Each needs a small tested custom module, or the topic shrinks to a box. |

## Options

The author chose (2026-12-22) Drupal core only, Drupal 11, and one chapter per department: option 1, the one big book.


1. **One big book (recommended if the author wants the "everything store")**: the outline as it is, ~237,000 words, ~880 pages (the chosen option, grown 2027-01-01). Same scale as Book 3. Long, but each Part stands alone, and the PDF can have a good table of contents.
2. **A slimmer book**: departments woven into the feature chapters (clothing into attributes, pantry into shipping and stock, downloads into a single "digital goods" chapter), no second-store chapter (32), a shorter Part 6. ~160,000–170,000 words, ~600 pages, the size of Book 1.
3. **Two volumes**: *Building Online Stores with Drupal* (Parts 1, 2, 4 and 5: a complete store with a theme, ~140,000 words, ~520 pages) and a second volume on kinds of stores (Part 3 and Part 6, ~70,000 words, ~260 pages). Matches the joke: the trilogy's fourth and fifth books.
