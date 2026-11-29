# Decision: Sprint 49 scope cut for the 2026-12-18 Collections 2.0 beta demo

Kit 0.1.3 · Skill sdm/scope-cut-and-tradeoffs · Schema decision-record@0.1.3

> Status: Proposed · Date: [CONFIRM: date] · Owner: Priya · Deciders: Priya; [CONFIRM: other deciders]

## Context

Fixed: the Collections 2.0 beta demo for the design partner on 2026-12-18 (MS-2). The date does not move; scope can. Sprint 49 runs 2026-12-07 to 2026-12-18, so the sprint end and the demo fall on the same day.

Gap, from your plan (not recomputed here): net focus 31.5 days − committed 38.5 days = −7.0, so 7.0 days must come out. Check on the sized items: 8 + 10 + 6.5 + 5 + 4 + 2.5 + 2.5 = 38.5. LDG-457 is not sized and is not in the 38.5, so the true gap is at least 7.0.

Move definitions. Because the fixed constraint is a date, **Defer** means past 2026-12-18, not into the next sprint. **Cut** means de-scope. **Must-ship** means it stays in Sprint 49.

Value source: Grace Tan, in Slack: "450, 451, 452, 456 are the demo. The rest are nice to have, I don't care about order among them." Roadmap rows supplied: MS-2 (needs LDG-450 and LDG-451) and DEP-1 (SMS vendor sandbox, needed 2026-12-11, not delivered; LDG-452 cannot be tested without it). No rows were supplied for LDG-453, 454, 455, 456 or 457, so no MS-n or DEP-n is named for them.

Rank order used (rank 1 is given up first): milestone / DEP impact, then customer value lost, then technical risk, ties broken by days freed. Applied here: 454, 455, 453 and 457 have no roadmap row and equal value (Grace has no order among them), so technical risk separates them. LDG-453 carries the highest risk because batch 1 of 3 already ran in prod. 454 comes before 455 on days freed. 457 follows 453 because its days are unknown. 456 has no roadmap row, so it comes before 452, which touches DEP-1, and 451 and 450 carry MS-2.

Recommended package, "Package A": Defer LDG-454, LDG-455 and LDG-453. It frees 4.0 + 2.5 + 5.0 = 11.5 days against the 7.0 gap, a surplus of 4.5. Committed falls from 38.5 to 27.0 (8 + 10 + 6.5 + 2.5), against 31.5 net focus. Ranks 1 and 2 alone free 6.5, which is 0.5 short, so a third move is needed. The surplus is intentional: it covers the unsized LDG-457, the DEP-1 risk on LDG-452 and the unsized wind-down of LDG-453.

Two of your points, each costed once:

- **Trimming testing off LDG-451 for a day back.** LDG-451 is on the MS-2 critical path, so this takes the day from the item the demo depends on. The 1.0 day is your estimate: [CONFIRM: days actually freed by trimming LDG-451 testing]. It is not one of the three moves, so it appears only as Package B below. Package A does not need it.
- **Keeping LDG-457 because the tooltips "will take no time".** The input gives no size, so I record the item as Must-ship at your request. It sits outside the 38.5 and the arithmetic. Grace's list does not name it as demo. Its days come out of the 4.5 surplus: [CONFIRM: size of LDG-457].

Not verified: the rollback cost of LDG-453 ("a day or two, I think" is your estimate, [CONFIRM: rollback cost of LDG-453]) and what stopping after batch 1 does to customers' already-scheduled reminder emails. Engineering says the old table still serves the live path; I have not seen that confirmed in writing.

## Options

| Rank | Move | Item | Days freed | Customer value | Technical risk | Milestone / DEP impact |
|---|---|---|---|---|---|---|
| 1 | Defer | LDG-454 Reporting CSV export | 4.0 | Nice to have per Grace Tan; no order among the nice-to-haves. Moves past the demo. | Not supplied. Proposed: confirm no half-built export code is merged before deferring. | No roadmap row supplied. [CONFIRM: MS-n from the program roadmap] |
| 2 | Defer | LDG-455 Dark-mode PDFs | 2.5 | Nice to have per Grace Tan; same tier as 454. | Not supplied; same check as the 454 row. | No roadmap row supplied; see the 454 row. |
| 3 | Defer | LDG-453 Backfill reminders table (paused after batch 1 of 3) | 5.0, if the 5 is the work remaining after batch 1: [CONFIRM: remaining size of LDG-453 after batch 1] | Nice to have per Grace Tan. Customer effect on already-scheduled reminder emails: [CONFIRM: effect on already-scheduled reminder emails if LDG-453 stops after batch 1]. | Highest of the movable items: batch 1 of 3 ran in prod on 2026-11-30, so the table stays half-migrated until batches 2 and 3 run. Engineering says the old table still serves the live path (not verified). Rollback "a day or two, I think" is not in the 5.0. Proposed: engineering confirms in writing that the old table serves every scheduled send before this is deferred. | No roadmap row supplied; see the 454 row. |
| 4 | Must-ship | LDG-457 Tooltip copy pass (kept at your request) | 0 (size: [CONFIRM: size of LDG-457]) | Nice to have per Grace Tan; she did not name it as demo. | Not supplied. | No roadmap row supplied; see the 454 row. |
| 5 | Must-ship | LDG-456 Audit trail on reminder edits | 0 | Demo item per Grace Tan. | Not supplied. | No roadmap row supplied; see the 454 row. |
| 6 | Must-ship | LDG-452 SMS channel for reminders | 0 | Demo item per Grace Tan. | Cannot be tested until DEP-1 lands. Proposed: re-decide LDG-452 on 2026-12-11 if DEP-1 is not delivered. | DEP-1 (needed 2026-12-11, not delivered). MS-2 does not list LDG-452. DEP-1 delivery date: [CONFIRM: DEP-1 delivery date] |
| 7 | Must-ship | LDG-451 Reminder schedule engine | 0 | Demo item per Grace Tan. | Not supplied. A testing trim here (Package B) takes a day from the MS-2 critical path. | MS-2 (needs LDG-450 and LDG-451). Unchanged. |
| 8 | Must-ship | LDG-450 Template editor core | 0 | Demo item per Grace Tan. | Not supplied. | MS-2 (needs LDG-450 and LDG-451). Unchanged. |

