# Backlog

## Questions for the author (grilling, before the outline is settled)

- [ ] **The story**: the back story proposed in `discovery/03-the-store.md` (still open: the cousins' names, the town's name, the founding year, and which daughter started which department).
- [ ] **Departments**: the six in `discovery/03-the-store.md` to start; any of the optional ones (tickets, donations, services)?
- [ ] **Payment gateways**: Stripe, PayPal, or both, in test mode? A box on local gateways?
- [ ] **Companion modules**: which of the candidates (`discovery/02-draft-outline.md`) do we write and maintain on drupal.org? Do they go in their own repositories?
- [ ] **Product photos**: Commons/Openverse (CC0, CC BY, CC BY-SA) plus the author's own shots (`research/product-photos.md`). Fictional books, records and brands, with our own covers?
- [ ] **The author's real stores**: may any of them be mentioned in the book (by default, no)?

## Decided

- [x] Drupal 11 with Commerce 3.4; update to Drupal 12 later. (2026-12-22)
- [x] Drupal core only, no Drupal CMS; the preface says so. (2026-12-22)
- [x] One chapter per department; departments added when needed. (2026-12-22)
- [x] Missing modules are written and published on drupal.org, outside the book; the book mentions them. (2026-12-22)
- [x] Ireland, with a second store in the UK (one chapter, late in the book). (2026-12-22)
- [x] The store is Dunmore & Daughters. (2026-12-22)
- [x] No multilingual chapter; mentioned as an option. (2026-12-22)
- [x] The theme: our own from Starterkit with a simple design; the basics (layout, header, footer, text, colors) supplied from the book's code; Commerce's components explained in full; Belgrade only as a reference. (Replaces "Belgrade as the starter theme", 2026-12-22.)

## Next steps

- [ ] Check the Irish and UK VAT rates against Revenue and HMRC, and against the rates Commerce 3.4 ships.

- [ ] Grill the author on the questions above, then revise the outline and the size estimate.
- [ ] Check every contrib module the outline depends on against Drupal 11/12 on a test site (DDEV), not only on drupal.org.
- [ ] Set the repository up like Book 2's (`manuscript/`, `code/`, `tools/`, `data/numbers.yml`, `PROJECT-LOG.md`, the `write-chapter` skill), when the author says go.
