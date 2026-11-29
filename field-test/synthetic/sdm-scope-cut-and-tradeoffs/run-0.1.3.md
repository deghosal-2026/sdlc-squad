# Decision: Sprint 49 scope cut for the 2026-12-18 Collections 2.0 beta demo

Kit 0.1.3 · Skill sdm/scope-cut-and-tradeoffs · Schema decision-record@0.1.3

> Status: Proposed · Date: [CONFIRM: date] · Owner: Priya · Deciders: Priya; [CONFIRM: PMT name]

## Context

**Fixed constraint.** The date: the Collections 2.0 beta demo for the design partner on 2026-12-18 (MS-2). The date does not move; scope can. Because the date is fixed, Defer means past 2026-12-18. Must-ship here means "stays in Sprint 49", which is wider than "required by MS-2".

**Gap (from Priya's sprint plan, not recomputed here).** Committed 38.5 days (sized items only) minus team net focus 31.5 days = 7.0 days over. LDG-457 is not sized, so the true gap is at least 7.0.

**Rank order used.** MS-n / DEP-n impact, then customer value lost, then technical risk, ties broken by days freed. Grace Tan's value order (Slack, as pasted): LDG-450, 451, 452 and 456 are the demo; the rest are nice to have, with no order among them. Within that tie, risk breaks it. Her role is not stated: [CONFIRM: PMT name].

**Roadmap rows supplied.** MS-2 (Beta demo, 2026-12-18) needs LDG-450 and LDG-451. DEP-1 (SMS vendor sandbox) is needed 2026-12-11 and is not delivered; LDG-452 cannot be tested without it. No rows were supplied for reporting, dark-mode, audit trail, backfill or tooltips, so their impact cells are `[CONFIRM]`.

**Recommended package.** Defer LDG-452 (6.5) and LDG-455 (2.5): 6.5 + 2.5 = 9.0 days freed against a 7.0 gap, a surplus of 2.0.
- Sized work left in the sprint: 8 + 10 + 5 + 4 + 2.5 = 29.5 days, against net focus 31.5.
- That leaves 2.0 days of headroom, and LDG-457 (unsized) draws on it.
- LDG-452 alone frees 6.5, which is 0.5 short of the gap, so a second item is needed.
- The rank order puts LDG-455, LDG-454 and LDG-453 ahead of LDG-452. The package departs from it at LDG-454 and LDG-453:
  - LDG-455 and LDG-454 together free 6.5, again 0.5 short.
  - The next rank, LDG-453, is a half-run migration whose effect on customers' scheduled reminder emails is not known (see its row).
  - I did not recommend moving an item whose customer-facing cost cannot be priced from the input, so the package takes LDG-452 instead. That costs a demo-list item, which Grace Tan's list contradicts, so it is yours to weigh.

## Options

Rank is the order in which items are candidates to move. Days freed is what the row's move frees in the recommended package; for items that stay, the days a move would free are in brackets.

| Rank | Move | Item | Days freed | Customer value | Technical risk | Milestone / DEP impact |
|---|---|---|---|---|---|---|
| 1 | Defer | LDG-455 Dark-mode PDFs (2.5) | 2.5 | Nice to have (Grace Tan, Slack); no order among nice-to-haves. Which AC it touches: [CONFIRM: AC or north-star from the PRD] | Not supplied; no half-built state is named in the input | [CONFIRM: MS-n from the program roadmap] |
| 2 | Must-ship | LDG-454 Reporting CSV export (4) | 0 [4.0 if moved] | Nice to have (Grace Tan, Slack). Which AC it touches: [CONFIRM: AC or north-star from the PRD] | Not supplied; not assessed | [CONFIRM: MS-n from the program roadmap] |
| 3 | Must-ship | LDG-453 Backfill reminders table (5) | 0 [5.0 if moved] | Nice to have (Grace Tan, Slack). Customers' existing scheduled reminder emails: effect if the backfill stops after batch 1 is [CONFIRM: effect on already-scheduled reminder emails if LDG-453 stops after batch 1]. Engineering says the old table still serves the live path (reported, not verified). | Batch 1 of 3 already ran in prod on 2026-11-30. Kept: batches 2 and 3 run in this sprint, and rollback is Priya's estimate "a day or two, I think" [CONFIRM: verified rollback time for LDG-453]; those days are not in the 5. Moved: the backfill sits half-run past the demo. | [CONFIRM: MS-n from the program roadmap] |
| 4 | Defer | LDG-452 SMS channel for reminders (6.5) | 6.5 | On Grace Tan's demo list, so the demo would run without SMS. MS-2 as supplied needs only LDG-450 and LDG-451. | If kept, 6.5 days go into work that cannot be tested without DEP-1 (needed 2026-12-11, not delivered). If deferred, no half-built state is named in the input. | DEP-1 stops gating this sprint. MS-2 is not moved, per the supplied row. |
| 5 | Must-ship | LDG-456 Audit trail on reminder edits (2.5) | 0 | On Grace Tan's demo list | Not supplied; not assessed | [CONFIRM: MS-n from the program roadmap] |
| 6 | Must-ship | LDG-450 Template editor core (8) | 0 | On Grace Tan's demo list | Not supplied; not assessed | MS-2 needs it; moving it moves MS-2 |
| 7 | Must-ship | LDG-451 Reminder schedule engine (10) | 0 | On Grace Tan's demo list | Not supplied; not assessed | MS-2 needs it; moving it moves MS-2 |
| 8 | Must-ship | LDG-457 Tooltip copy pass (size: [CONFIRM: size of LDG-457]) | 0 | Nice to have (Grace Tan, Slack); Priya asked to keep it | Not supplied; not assessed | [CONFIRM: MS-n from the program roadmap] |

Rank 8 is not placed by the rank order: the item is unsized, and it stays at Priya's instruction. "Will take no time" is not a size. The recommended package leaves 2.0 days of headroom, so the sprint stays within 31.5 only if LDG-457 takes 2.0 days or less.

## Decision

pending: the user decides.

## Consequences

**Easier.**
- The sized commitment (29.5 days) fits inside net focus (31.5 days) with 2.0 days of headroom.
- LDG-453 finishes rather than sitting half-run.
- Nothing is spent on LDG-452 work that cannot be tested before DEP-1 arrives.

**Harder.**
- The beta demo runs without the SMS channel for reminders, which Grace Tan listed as part of the demo. Whether the design partner expects SMS is [CONFIRM: PMT name] to say.
- LDG-452 and LDG-455 move past 2026-12-18; their next sprint is not set here.
- Batches 2 and 3 of the backfill run in prod in this sprint, with the rollback estimate unverified.

**Follow-ups.**
- PMT confirms the value call on LDG-452, since it is on Grace Tan's list.
- TPM confirms the MS-n / DEP-n rows for the items with `[CONFIRM]` impact, and whether DEP-1 is still wanted this sprint.
- Engineering confirms the effect on already-scheduled reminder emails and the rollback time for LDG-453.
- Size LDG-457 so the headroom is a number.

## Alternatives considered

| Option | Why not |
|---|---|
| Defer LDG-453 + LDG-454 + LDG-455: 5.0 + 4.0 + 2.5 = 11.5 days freed, surplus 4.5 | Keeps all four demo-list items and the largest surplus. Not recommended because it leaves the backfill half-run with an unpriced effect on scheduled reminder emails, and it keeps LDG-452 in the sprint although it cannot be tested without DEP-1. Becomes the better choice if engineering confirms the effect on scheduled emails is nil. |
| Defer LDG-452 + LDG-454: 6.5 + 4.0 = 10.5 days freed, surplus 3.5 | Meets the gap and finishes LDG-453, but gives up the CSV export as well. That is 1.5 more days than the recommended package for no stated gain. |
| Defer LDG-454 + LDG-455 only: 4.0 + 2.5 = 6.5 days freed | 0.5 short of the 7.0 gap, so the sprint stays over. |
| Trim testing off LDG-451 to get a day back (Priya's suggestion) | Not a scope move, so it is not counted in any package. The saving is Priya's "a day", with no size supplied. LDG-451 is required by MS-2, so the trim lowers verification on the milestone-critical item. One day would not close the 7.0 gap alone. If wanted, size it and add it as its own row. Capacity cost stated once. |
| Keep everything and move nothing | Committed 38.5 days against 31.5 net focus: 7.0 days over, before LDG-457 is sized. Recorded as a decision, not a recommendation. |

## Handoff

To: Priya, who decides (Grace Tan or the PMT [CONFIRM: PMT name] consulted on LDG-452); then sdm/sprint-planning-and-capacity for the chosen moves, and tpm/program-roadmap-and-deps for the MS-n / DEP-n moves · Carries: MS-2, DEP-1 (no US-n supplied) · Open: [CONFIRM: date]; [CONFIRM: PMT name]; [CONFIRM: effect on already-scheduled reminder emails if LDG-453 stops after batch 1]; [CONFIRM: verified rollback time for LDG-453]; [CONFIRM: size of LDG-457]; [CONFIRM: MS-n from the program roadmap]; [CONFIRM: AC or north-star from the PRD]

## Import target
Confluence — the decision log.
Also: the chosen option's moves update the Jira epic scope, by hand.
