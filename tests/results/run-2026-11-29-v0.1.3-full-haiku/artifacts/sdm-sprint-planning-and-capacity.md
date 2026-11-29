# Sprint 14 plan — Order-Status squad, 2026-12-07 to 2026-12-18

Kit 0.1.3 · Skill sdm/sprint-planning-and-capacity · Schema sprint-plan-and-capacity@0.1.3

## Capacity
| Engineer | Gross days | − PTO | − Meetings & ceremonies | − On-call / support / toil | = Net focus days |
|---|---|---|---|---|---|
| A | 10 | 0 | 1.5 (6 h/wk × 2 = 12 h ÷ 8 h/day) | 1.0 (on-call wk 1: 0.5; support buffer: 0.5) | 7.5 |
| B | 10 | 0 | 1.5 (12 h ÷ 8 h/day) | 1.0 (on-call wk 2: 0.5; support buffer: 0.5) | 7.5 |
| C | 10 | 0 | 1.5 (12 h ÷ 8 h/day) | 0.5 (support buffer: 0.5; no on-call) | 8.0 |
| D | 10 | 2 (2026-12-10, 2026-12-11) | 1.5 (12 h ÷ 8 h/day) | 0.5 (support buffer: 0.5; no on-call) | 6.0 |
| E | 10 | 0 | 1.5 (12 h ÷ 8 h/day) | 0.5 (support buffer: 0.5; no on-call) | 8.0 |
| F | 10 | 0 | 1.5 (12 h ÷ 8 h/day) | 0.5 (support buffer: 0.5; no on-call) | 8.0 |

Team net focus: 7.5 + 7.5 + 8.0 + 6.0 + 8.0 + 8.0 = 45.0 days.

Inputs: 10 working days and 8 focus hours per day from the user. Meetings are 6 h/week per person, so 12 h per sprint. On-call is charged only to A (week 1) and B (week 2), at the "about 0.5 day" given. Support buffer is 0.5 day each. Days are as supplied and are not averaged.

## Proposed commitment
| Bucket | Items | Net focus days |
|---|---|---|
| Carry-over | 3 stories at old sizes: [CONFIRM: carry-over story IDs and titles] (2d + 2d + 1d) | 5.0 |
| Core / milestone work | US-1 Guest views order status via a link (8d); US-3 An archived order shows the archived message (3d); US-2 The status page shows no personal data (committed at upper bound 2d of S = 1–2d) | 13.0 (8 + 3 + 2) |
| Tech debt / reliability / buffer | flaky-test fix ([CONFIRM: flaky-test fix ID]) (2d) | 2.0 |
| **Total committed** | | 5.0 + 13.0 + 2.0 = 20.0 ≤ 45.0 |

Uncommitted capacity: 45.0 − 20.0 = 25.0 days. Dark mode is unestimated and is not committed (see Flagged risks). The input lists no further sized candidates, so the 25.0 days stay open: [CONFIRM: further candidates from the backlog].

Fit order: carry-over ring-fenced first (5.0), then backlog order: US-1 (8.0, running total 13.0), flaky-test fix (2.0, running total 15.0), dark mode skipped (no estimate), US-3 (3.0, running total 18.0), US-2 (2.0, running total 20.0). No item breached the ceiling of 45.0.

## Flagged risks
- Dark mode has no estimate: [CONFIRM: size]. Excluded from the commitment.
- US-2 is sized as S = 1–2d. Committed at 2.0 (upper bound). At 1.0 the total committed would be 19.0 and uncommitted 26.0. [CONFIRM: US-2 size, 1–2d or fixed].
- No assignees were supplied, so no engineer's allocation % can be computed (assigned days ÷ net focus days). Over-allocation status for A–F: [CONFIRM: assignment].
- Single-point-of-failure tasks cannot be identified without assignments: [CONFIRM: assignment].
- No velocity history was supplied. No velocity claim is made; all sizes are the days given in the input: [CONFIRM: velocity source].
- Committed 20.0 of 45.0 team net focus days (44%). The 25.0 uncommitted days are either an unlisted backlog or capacity to be planned elsewhere: [CONFIRM: further candidates from the backlog].
- Carry-over and flaky-test items have no IDs, so the plan cannot reference them by US-n or T-n yet: [CONFIRM: carry-over story IDs and titles], [CONFIRM: flaky-test fix ID].
- On-call is given as "about 0.5 day" each. Taken as 0.5: [CONFIRM: on-call days exact].

## Handoff
To: sde/technical-design-and-breakdown for the committed scope · Carries: US-1, US-3, US-2, flaky-test fix, [CONFIRM: carry-over story IDs and titles] · Open: [CONFIRM: assignment]; [CONFIRM: carry-over story IDs and titles]; [CONFIRM: flaky-test fix ID]; [CONFIRM: size]; [CONFIRM: US-2 size, 1–2d or fixed]; [CONFIRM: further candidates from the backlog]; [CONFIRM: on-call days exact]; [CONFIRM: velocity source]

## Import target
Confluence — the sprint planning note.
Also: the committed items move into the Jira sprint, by hand.
