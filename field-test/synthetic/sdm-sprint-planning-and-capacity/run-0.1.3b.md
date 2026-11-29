# Sprint 50 plan — Collections squad, 2026-12-21 to 2027-01-01

Kit 0.1.3 · Skill sdm/sprint-planning-and-capacity · Schema sprint-plan-and-capacity@0.1.3

## Capacity
| Engineer | Gross days | − PTO | − Meetings & ceremonies | − On-call / support / toil | = Net focus days |
|---|---|---|---|---|---|
| Tomasz Wieczorek | 10 | 2 (company holidays 2026-12-25, 2027-01-01) | 1.5 (9h ÷ 6h/day) | 2 (on call week of 2026-12-28) | 10 − 2 − 1.5 − 2 = 4.5 |
| Aisha Okafor | 10 | 2 (company holidays) | 1.75 (9h ÷ 6 = 1.5, plus INC-14 review 1.5h ÷ 6 = 0.25) | 2 (on call week of 2026-12-21) | 10 − 2 − 1.75 − 2 = 4.25 |
| Mateus Carvalho | 10 | 2 (company holidays) | 2.25 (12h ÷ 6 = 2, plus INC-14 review 1.5h ÷ 6 = 0.25) | 0 (not on call) | 10 − 2 − 2.25 − 0 = 5.75 |
| Jun Park | 10 | 4 (company holidays 2 + PTO 2026-12-24 and 2026-12-28 = 2; 2026-12-25 is already a holiday, not counted twice) | 1.5 (9h ÷ 6) | 0 (not on call) | 10 − 4 − 1.5 − 0 = 4.5 |
| Esi Mensah | 10 | 6 (company holidays 2 + PTO 2026-12-28, 2026-12-29, 2026-12-30, 2026-12-31 = 4; 2027-01-01 is already a holiday) | 1.5 (9h ÷ 6) | 0 (not on call) | 10 − 6 − 1.5 − 0 = 2.5 |
| Hannah Lindqvist | 10 | 2 (company holidays) | 1.5 (9h ÷ 6) | 0 (not on call) | 10 − 2 − 1.5 − 0 = 6.5 |

Team net focus: 4.5 + 4.25 + 5.75 + 4.5 + 2.5 + 6.5 = 28 days.

Inputs behind the cells: gross is 10 working days (Mon 2026-12-21 to Fri 2027-01-01, two weeks); hours-per-day is 6 (supplied); meetings are 9h per person per sprint, 12h for Mateus (supplied); one on-call week costs 2 days (supplied); PTO is from the HR calendar (supplied). Meeting hours are charged in full to Jun and Esi although they are on PTO for part of the sprint, because the input says "per person per sprint" (see Flagged risks).

## Proposed commitment
| Bucket | Items | Net focus days |
|---|---|---|
| Carry-over | LDG-402 Invoice PDF fonts bug (3d, Hannah); LDG-388 Webhook retry rework (4d, Tomasz), both kept at their old sizes | 3 + 4 = 7 |
| Core / milestone work | LDG-410 Template editor autosave (6d, Mateus); LDG-415 Reminder SMS channel (8d, Aisha); LDG-421 Dunning schedule UI (5d, Hannah); LDG-430 Currency rounding fix (2d, Jun). US-n / MS-n: [CONFIRM: US-n / MS-n for these items] | 6 + 8 + 5 + 2 = 21 |
| Tech debt / reliability / buffer | none fits under the ceiling; LDG-445 Quarantine flaky dunning test (2d, Jun) is not committed (see Flagged risks) | 0 |
| **Total committed** | | 7 + 21 + 0 = 28 ≤ 28 |

Uncommitted capacity: 28 − 28 = 0 days. Nothing is pulled next: LDG-440 Xero connector (10d) is "next in backlog" and is not a candidate for this sprint.

## Flagged risks
- Debt buffer is 0 days. The input says "use whatever buffer you think is right". I have no sprint history to size a buffer from, so none is invented. The ceiling is used up by carry-over (7) and core items in backlog order (21). LDG-445 (2d) would take the total to 30 > 28, so it is skipped. Proposed: if you want the buffer, the choice is to drop a core item for LDG-445, which is a cut decision (`sdm/scope-cut-and-tradeoffs`, with PMT and TPM), not made here.
- LDG-388 is committed at its old size of 4 days. Tomasz says "probably 2 left" but has not re-estimated: [CONFIRM: LDG-388 re-estimate]. If it is re-estimated to 2 days, the total becomes 26 and the uncommitted capacity becomes 2 days, which is exactly LDG-445's size (Proposed: pull LDG-445 then).
- Aisha is over-allocated: LDG-415 8 days ÷ net focus 4.25 = 188.2% (3.75 days over). It is also a single point of failure: only Aisha knows the SMS vendor API (named in the input). She is also the on-call engineer in week 1 and attends the INC-14 review.
- Hannah is over-allocated: LDG-402 3 + LDG-421 5 = 8 days ÷ net focus 6.5 = 123.1% (1.5 days over).
- Mateus is over-allocated: LDG-410 6 days ÷ net focus 5.75 = 104.3% (0.25 days over).
- Tomasz is at 88.9%: LDG-388 4 days ÷ net focus 4.5 (0.5 days free).
- Jun is at 44.4%: LDG-430 2 days ÷ net focus 4.5 (2.5 days free). Esi is at 0%: nothing committed against net focus 2.5 (2.5 days free). The team total fits (28 ≤ 28) only because these 5.5 free days (0.5 + 2.5 + 2.5) offset the 5.5 days of over-allocation (3.75 + 1.5 + 0.25). The plan does not re-assign work between people. Proposed: you review whether any of the over-allocated items can move to Jun or Esi; that is an assignment decision, and LDG-415 is tied to Aisha by the vendor-API knowledge. Assignments: [CONFIRM: assignment changes].
- LDG-433 Audit log export (Esi) is estimated at "8 points". There is no velocity history for points, so it cannot be converted to days: [CONFIRM: points-to-days]. It is not committed.
- LDG-436 Statement email template has no estimate and no assignee, so it is not committed: [CONFIRM: size for LDG-436], [CONFIRM: assignee for LDG-436].
- Meeting hours for Jun and Esi: the plan charges the full 9h each although they are on PTO for part of the sprint. If their meeting load shrinks while on PTO, their net focus would rise: [CONFIRM: whether the 9h meeting load applies in full during PTO]. Not verified.
- Not verified: the sprint dates, holiday dates and PTO ranges were taken as supplied; I did not check them against the HR calendar.

## Handoff
To: tpm/program-status-review · Carries: LDG-402, LDG-388, LDG-410, LDG-415, LDG-421, LDG-430 (committed); [CONFIRM: US-n / MS-n for these items] · Open: [CONFIRM: LDG-388 re-estimate]; [CONFIRM: assignment changes]; [CONFIRM: US-n / MS-n for these items]; [CONFIRM: points-to-days]; [CONFIRM: size for LDG-436]; [CONFIRM: assignee for LDG-436]; [CONFIRM: whether the 9h meeting load applies in full during PTO]

## Import target
Confluence — the sprint planning note.
Also: the committed items move into the Jira sprint, by hand.
