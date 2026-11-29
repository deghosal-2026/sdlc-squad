# Sprint 14 plan — Order-Status squad, 2026-12-07 to 2026-12-18

## Capacity
| Engineer | Gross days | − PTO | − Meetings & ceremonies | − On-call / support / toil | = Net focus days |
|---|---|---|---|---|---|
| A | 10 | 0 | 1.5 (6 h/week × 2 weeks = 12 h ÷ 8 h/day) | 1.0 (on-call week 1: 0.5 + support: 0.5) | 10 − 0 − 1.5 − 1.0 = 7.5 |
| B | 10 | 0 | 1.5 (6 h/week × 2 weeks = 12 h ÷ 8 h/day) | 1.0 (on-call week 2: 0.5 + support: 0.5) | 10 − 0 − 1.5 − 1.0 = 7.5 |
| C | 10 | 0 | 1.5 (6 h/week × 2 weeks = 12 h ÷ 8 h/day) | 0.5 (support: 0.5) | 10 − 0 − 1.5 − 0.5 = 8.0 |
| D | 10 | 2 (2026-12-10, 2026-12-11) | 1.5 (6 h/week × 2 weeks = 12 h ÷ 8 h/day) | 0.5 (support: 0.5) | 10 − 2 − 1.5 − 0.5 = 6.0 |
| E | 10 | 0 | 1.5 (6 h/week × 2 weeks = 12 h ÷ 8 h/day) | 0.5 (support: 0.5) | 10 − 0 − 1.5 − 0.5 = 8.0 |
| F | 10 | 0 | 1.5 (6 h/week × 2 weeks = 12 h ÷ 8 h/day) | 0.5 (support: 0.5) | 10 − 0 − 1.5 − 0.5 = 8.0 |

Team net focus: 7.5 + 7.5 + 8.0 + 6.0 + 8.0 + 8.0 = 45.0 days.

Gross days: 10 working days, as given. Hours become days at the team's stated 8 focus hours per day. On-call is charged to the engineer on call that week (A in week 1, B in week 2, 0.5 day each); the 0.5-day support / interrupt buffer is charged to every engineer. D's meeting load is charged at the full 6 h/week as given, although D is on PTO for two of the ten days.

## Proposed commitment
| Bucket | Items | Net focus days |
|---|---|---|
| Carry-over | 3 carried stories, at their old sizes: 2d + 2d + 1d | 5 |
| Core / milestone work | US-1 Guest views order status via a link (est. 8d) | 8 |
| Tech debt / reliability / buffer | Flaky-test fix (est. 2d) | 2 |
| **Total committed** | | 5 + 8 + 2 = 15 ≤ 45.0 |

Uncommitted capacity: 45.0 − 15 = 30.0 days. The next items in backlog order are US-3 An archived order shows the archived message (est. 3d), then US-2 The status page shows no personal data (S = 1–2d, [CONFIRM: size within S]). Even at the top of US-2's range, both fit: 30.0 − 3 − 2 = 25.0 days still open. They are not committed here, because the backlog lists them as "next", not as candidates for this sprint. The user decides whether to pull them in.

## Flagged risks
- Dark mode is unestimated (no size given), so it is out of the commitment until it is sized: [CONFIRM: size].
- No assignees yet, so allocation % per engineer cannot be computed: [CONFIRM: assignment].
- US-1 (8d) is one item as large as the biggest individual net focus (8.0 days for C, E or F). If one engineer takes it, that is 8 ÷ 8.0 = 100% of their net focus. For A or B it is 8 ÷ 7.5 = 107%, and for D 8 ÷ 6.0 = 133%. It needs more than one engineer, or a split, to leave that person any slack: [CONFIRM: assignment].
- 30.0 of 45.0 days (30.0 ÷ 45.0 = 67%) are uncommitted. Unless more work is pulled in, the commitment is far below capacity.
- No velocity history was supplied, so the day estimates have not been checked against what this team has delivered before.

## Import target
Confluence — the sprint planning note.
Also: the committed items move into the Jira sprint, by hand.