Days freed by the recommended package: 4.0 + 2.5 + 5.0 = 11.5. Gap 7.0. Surplus 4.5. No item is Cut in this package.

## Decision

pending: the user decides.

## Consequences

Easier: the four demo items and the kept tooltips fit with room. Committed is 27.0 days (excluding LDG-457) against 31.5 net focus, which leaves 4.5 days for LDG-457, for the DEP-1 risk on LDG-452 and for demo-week fixes. No new prod backfill batches run in demo week.

Harder: no reporting CSV export, no dark-mode PDFs and no further backfill batches until after 2026-12-18. The reminders table stays half-migrated until LDG-453 resumes. If the 5.0 for LDG-453 is the full size and not the remainder, less is freed. Ranks 1 and 2 plus any positive remainder on LDG-453 still cover the gap only if the remainder is at least 0.5.

If you want dark-mode PDFs back, restoring LDG-455 (2.5) leaves a surplus of 2.0 and is Package C below.

Follow-ups:

- Engineering confirms the live-path claim for the old table.
- Check DEP-1 on 2026-12-11.
- Size LDG-457.
- Hand the chosen moves to the program roadmap if any MS-n or DEP-n moves (TPM owns that).

## Alternatives considered

| Option | Why not |
|---|---|
| Package B: keep LDG-453; defer LDG-454 and LDG-455 (6.5) and trim about 1.0 day of testing from LDG-451. Frees 7.5, surplus 0.5. | The 1.0 day is your estimate and comes off an MS-2 item. The 0.5 surplus leaves nothing for LDG-457 (unsized) or for the DEP-1 risk on LDG-452. It also runs batches 2 and 3 of the backfill in demo week. It does remove the half-migrated state. If you choose it, the cost is the testing risk on LDG-451, stated once. |
| Package C: defer LDG-453 and LDG-454 (9.0), keep LDG-455. Surplus 2.0. | Viable runner-up. Choose it if dark-mode PDFs matter more to you than 2.5 days of margin. The margin falls from 4.5 to 2.0 before LDG-457 is sized. |
| Package D: defer LDG-452 and LDG-455 (9.0), keep LDG-453 and LDG-454. Surplus 2.0. | LDG-452 is a demo item per Grace Tan. It does remove the DEP-1 testing risk and lets the backfill finish. Choose it only if Grace Tan accepts a demo without SMS. |
| Package E: defer only LDG-454 and LDG-455 (6.5). | Frees 6.5, which is 0.5 short of the 7.0 gap. Deferring LDG-457 does not close it: its size is not supplied, so its days cannot be counted. |
| Cut LDG-453 instead of deferring it. | Cutting leaves the migration permanently half-run after batch 1. Its effect on scheduled reminder emails is not verified, and the rollback cost ("a day or two, I think") is not in the 5.0. |

## Handoff

To: Priya, who decides; then sdm/sprint-planning-and-capacity or tpm/program-roadmap-and-deps for the chosen moves · Carries: MS-2 · DEP-1 · LDG-450 to LDG-457 (Jira keys from the input) · Open: [CONFIRM: effect on already-scheduled reminder emails if LDG-453 stops after batch 1]; [CONFIRM: remaining size of LDG-453 after batch 1]; [CONFIRM: rollback cost of LDG-453]; [CONFIRM: DEP-1 delivery date]; [CONFIRM: size of LDG-457]; [CONFIRM: days actually freed by trimming LDG-451 testing]; [CONFIRM: MS-n from the program roadmap]; [CONFIRM: other deciders]; [CONFIRM: date]

## Import target
Confluence — the decision log.
Also: the chosen option's moves update the Jira epic scope, by hand.
