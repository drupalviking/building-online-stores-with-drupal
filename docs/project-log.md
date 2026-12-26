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

## Resume here (2026-12-26)

Discovery is done up to the outline. Decided: Drupal 11 + Commerce 3.4, Drupal core only, one chapter per department, Starterkit theme of our own with the basics supplied from the book's code, Ireland with a second UK store, no multilingual chapter, companion modules published on drupal.org, the store Dunmore & Daughters (Clooraghan, 1937, the 90th anniversary in 2027). Next: the author reads the back story and the outline (`discovery/02-draft-outline.md`), the open questions in `backlog.md` get answered, then the repository is set up like Book 2's.

## 2026-12-26 – Title and repository

- The title is **Building Online Stores with Drupal** (the author), matching Book 1's *Building Websites with Drupal*; "Creating Commerce Sites with Drupal" was the working title. The repository and folder are named after it: `building-online-stores-with-drupal`.
- Git repository initialized; the first commit (the discovery documents) is on `main`, by the author's choice.
