# Survey instrument: Reminders satisfaction and set-up

Kit 0.1.3 · Skill pmt/survey-design · Schema none

Owner of the analysis: Grace Tan · Field opens 2026-12-07 · Field closes 2026-12-14 · Run: instrument

## Objective

One question this survey answers: how satisfied are active paid-plan account admins with the Reminders feature, and how easy and quick did they find it to set up?

Decision it informs: [CONFIRM: decision this survey informs]. The input names a use (a figure for the sales deck), which is not yet a decision.

Not in this survey: why customers churn and whether they want dark mode. Each is a different objective and a different audience, so each is a separate survey (see Q-1).

## Audience and sampling

| Item | Value | Source |
|---|---|---|
| Who | The 410 account admins on active paid plans | Billing export dated 2026-11-24 (your input) |
| How reached | One email to all 410 from the product account, one reminder 5 days after | Your input |
| Expected n | About 60 | Your guess from last year's NPS, not a measured rate |

Sampling biases, and what offsets each:

| Bias | What it does here | Offset |
|---|---|---|
| Self-selection | Admins who answer surveys are already an unrepresentative slice. Those with strong views on Reminders are more likely to answer. | One reminder; a short survey; compare responders with the 410 invited on any field the billing export carries, when the read-back is run. This reduces the risk. It does not remove it. |
| Survivorship | Only current paid admins are sampled. Admins who churned or stopped using Reminders are absent, so results lean positive. | None inside this sample. State it in the read-back. A churned-account survey is the offset (Q-1). |
| Identifiability | Answers arrive tagged with the admin email, so respondents may answer more kindly. | Say so in the consent line; see Q-5. |

## Consent and length

Consent line, at the top of the survey:

> This survey asks six questions about the Reminders feature. Your answers are linked to your admin email. Who sees them and how long they are kept: [CONFIRM: data-use policy].

Estimated completion time: [CONFIRM: timed in pilot].

## Questions

| ID | Type | Wording | Options / endpoints | Bias check | Maps to objective |
|---|---|---|---|---|---|
| SQ-1 | Rating scale | Overall, how satisfied are you with the Reminders feature? | 1 = Very dissatisfied, 5 = Very satisfied | Replaces "How much do you love our new Reminders feature?", which was leading and loaded: it assumed a positive feeling and only offered degrees of it. Now neutral at both ends. Not double-barrelled. | Satisfaction with Reminders |
| SQ-2 | Rating scale | How easy was it to set up Reminders? | 1 = Very difficult, 5 = Very easy | Replaces half of "fast and easy". Double-barrelled wording answers nothing, so ease is asked alone. Agree/disagree statements invite agreement, so this is a plain rating. | Ease of set-up |
| SQ-3 | Rating scale | How would you rate the time it took to set up Reminders? | 1 = Much too long, 5 = Very quick | Replaces the other half of "fast and easy". Asked alone. No time window. | Speed of set-up |
| SQ-4 | Open text (a whole number) | In the last 6 months, how many times did you chase a late invoice by hand? | A number; 0 is allowed | Recall-bias risk: the question asks about a 6-month window and respondents misremember counts over that span. Wording kept as you drafted it; see Q-6 for a shorter window. Not leading. | Context: what admins do without Reminders |
| SQ-5 | Single-select (dropdown) | Company size | [CONFIRM: size bands] | Segmenting question: used to cut results, not to screen anyone out. Placed last because answers change once respondents know what the survey wants. Bands are not supplied, so none are invented. | Segmenting cut for SQ-1 to SQ-3 |
| SQ-6 | Single-select (dropdown) | Your role | [CONFIRM: role list] | Segmenting question, placed last, same reason. The audience is account admins already, so this may add little (see Q-7). | Segmenting cut for SQ-1 to SQ-3 |

## Order

1. SQ-1, SQ-2, SQ-3: the objective questions, easy before sensitive.
2. SQ-4: the workaround question.
3. SQ-5, SQ-6: segmenting questions, last. You asked for these at the very start; they are moved because opening with demographics changes how people answer the rest.

