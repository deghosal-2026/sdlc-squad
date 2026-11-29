You gave me everything the capacity table needs, so I have no clarifying questions. The plan is below. Every number comes from your message, and anything I did not have is marked `[CONFIRM]`. Before you paste anything into a chat, remove any customer personal data.

# Sprint 14 plan — Order-Status squad, 2026-12-07 to 2026-12-18

## Capacity
| Engineer | Gross days | − PTO | − Meetings & ceremonies | − On-call / support / toil | = Net focus days |
|---|---|---|---|---|---|
| A | 10 | 0 | 1.5 (6 h/week × 2 weeks = 12 h ÷ 8 h/day) | 1.0 (on-call week 1: 0.5 + support: 0.5) | 7.5 |
| B | 10 | 0 | 1.5 (6 h/week × 2 weeks = 12 h ÷ 8 h/day) | 1.0 (on-call week 2: 0.5 + support: 0.5) | 7.5 |
| C | 10 | 0 | 1.5 (6 h/week × 2 weeks = 12 h ÷ 8 h/day) | 0.5 (support: 0.5) | 8.0 |
| D | 10 | 2 (PTO 2026-12-10, 2026-12-11) | 1.5 (6 h/week × 2 weeks = 12 h ÷ 8 h/day) | 0.5 (support: 0.5) | 6.0 |
| E | 10 | 0 | 1.5 (6 h/week × 2 weeks = 12 h ÷ 8 h/day) | 0.5 (support: 0.5) | 8.0 |
| F | 10 | 0 | 1.5 (6 h/week × 2 weeks = 12 h ÷ 8 h/day) | 0.5 (support: 0.5) | 8.0 |

Team net focus: 7.5 + 7.5 + 8.0 + 6.0 + 8.0 + 8.0 = 45.0 days.

Sources: gross days are your 10 working days. The meeting load is your 6 h/week each, converted at your 8 focus hours per day. On-call is your rota: A carries 0.5 day in week 1 and B carries 0.5 day in week 2, charged only to them. Support is your 0.5-day buffer each. PTO is D's two days. I kept D's meeting load at the full 1.5 days, as you stated it. If D's meetings fall on the PTO days and drop out, D's net focus rises: `[CONFIRM: D's meeting hours in a PTO week]`.

## Proposed commitment
| Bucket | Items | Net focus days |
|---|---|---|
| Carry-over | 3 carried stories, old sizes kept (2 + 2 + 1) | 5.0 |
| Core / milestone work | US-1 Guest views order status via a link (est. 8d), `[CONFIRM: MS-n from the program roadmap]` | 8.0 |
| Tech debt / reliability / buffer | Flaky-test fix (est. 2d) | 2.0 |
| **Total committed** | | 5.0 + 8.0 + 2.0 = 15.0 ≤ 45.0 |

The carry-over is committed first, at the old sizes you confirmed. All estimates came in days, so I did not convert any points.

Uncommitted capacity: 45.0 − 15.0 = 30.0 days. Next in backlog order are US-3 "An archived order shows the archived message" (est. 3d) and then US-2 "The status page shows no personal data" (S = 1–2d). Both fit: 30.0 − 3.0 − 2.0 = 25.0 days would still be open, using US-2's upper bound. I have not committed them because you listed them as next in the backlog, not as candidates. Pulling them in is your call. Dark mode cannot use the open capacity until it has an estimate.

## Flagged risks
- **Unestimated item:** dark mode has no estimate (0 of 1 sizes supplied). It stays out of the commitment until it is sized: `[CONFIRM: size]`.
- **Large open capacity:** 30.0 of 45.0 net focus days (67%) are uncommitted. With no velocity history, I cannot check these estimates against what the team actually delivered. The gap could be real slack, or the estimates could be low: `[CONFIRM: velocity source]`.
- **Single-person load on US-1:** at 8.0 days, US-1 equals the whole net focus of C, E or F (8.0 ÷ 8.0 = 100%). It is more than A's or B's (8.0 ÷ 7.5 = 107%) and more than D's (8.0 ÷ 6.0 = 133%). If one engineer owns it, they are fully or over-allocated. You may want to split it across two people or into smaller slices.
- **Allocation not checkable:** no assignees were supplied, so I cannot compute each engineer's allocation %: `[CONFIRM: assignment]`.
- **US-2 size is a range:** S = 1–2d, so pulling it in costs 1.0 to 2.0 days. I used 2.0 for the ceiling check.
- **Dependencies not supplied:** I have no program roadmap or dependency table. Any cross-team dependency behind US-1's guest link (for example auth or notification work) is unknown: `[CONFIRM: DEP-n from the program roadmap]`.
- **Incident / review overhead:** you named none for this sprint. I assumed none beyond the on-call and support charges above: `[CONFIRM: known incident/review overhead]`.

Read-back check:
- **Team net focus:** 7.5 + 7.5 + 8.0 + 6.0 + 8.0 + 8.0 = 45.0.
- **Total committed:** 5.0 + 8.0 + 2.0 = 15.0, which is under the 45.0-day ceiling.
- **Sources:** the sprint number, dates, sizes and rota all come from your message. I made no velocity claims and smoothed no over-allocation.

## Import target
Confluence — the sprint planning note.
Also: the committed items move into the Jira sprint, by hand.
