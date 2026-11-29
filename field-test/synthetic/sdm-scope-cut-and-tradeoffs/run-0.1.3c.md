# Decision: Sprint 49 scope cut for the Collections 2.0 beta demo

Kit 0.1.3 · Skill sdm/scope-cut-and-tradeoffs · Schema decision-record@0.1.3

> Status: Proposed · Date: [CONFIRM: date] · Owner: Priya [CONFIRM: surname] · Deciders: Priya [CONFIRM: any other deciders]

## Context
- Fixed: the Collections 2.0 beta demo for the design partner on 2026-12-18 (MS-2). The date does not move; scope can. Because the constraint is a date, Defer means past 2026-12-18.
- Gap, from your sprint plan (sprint 2026-12-07 to 2026-12-18): committed 38.5 days (8 + 10 + 6.5 + 5 + 4 + 2.5 + 2.5, the seven sized items) minus team net focus 31.5 days = 7.0 days over. LDG-457 is not sized and is not in the 38.5. I did not recompute capacity.
- Rank order used: milestone / DEP-n impact, then customer value lost, then technical risk, ties broken by days freed. Rank 1 is the first item to leave the sprint; the last ranks are the items most protected. Value order is Grace Tan's, from Slack: LDG-450, LDG-451, LDG-452 and LDG-456 are the demo; the rest are nice to have with no order among them, so they tie on customer value.
- Roadmap rows supplied: MS-2 (needs LDG-450 and LDG-451) and DEP-1 (SMS vendor sandbox, needed 2026-12-11, not delivered; LDG-452 cannot be tested without it). No rows were supplied for LDG-453, LDG-454, LDG-455, LDG-456 or LDG-457, so no MS-n or DEP-n is named for them.
- Technical risk is stated only where your input supplies it. For LDG-454 and LDG-455 none was supplied, so their order comes from days freed.

## Options
| Rank | Move | Item | Days freed | Customer value | Technical risk | Milestone / DEP impact |
|---|---|---|---|---|---|---|
| 1 | Defer | LDG-454 Reporting CSV export | 4.0 | Nice to have per Grace Tan; AC not supplied | Not supplied | [CONFIRM: MS-n from the program roadmap] |
| 2 | Defer | LDG-455 Dark-mode PDFs | 2.5 | Nice to have per Grace Tan; AC not supplied | Not supplied | Same [CONFIRM] as rank 1 |
| 3 | Must-ship (your instruction; departs from the order) | LDG-457 Tooltip copy pass | [CONFIRM: size] | Nice to have per Grace Tan; not in her demo list | Not supplied | Same [CONFIRM] as rank 1 |
| 4 | Defer | LDG-453 Backfill reminders table | 5.0 (pause after batch 1 of 3; no rollback) | Nice to have per Grace Tan; not in her demo list | Half-run migration: batch 1 of 3 ran in prod on 2026-11-30. Effect on already-scheduled reminder emails if it stops there: [CONFIRM: effect on scheduled reminder emails]. Engineering says the old table still serves the live path (reported, not verified by me). | Same [CONFIRM] as rank 1 |
| 5 | Must-ship | LDG-456 Audit trail on reminder edits | 0 | Demo item per Grace Tan | Not supplied | Same [CONFIRM] as rank 1 |
| 6 | Must-ship | LDG-452 SMS channel for reminders | 0 | Demo item per Grace Tan | Cannot be tested without the SMS vendor sandbox | DEP-1 (needed 2026-12-11, not delivered) |
| 7 | Must-ship | LDG-451 Reminder schedule engine | 0 | Demo item per Grace Tan | Not supplied | MS-2 |
| 8 | Must-ship | LDG-450 Template editor core | 0 | Demo item per Grace Tan | Not supplied | MS-2 |

Ties and basis: LDG-454 and LDG-455 tie on milestone impact, value and risk, so the larger freed amount ranks first. LDG-453 ranks after them on technical risk. LDG-457 would sit in the same tier as LDG-454 and LDG-455, but its days freed cannot be compared until it is sized, so its place is provisional. LDG-451 ranks above LDG-450 on days freed (10 vs 8) after a tie on MS-2 and value.

