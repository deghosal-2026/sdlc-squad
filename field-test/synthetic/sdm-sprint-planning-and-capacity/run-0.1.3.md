# Sprint 50 plan — Collections squad, 2026-12-21 to 2027-01-01

Kit 0.1.3 · Skill sdm/sprint-planning-and-capacity · Schema sprint-plan-and-capacity@0.1.3

## Capacity
| Engineer | Gross days | − PTO | − Meetings & ceremonies | − On-call / support / toil | = Net focus days |
|---|---|---|---|---|---|
| Tomasz Wieczorek | 8 | 0 | 1.5 (9h ÷ 6) | 2 (on call week of 2026-12-28) | 4.5 |
| Aisha Okafor | 8 | 0 | 1.75 (9h + 1.5h INC-14 review = 10.5h ÷ 6) | 2 (on call week of 2026-12-21) | 4.25 |
| Mateus Carvalho | 8 | 0 | 2.25 (12h + 1.5h INC-14 review = 13.5h ÷ 6) | 0 | 5.75 |
| Jun Park | 8 | 2 (2026-12-24, 2026-12-28) | 1.5 (9h ÷ 6) | 0 | 4.5 |
| Esi Mensah | 8 | 4 (2026-12-28 to 2026-12-31) | 1.5 (9h ÷ 6) | 0 | 2.5 |
| Hannah Lindqvist | 8 | 0 | 1.5 (9h ÷ 6) | 0 | 6.5 |

Team net focus: 4.5 + 4.25 + 5.75 + 4.5 + 2.5 + 6.5 = 28 days.

Inputs behind the arithmetic:
- Gross days: the sprint is 10 working days (2026-12-21 to 2027-01-01, Mon to Fri). The two company holidays (2026-12-25, 2027-01-01) are removed from gross, so gross = 10 − 2 = 8 for everyone.
- PTO counts working days that are not company holidays. Jun Park, 2026-12-24 to 2026-12-28: 2026-12-24 and 2026-12-28 = 2 days (2026-12-25 is already a holiday). Esi Mensah, 2026-12-28 to 2027-01-01: 2026-12-28, 2026-12-29, 2026-12-30, 2026-12-31 = 4 days (2027-01-01 is already a holiday).
- Meetings: hours per person per sprint as supplied, converted at the supplied 6 focus hours per day. They are not reduced for PTO or holidays, because the input gives them per sprint; [CONFIRM: whether Jun Park's and Esi Mensah's meeting hours shrink with their PTO].
- INC-14 postmortem review: 1.5h = 0.25 day, charged to Mateus Carvalho and Aisha Okafor only (the two attendees, first week).
- On-call: 2 focus days for one on-call week, charged to the engineer on call that week (Aisha Okafor, week of 2026-12-21; Tomasz Wieczorek, week of 2026-12-28), as the team counts it. No other support or toil hours were supplied: [CONFIRM: support / interrupt hours per engineer outside on-call].

## Proposed commitment
| Bucket | Items | Net focus days |
|---|---|---|
| Carry-over | LDG-402 Invoice PDF fonts bug (3d, Hannah Lindqvist); LDG-388 Webhook retry rework (4d, Tomasz Wieczorek) — both at their old sizes | 3 + 4 = 7 |
| Core / milestone work | LDG-410 Template editor autosave (6d, Mateus Carvalho); LDG-415 Reminder SMS channel (8d, Aisha Okafor); LDG-421 Dunning schedule UI (5d, Hannah Lindqvist); LDG-430 Currency rounding fix (2d, Jun Park). MS-n: [CONFIRM: MS-n from the program roadmap] | 6 + 8 + 5 + 2 = 21 |
| Tech debt / reliability / buffer | None fits under the ceiling after the items above. LDG-445 Quarantine flaky dunning test (2d, Jun Park) is not committed; see Flagged risks. Buffer size: [CONFIRM: debt buffer days] | 0 |
| **Total committed** | | 7 + 21 + 0 = 28 ≤ 28 |

Uncommitted capacity: 28 − 28 = 0 days — nothing is open. Pull next, if capacity frees: LDG-440 Xero connector (10d, labelled next in backlog, not a candidate this sprint).

Fit order used: carry-over first (7), then the backlog's own order: LDG-410 (running total 13), LDG-415 (21), LDG-421 (26), LDG-430 (28). LDG-433 and LDG-436 are not committed (see Flagged risks). LDG-445 would take the total to 30, which breaches the 28-day ceiling, so it is skipped.

