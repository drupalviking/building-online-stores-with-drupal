# Backlog

## Questions for the author (grilling, before the outline is settled)

- (none open)

## Decided

- [x] The author's real stores: the book explains the problems found on them in general terms and doesn't name the car-parts store, the board-game association or the musician's sites. The lesson studio may be named, because it will become a module on drupal.org. (2027-01-01)
- [x] The story: Dunmore & Daughters, Clooraghan, Co. Clare, 1937; the daughters and the cousins as in `discovery/03-the-store.md`. (2026-12-22)
- [x] All the optional departments go in: tickets, donations ("choose your price") and services (bookings, lessons, gift cards). Cover almost everything, with context. (2027-01-01)
- [x] Payment gateways: the manual gateway, Stripe and PayPal, both in test mode, each with a full section. If Chapter 9 gets too long, split it in two. (2027-01-01)
- [x] Companion modules: no issue to add them. First check whether an existing module can take a contribution (patch, Drupal 11 port, co-maintainership); write a new one only when that's better. Each module gets its own git repository and goes on drupal.org in the end. (2027-01-01)
- [x] Product photos: Commons/Openverse (CC0, CC BY, CC BY-SA) plus the author's own shots; fictional books, records and brands, with covers of our own. (2027-01-01)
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

- [ ] The author reads the revised outline (`discovery/02-draft-outline.md`) and the three new departments' stories (`discovery/03-the-store.md`: Orla's and Aoife's lessons, the anniversary céilí, the town hall fund).
- [ ] Decide whether Chapter 9 (payments, ~14,000 words) is split in two; the author's call: when it's drafted.
- [ ] Research modules for booking time slots (the pantry's delivery slots and the lessons), and `commerce_registration` versus shared stock for ticket capacity.
- [ ] For each companion module candidate, check the issue queues and existing projects for a module to contribute to, before writing a new one.
- [ ] Check every contrib module the outline depends on against Drupal 11/12 on a test site (DDEV), not only on drupal.org.
- [ ] Set the repository up like Book 2's (`manuscript/`, `code/`, `tools/`, `data/numbers.yml`, `PROJECT-LOG.md`, the `write-chapter` skill), when the author says go.
