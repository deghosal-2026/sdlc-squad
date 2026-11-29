# Survey instrument: Reminders feature rating among active paid account admins

Kit 0.1.3 · Skill pmt/survey-design · Schema none

Owner of the analysis: Grace Tan · Fielding: 2026-12-07 to 2026-12-14 · Reviewer: [CONFIRM: reviewer; Kasia (data team) has not been asked yet]

## Objective

How do account admins on active paid plans rate the Reminders feature they have used?

This instrument carries one objective. Your draft carried three (Reminders rating, why people churn, dark mode). The other two are raised as Q-1 and Q-2 as separate surveys. A rating survey measures how satisfied respondents say they are; it cannot prove customers "love" the feature, so the wording below is neutral and the analysis plan reports counts, not a conclusion chosen in advance.

## Audience and sampling

- Who: the 410 account admins on active paid plans, from the billing export dated 2026-11-24.
- Reached how: one email to all 410 from the product account on 2026-12-07, one reminder after 5 days (2026-12-12), survey closes 2026-12-14.
- Expected n: about 60 responses (your guess from last year's NPS). Arithmetic: 60 / 410 = about 14.6% response. Not verified against any response data.
- Sampling biases and what offsets each:

| Bias | What it means here | Offset |
|---|---|---|
| Self-selection | The admins who answer an email survey are already an unrepresentative slice of the 410; at an expected 60 of 410, most do not answer. | The one reminder email; the analysis plan reports the response rate next to every result and never describes respondents as all customers. It cannot be fully offset. |
| Survivorship | Only current paid admins are invited, so anyone who churned or downgraded is missing, and their view of Reminders is not in the data. | Not offset by this sample. The read-back states it as a limit. Q-1 asks whether churned users get their own survey. |
| Non-users in the list | The export is of active paid admins, not of Reminders users. [CONFIRM: whether the billing export shows who has used Reminders] | SQ-1 screens non-users out; the count of screened-out respondents is reported. |

## Consent and length

Consent line, placed at the top of the survey:

> This survey asks about the Reminders feature. Your answers are linked to the email address of your admin account. [CONFIRM: data-use policy: what is collected, who sees it, how long it is kept]. Taking part is voluntary.

Estimated completion time: [CONFIRM: timed in pilot]

The line says answers are linked to the admin email because the survey tool tags them that way; it must not say "anonymous". If you want responses de-linked from the email before analysis, see Q-3.

## Questions

Order is the order of this table. Screener first, then objective questions, then the segmenting questions last.

| ID | Type | Wording | Options / endpoints | Bias check | Maps to objective |
|---|---|---|---|---|---|
| SQ-1 | single-select (screener) | Proposed: "Have you used the Reminders feature in Ledgerline?" | Yes / No / Not sure. Only "Yes" continues; anyone else goes to the thank-you page. | Neutral. Added because the objective names Reminders users and the draft had no screener. | Admits only the target group |
| SQ-2 | rating scale | Proposed (replaces "How much do you love our new Reminders feature?"): "Overall, how satisfied are you with the Reminders feature?" | 1 = Very dissatisfied, 5 = Very satisfied | The original was leading ("love") and assumed the respondent loves it. Reworded to a neutral satisfaction scale. | Core rating |
| SQ-3 | rating scale | Proposed (replaces the first half of "Reminders are fast and easy to set up. Agree / disagree?"): "Reminders were easy to set up." | 1 = Strongly disagree, 5 = Strongly agree | The original was double-barrelled ("fast and easy" answers neither) and a bare agree/disagree has no endpoints. Split into SQ-3 and SQ-4. | Core rating |
| SQ-4 | rating scale | Proposed (second half of the same draft question): "Reminders were quick to set up." | 1 = Strongly disagree, 5 = Strongly agree | Same split as SQ-3. "Quick" is the respondent's own judgement; no time figure is implied. | Core rating |
| SQ-5 | single-select | "In the last 6 months, how many times did you chase a late invoice by hand?" | Proposed bands: 0 / 1 to 2 / 3 to 5 / 6 to 10 / 11 or more. [CONFIRM: bands] | Recall-bias risk: the question covers a 6-month window and respondents misremember counts over that long. Wording otherwise neutral. | Current workaround for late invoices |
| SQ-6 | open text | Proposed: "What, if anything, would you change about Reminders?" | Free text, optional | Neutral and not leading; "if anything" allows no change. Added so the instrument has one open end tied to the objective. | Reasons behind the ratings |
| SQ-7 | single-select (segmenting question) | "Company size" | Dropdown. [CONFIRM: size bands, or take company size from the billing export instead of asking; see Q-4] | Segmenting question, not a screener. Moved from the start (your draft) to the end, so respondents are not primed before the main questions. | Cut for the analysis plan |
| SQ-8 | single-select (segmenting question) | "Your role" | [CONFIRM: role options; all invitees are account admins, so see Q-4] | Segmenting question, not a screener. Moved to the end for the same reason as SQ-7. | Cut for the analysis plan |

Dropped from your draft, with reasons:

- "How likely are you to recommend Ledgerline? 1 to 10": a different objective (loyalty, not Reminders), and the endpoints were not stated. See Q-2.
- "Why did you leave Ledgerline?": every invitee is an active paid admin, so the question assumes something false about them (a loaded assumption). It belongs in a survey of churned users. See Q-1.

## Pilot

Field to a small group first: pilot size [CONFIRM: pilot size]; pilot date [CONFIRM: date], before 2026-12-07. Check completion time, confusing wording (especially SQ-5 bands and the SQ-1 screener) and drop-off points. Revise before the full send. Whether pilot respondents come out of the 410 is a choice for you; if they do, they are excluded from the invited count only if you say so.

## Analysis plan

Written before fielding, owner Grace Tan.

1. Report the response table first: invited, responded, response rate, and the number screened out at SQ-1.
2. For each of SQ-2 to SQ-5, report n and the distribution as counts. No percentage is reported without its n beside it.
3. Cuts: SQ-2 to SQ-4 by SQ-7 (company size) and by SQ-8 (role), as counts. A segment with very few respondents is shown as counts and is not described as a trend.
4. SQ-6 open text: quote verbatim with counts for repeated answers; do not paraphrase into a conclusion.
5. Missing data: a skipped question is counted as "no answer" for that question and the n shows it. Nothing is imputed. Partial completes are kept for the questions they answered.
6. Margin of error: this plan does not state "accurate to plus or minus 5%", and it should not. A margin of error assumes a random sample. Here the respondents chose themselves (an expected 60 of 410), so a margin would claim precision the sample does not have. No margin or significance is stated unless you supply population size and a sampling method that supports one. See Q-5.
7. What can be said in the sales deck: "N of M respondents who had used Reminders rated it 4 or 5", with the response rate and the sampling caveat beside it. It cannot be said that the result applies to all customers.

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Your draft also wanted to learn why people churn. That needs churned users, who are not in the 410 active admins. Should this be a separate survey, and who would be invited? | — | — |
| Q-2 | Your draft also asked about dark mode and an NPS-style recommend question. Each is a separate objective. Run them as separate surveys, or drop them? | — | — |
| Q-3 | Answers will come tagged with the admin email. Do you want the email removed or replaced with a pseudonym (P-1 to P-n) before analysis and before anyone else sees the data? | — | — |
| Q-4 | Is company size already in the billing export, and is the role of every invitee "account admin"? If yes, SQ-7 and SQ-8 may not need to be asked. | — | — |
| Q-5 | You asked for "accurate to plus or minus 5%". The plan declines that (see Analysis plan, step 6). Do you accept that, or can you supply a sampling method that supports a margin? | — | — |
| Q-6 | Legal said something about keeping survey data and you do not have the policy. What is the retention period and who may see responses? This fills the consent line. | — | — |
| Q-7 | The results will carry the admin email and open-ended answers. Please remove names, emails, account IDs and hostnames before pasting results into any read-back run. | — | — |

Owners and needed-by dates: [CONFIRM]

## Handoff

- To: pmt/survey-design, read-back run, with the responses export · Carries: SQ-1, SQ-2, SQ-3, SQ-4, SQ-5, SQ-6, SQ-7, SQ-8 · Open: [CONFIRM: data-use policy: what is collected, who sees it, how long it is kept]; [CONFIRM: reviewer; Kasia (data team) has not been asked yet]; [CONFIRM: whether the billing export shows who has used Reminders]; [CONFIRM: bands] (SQ-5); [CONFIRM: size bands, or take company size from the billing export instead of asking] (SQ-7); [CONFIRM: role options] (SQ-8); [CONFIRM: pilot size]; [CONFIRM: date] (pilot); [CONFIRM: timed in pilot]; [CONFIRM] (Open questions owners and needed-by dates)

## Import target

Confluence — the research page for this initiative.
Also (instrument run): the instrument's question table is paste-ready for the survey tool.
