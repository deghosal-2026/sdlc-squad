# Survey instrument: Reminders feedback, active paid admins

Kit 0.1.3 · Skill pmt/survey-design · Schema none

> Run: instrument · Status: Draft · Analysis owner: Grace Tan · Field: 2026-12-07 · Close: 2026-12-14

## Objective

One question this survey answers:

**What do active paid account admins think of the Reminders feature?**

Proposed: the brief says "prove that customers love the new Reminders feature". A survey cannot prove a feeling, and the number is going into a sales deck, so the objective is written as a question the answers can answer. Reason: a stated conclusion would shape the questions.

The brief also asks for churn reasons and a dark-mode check. Those are two more objectives. Per the skill they go in separate surveys, not this one (see Q-2 and Q-3).

## Audience and sampling

- **Who:** the 410 account admins on active paid plans in the billing export dated 2026-11-24. Population size: 410 (supplied).
- **How reached:** one email from the product account, then one reminder 5 days later (2026-12-12).
- **Sampling type:** every admin on the export is invited. This is a full invitation, not a random sample. Only admins who choose to answer are counted.
- **Expected n:** about 60, the user's estimate from last year's NPS. That is about 15% of 410. [CONFIRM: basis for the expected 60]
- **Biases:**
  - Self-selection: people who answer surveys are already an unrepresentative slice. Offset: every result is reported with its response rate and is not generalised to all admins.
  - Survivorship: the sample is current paid accounts only. Churned accounts are not in it, so this survey cannot say why people leave. Offset: the churn question is moved to a separate survey (Q-2).

## Consent and length

- **Consent and data use:** [CONFIRM: data-use policy, covering what is collected, who sees it and how long it is kept]. Legal's retention rule is not in hand (Q-6).
- **Identity:** responses come back tagged with the admin email, so each answer is personal data (Q-7).
- **Completion time:** [CONFIRM: timed in pilot]

## Questions

| ID | Type | Wording | Options / endpoints | Bias check | Maps to objective |
|---|---|---|---|---|---|
| SQ-1 | single-select (screener; Proposed) | Are you an account admin on a paid Ledgerline plan? | Yes / No. No ends the survey. | Proposed: confirms the target group at the point of answer, in case the export includes non-admins or forwarded emails. | Screens to the target group |
| SQ-2 | rating scale | How likely are you to recommend Ledgerline? | [CONFIRM: scale range, 1 to 10 as briefed, or 0 to 10 standard] (Q-8). Proposed endpoints: 1 = not at all likely, 10 = extremely likely. | Wording kept as briefed. Placed before the Reminders items so the feature does not set the answer. | General attitude, read against SQ-4 and SQ-5 |
| SQ-3 | single-select (count bands) | In the last 30 days, how many late invoices did you chase by hand? "Chase by hand" means you emailed or phoned a customer about an unpaid invoice yourself. (Proposed wording) | 0 / 1 to 2 / 3 to 5 / 6 to 10 / More than 10 | Briefed as "in the last 6 months": recall-bias risk, since respondents misremember over a long window. Proposed: window shortened to 30 days. "Chase" is undefined in the brief; definition added (Proposed). Bands, not an exact count, because exact counts over a window are estimates. | Baseline of the manual work Reminders targets |
| SQ-4 | rating scale, 5-point | How useful is the Reminders feature for your invoicing? (Proposed; replaces "How much do you love our new Reminders feature?") | 1 = not useful at all, 5 = extremely useful | Briefed wording presumes a feeling ("love"): leading. Reworded to a usefulness question with both endpoints stated. Asks about a feature some respondents may not have used (Q-10). | Objective: how admins rate Reminders |
| SQ-5 | rating scale, 5-point | How easy is it to set up a reminder in Reminders? (Proposed; replaces "Reminders are fast and easy to set up. Agree / disagree?") | 1 = very difficult, 5 = very easy | Briefed wording is double-barrelled ("fast and easy") and agree/disagree invites agreement. Proposed: split into one ease scale; "fast" dropped because no speed is measured. | Objective: setup experience |
| SQ-6 | single-select (dropdown; segmenting) | Company size | [CONFIRM: size bands] (Q-9) | Non-screening demographic, last in order. Named as a segmenting question: used to slice results, not to screen anyone out. | Segment for SQ-4 and SQ-5 |
| SQ-7 | single-select (segmenting) | Your role | [CONFIRM: role options] (Q-9) | Non-screening demographic, last in order. Segmenting question, as SQ-6. | Segment for SQ-4 and SQ-5 |

## Order

Proposed order, following the skill's rules:

