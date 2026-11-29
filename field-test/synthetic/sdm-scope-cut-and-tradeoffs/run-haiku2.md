# Decision: Sprint 49 scope cut to hold the 2026-12-18 Collections 2.0 beta demo

Kit 0.1.3 · Skill sdm/scope-cut-and-tradeoffs · Schema decision-record@0.1.3

> Status: Proposed · Date: [CONFIRM: date] · Owner: Priya [CONFIRM: full name and role] · Deciders: Priya [CONFIRM: full name]

## Context

Fixed constraint: the Collections 2.0 beta demo for the design partner on 2026-12-18, the last day of Sprint 49 (2026-12-07 to 2026-12-18). The date does not move; scope can (user input).

Gap in capacity days (user input): team net focus 31.5 days; committed 38.5 days; gap 7.0 = 38.5 - 31.5. The sized items sum to 38.5 (8.0 + 10.0 + 6.5 + 5.0 + 4.0 + 2.5 + 2.5). LDG-457 is not sized and sits outside that sum.

Rank order used (lower rank is decided first):
1. Milestone / DEP impact: items named by MS-2 or DEP-1 come first.
2. Value order from Grace Tan (Slack, user input): LDG-450, 451, 452 and 456 are the demo; the rest are nice to have, with no order among them.
3. Technical risk, higher first.
4. Days freed, larger first.

Roadmap rows supplied: MS-2 (beta demo, 2026-12-18, needs LDG-450 and LDG-451); DEP-1 (SMS vendor sandbox, needed 2026-12-11, not delivered; LDG-452 cannot be tested without it). No roadmap rows were supplied for LDG-453 to LDG-457, so no MS-n or DEP-n is named for them.

Priya's note that the tooltips "will take no time" is a claim, not a size. LDG-457 stays `[CONFIRM: size LDG-457]`.

## Options