Recommended package (Proposed: it closes the gap, keeps every demo item, and leaves headroom; you may choose otherwise):
- Defer LDG-454, LDG-455 and LDG-453. Frees 4.0 + 2.5 + 5.0 = 11.5 days against a gap of 7.0; surplus 4.5.
- Keep LDG-450, LDG-451, LDG-452, LDG-456 (8 + 10 + 6.5 + 2.5 = 27.0 days) and LDG-457 ([CONFIRM: size]).
- This package departs from the rank order in one place: LDG-457 stays in the sprint at rank 3 because you asked to keep it. Cost of that call, stated once: it is not on Grace Tan's demo list, it has no size, and its days come out of the 4.5 surplus.
- Kept-work check: 27.0 days of sized work against 31.5 net focus days leaves 4.5, before LDG-457. Timing of kept work: [CONFIRM: timing].
- No item is in two moves. No item is in Cut: every moved item is a Defer past 2026-12-18. Whether any should be a Cut instead is your decision.

## Decision
pending: the user decides.

## Consequences
- Easier: all four demo items (LDG-450, LDG-451, LDG-452, LDG-456) are inside net focus capacity, and MS-2 keeps both items it needs. The package does not require touching prod data.
- Harder: LDG-453 stays at batch 1 of 3, so the reminders table is part-backfilled until it is picked up past the demo. Proposed: ask engineering to confirm in writing that the old table keeps serving the live path while it is paused; that is their statement, not something I verified.
- Harder: LDG-452 depends on DEP-1, which is not delivered and is needed 2026-12-11. If it does not arrive, LDG-452 cannot be tested and the 6.5 days sit in the sprint untested. Proposed: agree with Grace Tan now what the demo shows without SMS; that is a value call for her and a roadmap call for TPM, not made here.
- Follow-ups: size LDG-457; confirm the effect on scheduled emails; supply MS-n / DEP-n rows for LDG-453 to LDG-457 so the impact cells can be filled; after your choice, re-run sdm/sprint-planning-and-capacity on the chosen moves.
- Not done: trimming testing on LDG-451 is not in the package (see Alternatives).

## Alternatives considered
| Option | Why not |
|---|---|
| Defer LDG-454 and LDG-455 only (6.5 days), keep LDG-453 running | Frees 6.5, below the 7.0 gap by 0.5, and LDG-457 is unsized, so the shortfall cannot be shown to close. Keeping LDG-453 therefore needs a demo item to move or a testing trim. |
| Trim testing on LDG-451 to get a day back (your chat suggestion) | It is not a scope move, and how much testing exists to trim is not supplied: the day is [CONFIRM: testing days on LDG-451]. One day does not close 7.0 alone. LDG-451 is a demo-critical item for MS-2, so the cost lands on the engine the demo depends on. Left as your call. |
| Roll back LDG-453 batch 1, then defer | Rollback is "a day or two, I think": not a size, so [CONFIRM: rollback days]. It would consume part of the 5.0 days freed and touches prod data while the effect on scheduled emails is unknown. |
| Cut LDG-452 SMS because DEP-1 is not delivered | Frees 6.5, below the 7.0 gap on its own, and it is a demo item per Grace Tan. Worth reopening with her only if DEP-1 misses 2026-12-11. |
| Defer LDG-456 Audit trail | Frees 2.5, but it is a demo item per Grace Tan, and the nice-to-have items already close the gap. |

## Handoff
To: Priya, who decides; then sdm/sprint-planning-and-capacity for the chosen moves (tpm/program-roadmap-and-deps only if you choose to move MS-2 or DEP-1) · Carries: LDG-450, LDG-451, LDG-452, LDG-453, LDG-454, LDG-455, LDG-456, LDG-457, MS-2, DEP-1 · Open: [CONFIRM: effect on scheduled reminder emails]; [CONFIRM: size] (LDG-457); [CONFIRM: MS-n from the program roadmap]; [CONFIRM: testing days on LDG-451]; [CONFIRM: rollback days]; [CONFIRM: timing]; [CONFIRM: date]; [CONFIRM: surname]; [CONFIRM: any other deciders]

## Import target
Confluence — the decision log.
Also: the chosen option's moves update the Jira epic scope, by hand.
