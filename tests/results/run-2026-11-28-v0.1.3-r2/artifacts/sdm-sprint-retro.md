# Sprint retro — Sprints 13 and 14, 2026-11-23 to 2026-12-18

## What the data shows
| Metric | Sprint 13 | Sprint 14 | Source |
|---|---|---|---|
| Dates | 2026-11-23 to 2026-12-04 | 2026-12-07 to 2026-12-18 | user message |
| Committed | [CONFIRM: Sprint 13 plan not available] | 15.0 days = carry-over 5d (2d + 2d + 1d, ORD-101, ORD-102, ORD-103) + US-1 8d (ORD-110) + flaky-test fix 2d (ORD-111) | Sprint 14 plan |
| Done (count) | 4 (ORD-97, ORD-98, ORD-99, ORD-100) | 4 (ORD-101, ORD-102, ORD-103, ORD-111) | done-ticket export |
| Done (size) | 2d + 1d + 3d + 1d = 7d | 2d + 2d + 1d + 2d = 7d | done-ticket export |
| Carried at sprint end | 3 stories, 2d + 2d + 1d = 5d (ORD-101, ORD-102, ORD-103) | 1 item, 8d (ORD-110, in review) | Sprint 14 plan (carry-over); done-ticket export (ORD-110) |
| Reconciliation | done 7d + carried 5d = committed [CONFIRM: Sprint 13 commitment] — cannot be checked without the Sprint 13 plan | done 7d + carried 8d = committed 15d — adds up | Sprint 14 plan; done-ticket export |
| Completion vs commitment | [CONFIRM: Sprint 13 commitment] | 7d ÷ 15d = 46.7% | Sprint 14 plan; done-ticket export |
| Reopen rate | 2 reopens ÷ 4 done = 50% (ORD-97, ORD-100) | 1 reopen ÷ 4 done = 25% (ORD-101) | done-ticket export |
| Biggest item shipped | ORD-99, 3d | ORD-101, ORD-102, ORD-111, 2d each | done-ticket export |
| Smallest item shipped | ORD-98, ORD-100, 1d each | ORD-103, 1d | done-ticket export |
| Interrupts / on-call | [CONFIRM: unmeasured — interrupts not logged] | [CONFIRM: unmeasured — interrupts not logged] | user message |

## Went well / hurt
| Kind (went well / hurt) | Observation | Tickets | Source |
|---|---|---|---|
| went well | All three carry-over stories, ring-fenced at their old sizes, finished in Sprint 14 (5d of 5d) | ORD-101, ORD-102, ORD-103 | Sprint 14 plan; done-ticket export |
| went well | The planned flaky-test fix shipped in Sprint 14, not reopened | ORD-111 | Sprint 14 plan; done-ticket export |
| went well | Sprint 13's two non-copy items shipped without a reopen, including its largest item (3d) | ORD-98, ORD-99 | done-ticket export |
| hurt | 3 of 8 done tickets were reopened across the window (2 in Sprint 13, 1 in Sprint 14); both Sprint 13 reopens are copy tickets. The export records no reopen cause. | ORD-97, ORD-100, ORD-101 | done-ticket export |
| hurt | US-1, the largest committed item (8d of 15d), ended Sprint 14 in review and carried to the next sprint. The export records no cause for the carry. | ORD-110 | Sprint 14 plan; done-ticket export |
| hurt | Sprint 13 completion vs commitment cannot be measured: the Sprint 13 plan is not available | no ticket — missing plan | user message |
| hurt | What interrupted the team in either sprint is unknown: interrupts were not logged | no ticket — not logged | user message |

## What we change
| ID | Action | Addresses | Owner | DoD | Enters sprint |
|---|---|---|---|---|---|
| T-1 | Review the three reopened tickets and record the reopen cause on each | Hurt: 3 reopens (ORD-97, ORD-100, ORD-101) with no recorded cause | [CONFIRM: owner] | ORD-97, ORD-100 and ORD-101 each carry a written reopen cause, readable by anyone on the team | Next sprint's debt-buffer, via `sprint-planning-and-capacity` [CONFIRM: sprint] |
| T-2 | Record why ORD-110 did not finish in Sprint 14, before it is sized for the next sprint | Hurt: ORD-110 carried with no recorded cause | [CONFIRM: owner] | ORD-110 carries a written carry cause, and the next sprint plan states whether it keeps 8d or is re-estimated | Next sprint's debt-buffer, via `sprint-planning-and-capacity` [CONFIRM: sprint] |
| T-3 | Log interrupts (unplanned work, on-call pulls) through the sprint | Hurt: interrupts not logged | [CONFIRM: owner] | An interrupt log exists for the sprint with one row per interrupt and its hours, available at the next retro | Next sprint's debt-buffer, via `sprint-planning-and-capacity` [CONFIRM: sprint] |
| T-4 | Store each sprint plan (committed items and sizes) where the retro can read it | Hurt: Sprint 13 plan not available | [CONFIRM: owner] | The next sprint's plan is saved at a named location [CONFIRM: location] and the next retro reads its commitment from it | Next sprint's debt-buffer, via `sprint-planning-and-capacity` [CONFIRM: sprint] |

## Carry-over disposition
- `ORD-101`, `ORD-102`, `ORD-103` — re-committed in Sprint 14 at their old sizes; done.
- `ORD-110` — re-committed: carried to the next sprint per the export; size kept at 8d or re-estimated [CONFIRM: size for the next sprint].

## Import target
Confluence — the team retro page.
Also: each `T-n` action item becomes a Jira ticket, copied by hand.