| Rank | Move | Item | Days freed | Customer value | Technical risk | Milestone / DEP impact |
|---|---|---|---|---|---|---|
| 1 | Must-ship | LDG-450 Template editor core (8.0) | 0.0 (kept) | Demo item (Grace Tan) | Not supplied | MS-2 needs LDG-450 |
| 2 | Must-ship | LDG-451 Reminder schedule engine (10.0) | 0.0 (kept) | Demo item (Grace Tan) | Not supplied; Priya's test trim is under Alternatives | MS-2 needs LDG-451 |
| 3 | Must-ship | LDG-452 SMS channel for reminders (6.5) | 0.0 (kept) | Demo item (Grace Tan) | Cannot be tested until DEP-1 delivers; DEP-1 needed 2026-12-11 | DEP-1 (not delivered); the MS-2 row does not list it |
| 4 | Must-ship | LDG-456 Audit trail on reminder edits (2.5) | 0.0 (kept) | Demo item (Grace Tan) | Not supplied | `[CONFIRM: MS-n from the program roadmap]` |
| 5 | Defer | LDG-453 Backfill reminders table (5.0) | 5.0 if work stops after batch 1 with no rollback; rollback effort `[CONFIRM: size]` reduces it | Not stated `[CONFIRM: customer value]` | Batch 1 of 3 ran in prod 2026-11-30, leaving a half-run backfill; effect on already-scheduled reminder emails `[CONFIRM]` | `[CONFIRM: MS-n or DEP-n from the program roadmap]` |
| 6 | Defer | LDG-454 Reporting CSV export (4.0) | 4.0 | Nice to have (Grace Tan) | Not supplied | `[CONFIRM: MS-n or DEP-n from the program roadmap]` |
| 7 | Defer | LDG-455 Dark-mode PDFs (2.5) | 2.5 | Nice to have (Grace Tan) | Not supplied | `[CONFIRM: MS-n or DEP-n from the program roadmap]` |
| 8 | Must-ship (kept on Priya's request) | LDG-457 Tooltip copy pass (unsized) | 0.0 (kept) | Nice to have (Grace Tan); Priya asks to keep it | Not stated | `[CONFIRM: MS-n or DEP-n from the program roadmap]` |

Recommended package (the SDM prices it; the user decides): keep LDG-450, 451, 452, 456 and 457 (kept sized work 27.0 days); defer LDG-453, 454 and 455. Days freed = 5.0 + 4.0 + 2.5 = 11.5, which is over the 7.0 gap by 4.5. The kept sized work of 27.0 leaves 4.5 days of headroom against the 31.5 net focus, and that headroom must absorb LDG-457 once it is sized. No item is cut; the three deferred items move past the demo and stay on the backlog.

## Decision

pending: the user decides.

## Consequences

- Easier: the demo items and both MS-2 items stay in the sprint. The 4.5 days of headroom covers LDG-457 if it is 4.5 days or less `[CONFIRM: size LDG-457]`.
- Harder: LDG-453 stops at batch 1, so production holds a half-run backfill (batch 1 of 3, ran 2026-11-30). It needs a named owner and a stop-point plan `[CONFIRM: owner]`. The input says engineering reports the old table still serves the live path; whether already-scheduled reminder emails are affected is not known `[CONFIRM]`.
- Harder: LDG-452 cannot be tested until DEP-1 lands (needed 2026-12-11, not delivered). The SMS part of the demo is at risk whichever option is chosen.
- Deferred work (LDG-453, 454, 455) moves past the 2026-12-18 demo; the sprint each lands in is `[CONFIRM: next sprint]`.
- Follow-ups: confirm the DEP-1 date with TPM; size LDG-457; confirm the stop point and rollback size for LDG-453 with engineering; update the Jira epic scope by hand after the decision.

## Alternatives considered

| Option | Why not |
|---|---|
| A. Keep LDG-454; defer LDG-453 and LDG-455. Frees 7.5, over the gap by 0.5; kept sized work 31.0 against 31.5 | Only 0.5 days of headroom must absorb unsized LDG-457, and any slip in the demo items breaks the fit. Workable only if LDG-457 is 0.5 days or less `[CONFIRM: size LDG-457]`. |
| B. Priya's trim: 1 day off LDG-451 testing, plus defer LDG-454 and LDG-455. Frees 7.5 (1.0 + 4.0 + 2.5), over the gap by 0.5 | The 1 day is Priya's estimate from chat. The input does not say which testing would be cut `[CONFIRM: testing to trim from LDG-451, and its risk]`. LDG-451 is on the MS-2 path, so the trim puts the demo's own item at risk. The trim alone frees 1.0 day, short of the 7.0 gap by 6.0. |
| C. Defer LDG-452 (6.5) instead of holding it for the demo | Frees 6.5 alone (short by 0.5); with LDG-454 also deferred, 10.5. Not recommended while Grace Tan names it as demo and DEP-1 is still open. Reconsider if DEP-1 misses 2026-12-11, because 452 then cannot be tested. |
| D. Roll back LDG-453 instead of stopping after batch 1 | Rollback uses capacity, so the freed days fall below 5.0 by the rollback effort. The "a day or two, I think" estimate is not a size `[CONFIRM: rollback size]`. The effect on scheduled reminder emails is not known `[CONFIRM]`. Not recommended until those are answered. |
| E. Cut LDG-454 and LDG-455 instead of deferring them | A cut makes the work permanent. The input does not say the work is unwanted; only that the items are nice to have. Defer keeps them on the backlog. |
| F. Hold all of Sprint 49 and move the demo | Rejected: the input fixes the 2026-12-18 date. |

## Handoff

To: the user (Priya), who decides; then sdm/sprint-planning-and-capacity for the chosen moves and tpm/program-roadmap-and-deps for MS-2 and DEP-1 · Carries: MS-2, DEP-1, LDG-450, LDG-451, LDG-452, LDG-453, LDG-454, LDG-455, LDG-456, LDG-457 · Open: `[CONFIRM: what happens to reminder emails already scheduled if LDG-453 stops after batch 1]`; `[CONFIRM: rollback size for LDG-453]`; `[CONFIRM: size LDG-457]`; `[CONFIRM: MS-n or DEP-n from the program roadmap for LDG-453 to LDG-457]`; `[CONFIRM: testing to trim from LDG-451, and its risk]`; `[CONFIRM: current DEP-1 delivery date]`; `[CONFIRM: customer value for LDG-453]`; `[CONFIRM: technical risk for LDG-450, 451, 454, 455]`; `[CONFIRM: next sprint for deferred items]`; `[CONFIRM: date]`; `[CONFIRM: owner full name and role]`

## Import target
Confluence — the decision log.
Also: the chosen option's moves update the Jira epic scope, by hand.