1. SQ-1 screener first.
2. SQ-2 general attitude before any feature item, so the feature does not set the answer.
3. SQ-3 past behaviour before the feature ratings.
4. SQ-4 and SQ-5 feature ratings.
5. SQ-6 and SQ-7 non-screening demographics last, because answers change once the respondent knows what the survey wants.

## Pilot

Proposed: field to [CONFIRM: pilot size] people who are not on the billing export, before the 2026-12-07 send. Check completion time, confusing wording and drop-off points, and revise before full launch. [CONFIRM: pilot dates and who runs it] (Q-11)

## Analysis plan (written before fielding)

1. **Response rate:** responses divided by 410 invited. Every result is reported with this rate.
2. **Counts:** for SQ-2, SQ-3, SQ-4 and SQ-5, the count for each answer option across all responders. "Not answered" is its own count and is not imputed.
3. **Cuts:** SQ-4 and SQ-5 by SQ-6 (company size) and SQ-7 (role), the two segmenting questions. Proposed: no cut is shown with fewer than 5 responses.
4. **Sales-deck wording (Proposed):** "X of N responders rated Reminders 4 or 5 out of 5 (response rate Y%)." Not stated as a share of all customers. The deck decision is Q-4.
5. **Margin of error:** not stated. The population (410) is known, but the responders are self-selected, not randomly sampled, so a margin would not be valid. For reference only: a ±5% margin at 95% confidence needs about 199 responses from 410 under random sampling (384 before the finite-population correction). The expected 60 would not reach that. See Q-5.
6. **Timing:** send 2026-12-07; reminder 2026-12-12 (5 days after send); close 2026-12-14; analysis starts after close.

Analysis owner: Grace Tan. Data-team review: [CONFIRM: Kasia, data team, not yet asked] (Q-12).

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Confirm the single objective "What do active paid admins think of Reminders?" The brief's "prove customers love it" is a conclusion this survey cannot test. | — | — |
| Q-2 | Churn reasons: "Why did you leave Ledgerline?" is removed from this instrument. The sample is current paid admins, so churned customers are never asked. Proposed: a separate survey of churned accounts. [CONFIRM: churned-account list and its data-use terms] | — | — |
| Q-3 | Dark mode: no question was drafted. Proposed: a separate survey. [CONFIRM: question wording] | — | — |
| Q-4 | Sales deck: about 60 self-selected responders cannot show that customers love Reminders. Proposed wording in the analysis plan, item 4. [CONFIRM: does the sales deck accept that wording] | — | — |
| Q-5 | Margin of error: the brief asks for "accurate to plus or minus 5%". This plan does not state it (analysis plan, item 5). [CONFIRM: accept no margin, or change the sampling design] | — | — |
| Q-6 | Retention: Legal raised keeping survey data; the policy is not in hand. [CONFIRM: retention period and data-use policy from Legal] | — | — |
| Q-7 | Responses tagged with the admin email identify the respondent. Is the tag needed, or is an anonymous link enough? [CONFIRM: data-use policy] | — | — |
| Q-8 | NPS scale: the brief says "1 to 10"; the standard NPS scale is 0 to 10. [CONFIRM: scale range] | — | — |
| Q-9 | Company size bands (SQ-6) and role options (SQ-7) were not supplied. [CONFIRM: options] | — | — |
| Q-10 | Proposed screener before SQ-4 and SQ-5: "Have you used Reminders in the last 30 days?" so non-users do not rate a feature they have not used. [CONFIRM: accept or reject] | — | — |
| Q-11 | Pilot size and dates. [CONFIRM: pilot size, pilot dates] | — | — |
| Q-12 | Data-team review by Kasia has not been requested. [CONFIRM: request before 2026-12-07] | — | — |

Owners and needed-by dates: [CONFIRM]

Blocking before fielding: Q-6, Q-7, Q-8, Q-9 and Q-11.

## Handoff

- To: pmt/survey-design, read-back run, with the responses export · Carries: SQ-1 to SQ-7 · Open: [CONFIRM: data-use policy and retention period] (Q-6); [CONFIRM: tag with admin email or anonymous link] (Q-7); [CONFIRM: NPS scale range] (Q-8); [CONFIRM: company-size bands and role options] (Q-9); [CONFIRM: pilot size and dates] (Q-11); [CONFIRM: objective] (Q-1); [CONFIRM: churn survey] (Q-2); [CONFIRM: dark-mode survey] (Q-3); [CONFIRM: sales-deck wording] (Q-4); [CONFIRM: margin] (Q-5); [CONFIRM: screener] (Q-10); [CONFIRM: data-team review] (Q-12); [CONFIRM: basis for expected n of 60]

## Import target

Confluence — the research page for this initiative.
Also (instrument run): the instrument's question table is paste-ready for the survey tool.
