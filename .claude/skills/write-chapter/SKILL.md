---
name: write-chapter
description: Use when drafting, rewriting, or revising a chapter or appendix of the Building Online Stores with Drupal book in this project (manuscript/, code/, book/). Covers grilling the author about scope first, the author's voice, the Dunmore & Daughters store and its test site, Drupal 11 with Commerce 3, contributed modules and companion modules, dates in 2037, code in tested files, and the chapter structure.
---

# Writing a chapter

The book teaches building online stores with Drupal Commerce to people who can build a Drupal site (the site-building book, *Building Websites with Drupal*, is the natural starting point, but this book doesn't depend on it). Read `README.md`, `PROJECT-LOG.md` (decisions, backlog) and `OUTLINE.md` before starting. This skill is adapted from *Theming Drupal*'s `write-chapter` skill (voice, structure, code in files).

## 1. Ask first

Before drafting, grill the author: what to include, what to leave out, which of the store's departments and people the chapter uses, where backlog items fit, and anything you'd otherwise have to guess. The author asked for **a lot of questions where they're vague**. Recommend an answer for each. Don't draft until they've answered; for the questions they skip, use your recommendation and say so in the report.

The author's standing wish for this book (2027-01-01): **cover almost everything, with context**. Don't shrink a topic to a box because it's long or needs a module. The word budgets in `OUTLINE.md` are a rough guide, not a limit: if a chapter needs more words, it gets them. Propose a split only when a chapter holds two subjects, not because of its length.

## 2. Gather the material

- The research behind the book is in `research/` and `discovery/`: the ecosystem (`research/commerce-ecosystem.md`), the modules for time slots and tickets (`research/time-slots-and-tickets.md`), photos (`research/product-photos.md`), the store and its story (`discovery/03-the-store.md`), the country (`discovery/05-country-and-stores.md`).
- `discovery/04-lessons-from-real-stores.md` is background only. The book explains those problems in general terms and **never names the author's real sites or clients**. The exceptions the author allowed: the lesson studio (it will become a module on drupal.org) and the Icelandic gateway `commerce_valitor` (Commerce Rapyd), but never the store that uses it.
- Check facts against the running test site and the code (`web/modules/contrib/commerce/`, the contrib modules), docs.drupalcommerce.org, drupal.org documentation and change records. Prefer what the code and the screen say over memory. Record versions in `data/numbers.yml`, and anything release-dependent in the README's "Check before publication".
- **Check for new releases before taking screenshots** (core, Commerce, the modules involved): new releases change the screens.
- The book may quote and point to the earlier books (*Building Websites with Drupal*, *Theming Drupal*, *Extending Drupal*) for background, but **nothing depends on them**: no site, script or file from another book's repository (the author, 2027-01-01).

### Contributed modules

Every contributed module the chapter uses gets a **contrib-health box** the first time it appears: its version (`{{ number:... }}`), its Drupal 11 and 12 status, how many sites use it, who maintains it, and what to do if it stalls.

Where a module is missing or broken:

1. Check the issue queue first (an existing patch, a Drupal 11 port, a "needs work" merge request), as the global rule on contrib bugs says.
2. **Contribute to the existing module** when that's possible: a patch, a port, co-maintainership. The book uses the fix (through composer-patches, saved under the project's `patches/`) and says where it stands.
3. Only when contributing isn't the better route: a **companion module**, written in its own git repository and published on drupal.org, not in this book's repository. The author welcomes them (2027-01-01). The book uses it like any contrib module and says, in a box, that we found it missing and wrote it.
4. Record it: the module, the patch or merge request, and the issue in the README's "Check before publication" and PROJECT-LOG's "Bugs found in other projects".

The book is on **Drupal 11 with Commerce 3** (the author, 2026-12-22). Most of the contrib it needs has no Drupal 12 release yet. Each chapter notes, where it matters, what changes on Drupal 12 and Commerce 4; the move to Drupal 12 is a later edition.

## 3. Voice

The series' voice:

- Conversational and warm. "We" for the authors and for doing things together, "you" for the reader. Never "I", except in a personal story signed with the author's name.
- Reassure where it's hard ("taxes take a while to settle in everyone's head"). Admit when there's no clean answer. Light humor and the author's emoticons (`;-)`, `:-)`) are welcome.
- Explain *why*, not only how. Every new term is explained the first time it appears, in plain words, before the technical name.
- **Introduce every new tool, module or service properly**: when something new comes in (a contributed module, Stripe, PayPal, an outside service), give it a paragraph or two before using it: what it is, where it lives, what it does for the store.
- Point to other chapters, and to the other books, in full friendly sentences, never a bare "Chapter 7."
- Never talk down. Tone check before finishing:
  `grep -niE "\b(simply|obviously|easy|easily|of course|clearly|trivial|basically|just)\b" manuscript/NN-*.md`
- US spelling. One line per paragraph (Obsidian shows hard line breaks).

### Open source, not hosted services

Never say a hosted, proprietary shop service is the better choice for anyone (the author, 2027-01-01). Owning your own material and not paying service fees to proprietary software is what open source is about. Be honest about what Commerce leaves to you (assembling it, contrib's ups and downs, keeping it updated), and show how the book helps with that; comparisons with WooCommerce or Shopify explain words and differences, they don't recommend.

## 4. The store

- **Dunmore & Daughters**, a general store in Clooraghan, Co. Clare, Ireland, founded in 1937 by Patrick Dunmore and handed to his daughters Mary, Margaret, Bridget and Niamh. Today the cousins Aoife (the shop and the pantry), Orla (clothing), Ciarán (books and records) and Saoirse (computers, downloads, the web store) run it. **Saoirse is the reader's client**: she asks for each chapter's feature. The web store is built for the 90th anniversary (2027). All fictional: `discovery/03-the-store.md`.
- The departments and what each teaches are in `discovery/03-the-store.md` and `OUTLINE.md`. Each feature has one home; don't teach it twice.
- The store is in **Ireland** (the euro, Irish VAT rates); a second store in the **UK** comes late in the book.
- **Drupal core only**, no Drupal CMS, no Canvas (the preface says why).
- Products, books, records and brands are **fictional**; photos are CC0, CC BY or CC BY-SA (Commons, Openverse) or the author's own, credited in `data/products/` (`research/product-photos.md`).
- **Every gateway is in test or sandbox mode.** Nothing real is ever charged, and the book says how to tell.

### Dates in 2037

Every upcoming date in the book (lessons, workshops, the céilí, preorder release dates, registration windows) is in **2037**, so it stays upcoming for years after the book is written (the author, 2027-01-01). Book 2's hikes expired within weeks of their figures being taken; that's why. Not 2038 or later: 32-bit timestamps end on 19 January 2038. The céilí is the store's **centenary céilí** in 2037. Choose each date and check its weekday (a céilí on a Saturday night). Dates relative to today (delivery slots) and dates the reader makes (orders) need no care. A box early in the book explains it all; later chapters point back to it.

### Running threads

- **Fields or attributes?** Every department asks it again: attributes for what the customer chooses, fields for what describes the product.
- **Contrib health** (above).
- **Test mode** (above).
- **The store theme** comes in Part 5; until then, every chapter ends with how its screens look in Default Admin, the only theme Drupal 11.5's Standard turns on (Olivero and Claro are deprecated), so Part 5 has a "before". Standard 11.5 also makes no content types or Tags vocabulary: those are core recipes now.

## 5. The test site and the code

- The test site is a DDEV project **outside** this repository, next to it: `../dunmore-and-daughters`, Drupal 11 with Commerce 3. It's built from scratch, not from another book: `tools/setup.sh` builds it from `code/start/` (installing with `tools/install.php`, since Drush 15 has no `site:install`), and `tools/use-step.sh NN MM` puts a step on it (Composer files and custom code from the newest step that has them, a configuration import, then the step's `content.php` for content such as the store). The author allowed `use-step.sh` to import configuration on this test site only (2027-01-01). Screenshots: `tools/screenshots.py NN`, with single shots and walks (Chapter 2's walk goes through the browser installer).
- **Drush 15 and `dr`** (the author, 2027-01-01: work with things going forward): the book and the tools call `ddev dr`, never `drush`. Drush 15 has no `site:install` or `cex` short form; `user:login` is there, but prints `http://localhost` as the address; `config:set` asks for confirmation (pass `-n`).
- One complete, working step per section, laid out like the project: `code/chapterNN/steps/NN-name/` holding what the section changes, at the path it has in the project (`config/sync/*.yml`, `composer.json` and `composer.lock`, `patches/`, `web/modules/custom/...`, `web/themes/custom/dunmore/...`). A step carries the project's state after that section.
- Old-style code, variants, and broken-on-purpose stages go in `code/chapterNN/snippets/`. Tools that live in the reader's project, next to `web/`, go in `code/chapterNN/scripts/`.
- The example products are data under `data/products/` (with their photo credits), imported by a script, not typed by hand on screen after the chapter that teaches it.
- **Never type code into the manuscript.** Use the directives (see `tools/build.py`): `<!-- include: path [key=x] [function=y] [lines=a-b] [as=label] -->`, `<!-- diff: old new -->`. A changed file: show the diff, then the complete file in `<details><summary>The complete file</summary>`. Short one-liners (a Drush command) may be inline.
- Test every step on the site: the pages (curl or the browser), a test order through checkout where the chapter touches it, `ddev dr watchdog:show`, and `ddev dr config:status` (what the step exports should match).
- No placeholder names (`foo`, `my_module`): name everything after the store's things (pantry, céilí, Saoirse).
- **Site building before code.** Before a custom module, a hook or a template, try configuration, then a contributed module, then a contribution to one; custom code is small and last (*Extending Drupal* is the module book).
- Custom code: `core_version_requirement: ^11` (and `|| ^12` once tested there), PHP attributes for plugins, hook classes, services with autowiring.
- Accessibility is part of every chapter: the storefront and checkout meet WCAG 2.2 AA; check forms, errors and focus with the keyboard.

## 6. Structure of a chapter

1. A short opening: what the chapter covers, why it matters for the store (Saoirse's request), and the state the site starts in.
2. Sections in the order the reader would do things. Steps as numbered lists, labels on screen in **bold**, paths in `code`.
3. `> **Try it:** ...` blocks on the store.
4. `> **Drupalism:** ...` boxes for Drupal and Commerce words that mean something else elsewhere ("store", "product", "variation", "order item", "adjustment").
5. `> **Coming from WooCommerce or Shopify?**` only where that knowledge would mislead or help. A comparison, never a contest. Check claims against their documentation.
6. **Summary**: what the reader can now do.
7. **Exercises**: 3–6, from repeating a step in another department to a small open task. "(challenge)" for harder ones. "(advanced)" for ones that go beyond the chapter, ending with "(The answer is in Appendix B.)", with a tested answer in the answers appendix.
8. **Want to know more?**: docs.drupalcommerce.org, drupal.org documentation, the modules' pages and other free resources. Verify every link.

## 7. Screenshots and files

- More screenshots rather than fewer (the book will most likely be a PDF). Show the page before and after a change, the admin form, and the storefront.
- `manuscript/images/NN-what.png`, placed as `![What it shows](images/NN-what.png)` then `*Figure N.M: Caption*`. No square brackets in alt text, no `![[...]]`.
- Once `tools/screenshots.py` exists, add the chapter's screenshots to it.
- Notes for the author: `%% ... %%`.
- Numbers that go out of date: `data/numbers.yml` with a source and a `fetch:`, written `{{ number:name }}`.
- Never show a real secret: Stripe and PayPal keys in figures and listings are test keys, blurred or replaced by placeholders, and never committed.

## 8. Finish

- `python3 tools/build.py && python3 tools/build.py --check`.
- Update the README status row and "Check before publication", and `PROJECT-LOG.md` (Where we are, history, the store's site, open items, backlog).
- Commit on the current branch (never `main`); ask before creating any branch. No Claude attribution lines in commits.
- Report to the author: what's new, what was tested on the site and what wasn't, every assumption, and the questions for their review.
