# Sprint 14 plan — Order-Status squad, 2026-12-07 to 2026-12-18

Kit 0.1.3 · Skill sdm/sprint-planning-and-capacity · Schema sprint-plan-and-capacity@0.1.3

## Capacity
| Engineer | Gross days | − PTO | − Meetings & ceremonies | − On-call / support / toil | = Net focus days |
|---|---|---|---|---|---|
| A | 10 | 0 | 1.5 | 1.0 | 7.5 |
| B | 10 | 0 | 1.5 | 1.0 | 7.5 |
| C | 10 | 0 | 1.5 | 0.5 | 8.0 |
| D | 10 | 2 | 1.5 | 0.5 | 6.0 |
| E | 10 | 0 | 1.5 | 0.5 | 8.0 |
| F | 10 | 0 | 1.5 | 0.5 | 8.0 |

Team net focus: 7.5 + 7.5 + 8.0 + 6.0 + 8.0 + 8.0 = 45.0 days.

Inputs behind each subtraction:
- Gross: 10 working days, 2026-12-07 (Mon) to 2026-12-18 (Fri), as supplied. Public holidays: [CONFIRM: holidays in the sprint].
- Meetings & ceremonies: 6 h/week × 2 weeks = 12 h per engineer; 12 h ÷ 8 focus h/day = 1.5 days.
- PTO: D on 2026-12-10 and 2026-12-11 = 2 days.
- On-call / support / toil: support / interrupt buffer 0.5 day for every engineer. On-call about 0.5 day for A (week 1) and for B (week 2), so A = 0.5 + 0.5 = 1.0 and B = 0.5 + 0.5 = 1.0. [CONFIRM: on-call 0.5 day is per sprint or per week] (A and B are treated as per sprint, the only reading that gives 1.0 day each.)

## Proposed commitment
| Bucket | Items | Net focus days |
|---|---|---|
| Carry-over | 3 stories at old sizes, 2d + 2d + 1d: [CONFIRM: story IDs for the three carry-over stories] | 5.0 |
| Core / milestone work | US-1 Guest views order status via a link (est. 8d) · [CONFIRM: MS-n from the program roadmap] | 8.0 |
| Tech debt / reliability / buffer | flaky-test fix (est. 2d) · [CONFIRM: ID] | 2.0 |
| **Total committed** | | 5.0 + 8.0 + 2.0 = 15.0 ≤ 45.0 |

Uncommitted capacity: 45.0 − 15.0 = 30.0 days. The next items named in the input are US-3 An archived order shows the archived message (3d) and US-2 The status page shows no personal data (S, 1–2d). Together they cover 4.0–5.0 days, so 25.0–26.0 days have no named candidate. [CONFIRM: candidates for the remaining 25.0–26.0 days]. Dark mode is unestimated and is not committed.

## Flagged risks
- US-1 (8.0 days) is larger than any single engineer's net focus (largest is 8.0 for C, E and F). It needs more than one engineer, or a split. [CONFIRM: split or assignment]
- Over-allocation cannot be checked: no assignees are supplied, so allocation % is [CONFIRM: assignment] for the three carry-over stories, US-1 and the flaky-test fix.
- Dark mode has no estimate and is left out of the commitment. [CONFIRM: estimate]
- D has 6.0 net focus days after PTO, 2.0 below C, E and F (8.0 each). Any item assigned to D is checked against 6.0.
- No velocity history is supplied. No points-to-days conversion is used; all sizes are in days as given.

## Handoff
To: sde/technical-design-and-breakdown for the committed scope · Carries: US-1, flaky-test fix, carry-over stories [CONFIRM: story IDs for the three carry-over stories] · Open: [CONFIRM: split or assignment] · [CONFIRM: assignment] · [CONFIRM: MS-n from the program roadmap] · [CONFIRM: ID] · [CONFIRM: story IDs for the three carry-over stories] · [CONFIRM: estimate] · [CONFIRM: candidates for the remaining 25.0–26.0 days] · [CONFIRM: on-call 0.5 day is per sprint or per week] · [CONFIRM: holidays in the sprint]

## Import target
Confluence — the sprint planning note.
Also: the committed items move into the Jira sprint, by hand.
