# Decision: Sprint 49 scope cut against the 2026-12-18 beta demo

Kit 0.1.3 · Skill sdm/scope-cut-and-tradeoffs · Schema decision-record@0.1.3

> Status: Proposed · Date: [CONFIRM: date] · Owner: Priya [CONFIRM: surname] · Deciders: Priya [CONFIRM: surname]

## Context

**Fixed constraint: the date.** Sprint 49 runs 2026-12-07 to 2026-12-18. The Collections 2.0 beta demo for the design partner on 2026-12-18 (MS-2) does not move. Scope can. Defer therefore means past 2026-12-18.

**Gap in capacity days.** Team net focus is 31.5 days (user's plan, not verified by the kit). Sized commitment is 38.5 days (LDG-450 8.0, LDG-451 10.0, LDG-452 6.5, LDG-453 5.0, LDG-454 4.0, LDG-455 2.5, LDG-456 2.5). Gap = 38.5 - 31.5 = 7.0. LDG-457 is in the commitment but unsized, so the true gap is 7.0 + [CONFIRM: LDG-457 size].

**Rank order used.** Rank 1 is the most protected. Order: milestone / DEP impact first (MS-2, then DEP-1 exposure); then customer value lost (the demo set named by Grace Tan in Slack, before the nice-to-haves; Grace gave no order among the nice-to-haves); then technical risk (lower-risk items protected first); ties broken by days freed, larger freed ranked as moved first.

**Move labels.** Must-ship here means kept in the recommended package. LDG-454 is a nice-to-have kept only because it fits in the surplus.

**Recommended package.** Keep LDG-450, 451, 452, 456 and 454 (31.0 days against 31.5 net focus, surplus 0.5). Defer LDG-453 (5.0), LDG-455 (2.5) and LDG-457 (size [CONFIRM]). Defer of 453 is conditional on the reminder-email question in Open. Deferred days: 7.5 + [CONFIRM: LDG-457 size], which covers the gap of 7.0 + [CONFIRM: LDG-457 size] with surplus 0.5.

## Options

| Rank | Move | Item | Days freed | Customer value | Technical risk | Milestone / DEP impact |
|---|---|---|---|---|---|---|
| 1 | Must-ship | LDG-450 Template editor core | 0.0 (kept, 8.0) | Demo set (Grace Tan, Slack); AC [CONFIRM: AC or north-star] | [CONFIRM: technical risk not supplied] | MS-2 (needs LDG-450) |
| 2 | Must-ship | LDG-451 Reminder schedule engine | 0.0 (kept, 10.0) | Demo set (Grace Tan, Slack); AC [CONFIRM: AC or north-star] | [CONFIRM: technical risk not supplied] | MS-2 (needs LDG-451) |
| 3 | Must-ship | LDG-452 SMS channel for reminders | 0.0 (kept, 6.5) | Demo set (Grace Tan, Slack); AC [CONFIRM: AC or north-star] | Cannot be tested without DEP-1, which is not delivered | DEP-1 (needed 2026-12-11, not delivered) |
| 4 | Must-ship | LDG-456 Audit trail on reminder edits | 0.0 (kept, 2.5) | Demo set (Grace Tan, Slack); AC [CONFIRM: AC or north-star] | [CONFIRM: technical risk not supplied] | [CONFIRM: MS-n from the program roadmap] |
| 5 | Must-ship | LDG-454 Reporting CSV export | 0.0 (kept, 4.0) | Nice-to-have; AC [CONFIRM: AC or north-star] | [CONFIRM: technical risk not supplied] | [CONFIRM: MS-n or DEP-n from the program roadmap] |
| 6 | Defer | LDG-455 Dark-mode PDFs | 2.5 (moves past 2026-12-18) | Nice-to-have; AC [CONFIRM: AC or north-star] | [CONFIRM: technical risk not supplied] | [CONFIRM: MS-n or DEP-n from the program roadmap] |
| 7 | Defer | LDG-457 Tooltip copy pass | [CONFIRM: LDG-457 size] (moves past 2026-12-18) | Nice-to-have per Grace Tan; Priya asks to keep it in chat | [CONFIRM: technical risk not supplied] | [CONFIRM: MS-n or DEP-n from the program roadmap] |
| 8 | Defer | LDG-453 Backfill reminders table, batches 2 and 3 | 5.0 (user's size; [CONFIRM: remaining size after batch 1]); batch 1 stays in prod | Nice-to-have; AC [CONFIRM: AC or north-star] | Half-run: batch 1 of 3 ran in prod on 2026-11-30; effect on already-scheduled reminder emails [CONFIRM] | [CONFIRM: MS-n from the program roadmap] |

Re-added: kept 8.0 + 10.0 + 6.5 + 2.5 + 4.0 = 31.0, within 31.5 net focus, surplus 0.5. Deferred 2.5 + 5.0 + [CONFIRM: LDG-457 size] = 7.5 + [CONFIRM: LDG-457 size], against a gap of 7.0 + [CONFIRM: LDG-457 size].

## Decision

pending: the user decides.

## Consequences

Easier: the demo set (LDG-450, 451, 452, 456) plus LDG-454 fits in 31.0 days against 31.5 net focus, leaving 0.5 day of surplus.

Harder: LDG-453 stays at batch 1 of 3 in prod until batches 2 and 3 run past 2026-12-18. LDG-455 and LDG-457 move past the milestone. LDG-452 still depends on DEP-1, due 2026-12-11 and not delivered; the input gives no fallback for the SMS path in the demo [CONFIRM: fallback]. Timing for kept work: [CONFIRM: timing].

Priya's chat asks: keeping LDG-457 fits only if its size is at most 0.5 day (with LDG-454 kept). If LDG-454 is deferred instead, it fits at most 2.0 days (see Alternatives). Trimming testing on LDG-451 for about one day would raise the surplus to 1.5 days; the tests to drop are not named [CONFIRM: tests removed from LDG-451].

Follow-ups: answer the reminder-email question before choosing Defer for LDG-453 (blocking). Size LDG-457. Confirm DEP-1 status. Have the program roadmap supply the MS-n and DEP-n rows for LDG-453, 454, 455, 456 and 457.

## Alternatives considered

| Option | Why not |
|---|---|
| Defer LDG-454 instead of keeping it; keep LDG-455 and LDG-457 (kept 27.0 + 2.5 + [CONFIRM: LDG-457 size]) | Fits only if LDG-457 is at most 2.0 days [CONFIRM: LDG-457 size]. Drops the reporting CSV (4.0) for the dark-mode PDFs and tooltips; Grace Tan gave no order among these. Viable if the size comes in at or under 2.0 days. |
| Cut LDG-453 (roll back batch 1) instead of Defer | Rollback work is not in the plan. On the user's estimate ("a day or two, I think") net freed is 3.0 to 4.0 days, so LDG-454 would also have to be deferred to meet the gap. Effect of a prod rollback on already-scheduled reminder emails is [CONFIRM]. Not a choice to make on an estimate. |
| Trim testing from LDG-451 for about one day (Priya in chat) | Frees about 1.0 day by the user's estimate, unsized. LDG-451 is an MS-2 dependency, and the tests to drop are not named [CONFIRM: tests removed from LDG-451]. If accepted, surplus rises to 1.5 days. |
| Defer LDG-452 (SMS) | Frees 6.5, but Grace Tan's demo set names it. DEP-1 is not delivered [CONFIRM: DEP-1 delivery status]. Move it if DEP-1 misses 2026-12-11 and there is no fallback [CONFIRM: fallback]. |
| Must-ship only: defer LDG-453, 454, 455 and 457 (kept 27.0) | Frees 11.5 + [CONFIRM: LDG-457 size]. Leaves 4.5 days idle against 31.5 net focus, and drops the reporting CSV that fits. |

## Handoff

To: Priya (decides), with Grace Tan for the value order [CONFIRM: Grace Tan's role]; then sdm/sprint-planning-and-capacity for the chosen moves and tpm/program-roadmap-and-deps for MS-2 and DEP-1 · Carries: MS-2, DEP-1 · Open: [CONFIRM: whether customers' already-scheduled reminder emails are safe if LDG-453 stops after batch 1], [CONFIRM: rollback size for LDG-453 batch 1 (user estimate "a day or two, I think")], [CONFIRM: remaining size of LDG-453 after batch 1], [CONFIRM: LDG-457 size], [CONFIRM: DEP-1 delivery status], [CONFIRM: fallback for the demo SMS path if DEP-1 misses 2026-12-11], [CONFIRM: MS-n from the program roadmap] for LDG-453, 456 and 454, [CONFIRM: MS-n or DEP-n from the program roadmap] for LDG-454, 455 and 457, [CONFIRM: AC or north-star] per item, [CONFIRM: technical risk] per item, [CONFIRM: tests removed from LDG-451], [CONFIRM: timing], [CONFIRM: date], [CONFIRM: surname] for owner and decider, [CONFIRM: Grace Tan's role]

## Import target
Confluence — the decision log.
Also: the chosen option's moves update the Jira epic scope, by hand.
