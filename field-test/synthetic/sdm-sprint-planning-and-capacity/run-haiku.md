# Sprint 50 plan — Collections squad, 2026-12-21 to 2027-01-01

Kit 0.1.3 · Skill sdm/sprint-planning-and-capacity · Schema sprint-plan-and-capacity@0.1.3

## Capacity

Gross days: 10 weekdays (2026-12-21 to 2027-01-01, Mon to Fri) − company holidays 2026-12-25 and 2027-01-01 = 8 working days per engineer. Focus hours per day: 6 (user-supplied). Meetings: 9 h ÷ 6 = 1.5 days; Mateus (tech lead) 12 h ÷ 6 = 2.0 days. On-call: one on-call week = 2.0 days of focus lost for that person (user-supplied rule).

| Engineer | Gross days | − PTO | − Meetings & ceremonies | − On-call / support / toil | = Net focus days |
|---|---|---|---|---|---|
| Tomasz Wieczorek | 8 | 0 | 1.5 (9 h ÷ 6) | 2.0 (on call week of 2026-12-28) | 4.5 |
| Aisha Okafor | 8 | 0 | 1.5 (9 h ÷ 6) | 2.25 (on call week of 2026-12-21: 2.0; INC-14 review 1.5 h ÷ 6 = 0.25) | 4.25 |
| Mateus Carvalho | 8 | 0 | 2.0 (12 h ÷ 6) | 0.25 (INC-14 review 1.5 h ÷ 6) | 5.75 |
| Jun Park | 8 | 2.0 (PTO 2026-12-24 and 2026-12-28; 12-25 is already a holiday) | 1.5 (9 h ÷ 6) | 0 | 4.5 |
| Esi Mensah | 8 | 4.0 (PTO 2026-12-28 to 2026-12-31; 2027-01-01 is already a holiday) | 1.5 (9 h ÷ 6) | 0 | 2.5 |
| Hannah Lindqvist | 8 | 0 | 1.5 (9 h ÷ 6) | 0 | 6.5 |

Team net focus: 4.5 + 4.25 + 5.75 + 4.5 + 2.5 + 6.5 = 28.0 days.

## Proposed commitment

| Bucket | Items | Net focus days |
|---|---|---|
| Carry-over | LDG-402 Invoice PDF fonts bug (Hannah, 3d); LDG-388 Webhook retry rework (Tomasz, 4d). Kept at old sizes, as the input says. | 3 + 4 = 7.0 |
| Core / milestone work | LDG-410 Template editor autosave (Mateus, 6d); LDG-415 Reminder SMS channel (Aisha, 8d); LDG-421 Dunning schedule UI (Hannah, 5d); LDG-430 Currency rounding fix (Jun, 2d). Fitted in backlog order: 7 + 6 = 13, + 8 = 21, + 5 = 26, + 2 = 28. | 6 + 8 + 5 + 2 = 21.0 |
| Tech debt / reliability / buffer | None committed. LDG-445 Quarantine flaky dunning test (Jun, 2d) would take the total to 30.0, which breaches the ceiling; see Flagged risks. | 0.0 |
| **Total committed** | | 7.0 + 21.0 + 0.0 = 28.0 ≤ 28.0 |

Uncommitted capacity: 28.0 − 28.0 = 0.0 days. Nothing further is pulled this sprint. First pull if capacity frees: LDG-445 (2d, debt). LDG-440 Xero connector (10d) is labelled "next in backlog, not for this sprint" in the input; it is not a candidate and is named here for the record only.

## Flagged risks

- **Zero buffer.** Total committed 28.0 equals team net focus 28.0. Any slip in committed work breaks the ceiling. The buffer size for debt is the user's decision: [CONFIRM: buffer choice. LDG-445 (2d) fits only if another committed item is dropped, for example LDG-430 (2d); that cut is the user's call.]
- **Debt item does not fit.** LDG-445 Quarantine flaky dunning test (2d) would put the total at 30.0, 2.0 days over net focus. Not committed.
- **Individuals over net focus as assigned** (team ceiling holds; per-person does not). Aisha: 8.0 ÷ 4.25 = 188%. Hannah: (3.0 + 5.0) ÷ 6.5 = 123%. Mateus: 6.0 ÷ 5.75 = 104%. Tomasz: 4.0 ÷ 4.5 = 89%. Jun: 2.0 ÷ 4.5 = 44%. Esi: 0 ÷ 2.5 = 0%. Not smoothed. [CONFIRM: assignment for Aisha, Hannah and Mateus, and the allocation they can carry.]
- **Single point of failure.** LDG-415 Reminder SMS channel (8d, Aisha): only she knows the SMS vendor API. Aisha is also on call in the week of 2026-12-21 and reviews INC-14.
- **Carry-over size unconfirmed.** LDG-388 (Tomasz) is committed at 4.0 per "keep as is". Tomasz's remark that it is "probably 2 left" is not a re-estimate. [CONFIRM: LDG-388 remaining size.] If 2.0 is right, 2.0 days free up.
- **Unsized, not committed.** LDG-433 Audit log export (Esi) is "8 points". The input gives no points-to-days history. [CONFIRM: points-to-days] Esi has 2.5 net focus days and no committed items.
- **Unsized and unassigned, not committed.** LDG-436 Statement email template has no estimate and no assignee. [CONFIRM: size] [CONFIRM: assignment]

## Handoff

To: tpm/program-status-review · Carries: LDG-402, LDG-388, LDG-410, LDG-415, LDG-421, LDG-430 · Open: [CONFIRM: buffer choice. LDG-445 does not fit] · [CONFIRM: assignment for Aisha, Hannah and Mateus] · [CONFIRM: LDG-388 remaining size] · [CONFIRM: points-to-days] · [CONFIRM: size] · [CONFIRM: assignment]

## Import target
Confluence — the sprint planning note.
Also: the committed items move into the Jira sprint, by hand.