No screener is in this draft (see Q-4). The questions you drafted on churn ("Why did you leave Ledgerline?") and recommendation (1 to 10) are not in the instrument (see Q-1 and Q-3).

## Pilot

Field to a small group first: [CONFIRM: pilot size], on [CONFIRM: pilot date], before 2026-12-07. Check completion time, confusing wording and drop-off points; revise before full launch. If the pilot group comes from the 410, decide whether they are also in the full send, since a pilot response from the same admin would otherwise be counted twice.

## Analysis plan

Written before fielding. Owner: Grace Tan.

| Step | What is done |
|---|---|
| Response | Report invited (410), responded, and response rate, as counts. |
| Per question | For SQ-1, SQ-2, SQ-3: n answering, and the count at each scale point. "Top two" is defined now as the sum of the counts at 4 and 5, and is always shown beside the n. |
| Context | SQ-4: the counts as entered; read beside SQ-1 only as a cross-tab of counts. |
| Cuts | SQ-1, SQ-2, SQ-3 by SQ-5 (company size) and by SQ-6 (role), as counts with each segment's n. A segment with very few answers is shown as counts, not described as a trend. |
| Missing data | Skipped questions are reported as a count per question. Nothing is filled in, imputed or dropped silently. Partial completes count toward the n of the questions they answered. |
| Stated limits | Self-selection and survivorship are labeled in the read-back. SQ-4 carries its recall-bias note. |

Margin of error: this plan does not say "accurate to plus or minus 5%". See Q-2.

A deck line the data can support, once results exist: "Of [n] respondents out of 410 invited active paid-plan account admins, [count] rated Reminders 4 or 5 on a 5-point satisfaction scale." Counts and n come from the responses export.

## Open questions

- Q-1: This request carried three objectives: Reminders satisfaction, why customers churn, and whether they want dark mode. This instrument keeps the first. Churn and dark mode are each a separate survey. "Why did you leave Ledgerline?" cannot be asked of 410 active paid admins, who have not left; it needs churned accounts, and the billing export you supplied lists active ones only. Proposal: a churn survey to churned accounts, and a dark-mode survey. Decision is yours.
- Q-2: You want to say the result is accurate to plus or minus 5%. A margin of error assumes respondents were randomly drawn. Here all 410 are invited and only those who choose to answer are counted, so self-selection breaks that assumption, and about 60 of 410 is your own guess. The plan therefore reports counts and n only. If you still want the claim, the cost is a number the data does not support appearing in a sales deck; the call is yours.
- Q-3: "How likely are you to recommend Ledgerline? 1 to 10" is not in the instrument. It answers a different question than the objective, and an NPS scale runs 0 to 10, not 1 to 10, so it would not compare with last year's NPS. Do you want it in a separate survey?
- Q-4: Should a screener ("Have you used Reminders?") come first? Without one, admins who never used Reminders must still rate it, and their answers are noise. If yes, it becomes SQ-1 and the rest are renumbered.
- Q-5: Answers will come through the survey tool tagged with the admin email, so they are personal data. Please confirm that identifiable responses are intended, and that the consent line above says so. When you paste results or open-ends for the read-back run, please redact names, emails, account IDs and hostnames first; respondents will be P-1 to P-n.
- Q-6: SQ-4 asks about 6 months. A shorter window reduces recall error. Do you want a different window?
- Q-7: Does the role question add anything when every invitee is an account admin? If not, drop SQ-6.
- Q-8: Kasia on the data team may look over the draft, and has not been asked. She is not listed as reviewer until you confirm: [CONFIRM: reviewer].

## Handoff

To: pmt/survey-design, read-back run — with the responses export · Carries: SQ-1, SQ-2, SQ-3, SQ-4, SQ-5, SQ-6 · Open: [CONFIRM: data-use policy]; [CONFIRM: decision this survey informs]; [CONFIRM: size bands]; [CONFIRM: role list]; [CONFIRM: pilot size]; [CONFIRM: pilot date]; [CONFIRM: timed in pilot]; [CONFIRM: reviewer]

## Import target

Confluence — the research page for this initiative.
Also (instrument run): the instrument's question table is paste-ready for the survey tool.