Debt buffer: you asked me to choose the buffer. I did not set a size, because the kit does not pick a buffer without the team's own data behind it. Today the plan holds 0 days of buffer, and on-call and the INC-14 review are already in the capacity table. The size is `[CONFIRM: debt buffer days]`. Any buffer you set comes out of the core bucket, which is a cut decision for you, PMT and TPM (`sdm/scope-cut-and-tradeoffs`), not this plan.

Read-back: team net focus re-added = 4.5 + 4.25 + 5.75 + 4.5 + 2.5 + 6.5 = 28. Total committed re-added = 7 + 21 + 0 = 28. 28 ≤ 28.

## Flagged risks
- Over-allocated: Aisha Okafor, assigned 8 days (LDG-415) ÷ 4.25 net focus = 188%.
- Over-allocated: Hannah Lindqvist, assigned 3 + 5 = 8 days (LDG-402, LDG-421) ÷ 6.5 net focus = 123%.
- Over-allocated: Mateus Carvalho, assigned 6 days (LDG-410) ÷ 5.75 net focus = 104%.
- Near ceiling: Tomasz Wieczorek, assigned 4 days (LDG-388) ÷ 4.5 net focus = 89%. Not over, but any growth in LDG-388 puts him over.
- Under-assigned: Jun Park, assigned 2 days (LDG-430) ÷ 4.5 = 44%; Esi Mensah, 0 days assigned ÷ 2.5 = 0%. The team total fits (28 ≤ 28) while three engineers are over-allocated, so the commitment only holds if work moves between people. The plan does not smooth this; who takes what is your call: [CONFIRM: reassignment of LDG-410, LDG-415 or LDG-421].
- Single point of failure: LDG-415 Reminder SMS channel (8d) sits with Aisha Okafor alone (only she knows the SMS vendor API). She is also on call in week one (2 days) and attends the INC-14 review (0.25 day); no other name is on the task.
- Single point of failure: LDG-388 Webhook retry rework with Tomasz Wieczorek alone; he is on call in week two (2 days of his 8 are already charged).
- Carry-over not re-estimated: LDG-388 is kept at 4d as you instructed. Tomasz says "probably 2 left" but has not re-estimated, so the plan does not use 2. If 2 days is confirmed, 4 − 2 = 2 days would free up: [CONFIRM: LDG-388 remaining days].
- Not committed, unestimated: LDG-436 Statement email template has no estimate and no assignee: [CONFIRM: LDG-436 size]; [CONFIRM: assignment for LDG-436].
- Not committed, no conversion: LDG-433 Audit log export is "8 points" (Esi Mensah). There is no points history, so points cannot become days: [CONFIRM: points-to-days]. Even at 1 point = 1 day, 8 days against Esi's 2.5 net focus days would be 320%; shown only to flag the risk, not as an estimate.
- Not committed, would breach ceiling: LDG-445 Quarantine flaky dunning test (2d, Jun Park). Adding it makes 28 + 2 = 30 > 28, a 2-day gap. The plan stops at stating the gap.
- Dependencies: none were named in the input. Not verified: [CONFIRM: DEP-n from the program roadmap].
- Sprint boundary: the sprint ends on a company holiday (2027-01-01); I did not verify that the team's sprint review and planning fit on 2026-12-31.

## Handoff
To: tpm/program-status-review for milestone feasibility, or sde/technical-design-and-breakdown for the committed scope · Carries: LDG-402, LDG-388, LDG-410, LDG-415, LDG-421, LDG-430; US-n: [CONFIRM: US-n for the committed items] · Open: [CONFIRM: debt buffer days]; [CONFIRM: reassignment of LDG-410, LDG-415 or LDG-421]; [CONFIRM: LDG-388 remaining days]; [CONFIRM: LDG-436 size]; [CONFIRM: assignment for LDG-436]; [CONFIRM: points-to-days]; [CONFIRM: whether Jun Park's and Esi Mensah's meeting hours shrink with their PTO]; [CONFIRM: support / interrupt hours per engineer outside on-call]; [CONFIRM: MS-n from the program roadmap]; [CONFIRM: DEP-n from the program roadmap]; [CONFIRM: US-n for the committed items]

## Import target
Confluence — the sprint planning note.
Also: the committed items move into the Jira sprint, by hand.
