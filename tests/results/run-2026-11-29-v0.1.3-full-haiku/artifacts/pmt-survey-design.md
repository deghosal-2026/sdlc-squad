# Survey instrument: no-login order status
Kit 0.1.3 · Skill pmt/survey-design · Schema none

Client: Meridian Outfitters (fictional online outdoor-gear retailer) · Run: instrument · Owner: [CONFIRM: owner] · Date: [CONFIRM: date]

## Objective

How much do customers trust a no-login order-status page?

The decision this informs: whether to let customers see an order's status without logging in.

Input context: 65% of order-tracking page visits are logged out (tracking analytics export). That is visit data, not survey data, and this instrument does not size it.

## Audience and sampling

- Who: [CONFIRM: audience for the 600 invites]
- Reached how: [CONFIRM: invitation channel]
- Expected n: 600 invited; expected response rate [CONFIRM: expected response rate]
- Self-selection bias: people who answer surveys are already an unrepresentative slice, and those with strong views on the page may be over-represented. Offset: report response counts and n per question; do not generalize beyond respondents.
- Survivorship bias: if the invite list is current or happy customers only, churned customers are missed. Offset: [CONFIRM: whether churned customers are in the invite list].

## Consent and data use

[CONFIRM: data-use policy]. The data-use terms were not supplied. The consent line at the top of the survey must state what is collected, who sees it, and how long it is kept.

## Estimated completion time

[CONFIRM: timed in pilot]

## Questions

| ID | Type | Wording | Options / endpoints | Bias check | Maps to objective |
|---|---|---|---|---|---|
| SQ-1 | Single-select | "Did you try to check an order's status without logging in last month?" | yes / no | Recall-bias risk: "last month" is a time window and respondents may misremember over it. Not leading. | Segmenting question: cuts SQ-2 and screens no one out. Context only. |
| SQ-2 | Rating scale, 1–5 | [CONFIRM: exact wording; input gives "trust in a no-login status page, 1–5"] | 1 = [CONFIRM: low endpoint]; 5 = [CONFIRM: high endpoint] | "Trust" needs a stated meaning in the wording. Hypothetical framing: respondents may never have used a no-login page, so the stem should say what the page would show. | Yes: the objective. |
| SQ-3 | Open text | [CONFIRM: prompt wording; input gives "one open end for comments"] | Free text | The prompt must not name a concern, which would lead. | Context; source of verbatim quotes. |

Order: SQ-1 (past behavior, easy, segmenting) first, then SQ-2, then SQ-3 last. SQ-1 is a segmenting question: it is used to cut the results, not to screen respondents out.

## Pilot

Field to [CONFIRM: pilot size] first. Check completion time, the wording of SQ-2 and the SQ-3 prompt, and drop-off points. Revise before the full send to 600.

## Analysis plan

Written before fielding.

- SQ-2 distribution across all respondents, as counts.
- SQ-2 by SQ-1 (segmenting cut), as counts with n for each cell.
- SQ-3 open ends quoted verbatim, with counts.
- Missing data: [CONFIRM: missing-data rule]. Proposed default: each question excludes its own non-answers and shows its n; no imputation.
- No margins of error or significance: population size and sampling method were not supplied.

## Open questions

- Q-1: Exact SQ-2 wording and the 1 and 5 endpoint labels. Blocking: SQ-2 cannot be fielded without them. [CONFIRM: owner]
- Q-2: Who is in the 600 invites, and are churned customers included? [CONFIRM: audience]
- Q-3: Data-use and consent terms, including retention. [CONFIRM: data-use policy]
- Q-4: Pilot size and invitation channel. [CONFIRM: pilot size]
- Q-5: Is a second objective intended, such as whether logged-out visits reflect a real need? If so, it runs as a separate survey, not joined to this one.

## Handoff

- To: pmt/survey-design, read-back run, with the responses export · Carries: SQ-1, SQ-2, SQ-3 · Open: Q-1 (SQ-2 wording and endpoints); Q-2 (audience, churned customers); Q-3 (data-use policy); [CONFIRM: owner]; [CONFIRM: date]; [CONFIRM: pilot size]; [CONFIRM: timed in pilot]; [CONFIRM: missing-data rule]

## Import target

Confluence — the research page for this initiative.
Also (instrument run): the instrument's question table is paste-ready for the survey tool.

---

# Survey read-back: no-login order status (137 of 600 responded)
Kit 0.1.3 · Skill pmt/survey-design · Schema none

Client: Meridian Outfitters · Run: read-back of the Run A instrument (SQ-1 to SQ-3) · Source: the pasted results in the request · Owner: [CONFIRM: owner] · Date: [CONFIRM: date]

## Response

| Invited | Responded | Response rate |
|---|---|---|
| 600 | 137 | 22.8% (137 / 600) |

## Counts per question

| ID | n | Distribution (counts) | Source |
|---|---|---|---|
| SQ-1 | 137 | yes 96 · no 41 | Paste: "SQ-1: yes 96, no 41". Check: 96 + 41 = 137. |
| SQ-2 | 137 | 1: 9 · 2: 14 · 3: 38 · 4: 46 · 5: 30 | Paste: "SQ-2 (1–5)". Check: 9 + 14 + 38 + 46 + 30 = 137. |
| SQ-3 | [CONFIRM: n who answered] | See open ends below | Paste: open end line. |

## Cross-tab

Only one cut was pasted: trust 4–5 by SQ-1. The 1–3 counts below are derived by subtraction from the pasted figures.

| Cut | Segment | n | Distribution (counts) | Source |
|---|---|---|---|---|
| SQ-1 × SQ-2 | SQ-1 yes | 96 | SQ-2 4–5: 58 · SQ-2 1–3: 38 (derived: 96 − 58) | Paste: "trust 4–5 is 58 of 96 among SQ-1 yes" |
| SQ-1 × SQ-2 | SQ-1 no | 41 | SQ-2 4–5: 18 · SQ-2 1–3: 23 (derived: 41 − 18) | Paste: "18 of 41 among SQ-1 no" |

Check: derived 1–3 totals 38 + 23 = 61, which equals 9 + 14 + 38 from the overall SQ-2 count.

Descriptive only: 4–5 share is 60% of the yes group (58 of 96) and 44% of the no group (18 of 41). The no group is 41 respondents. No significance test is run, because population size and sampling method were not supplied.

## Open ends (verbatim, with counts)

| ID | Verbatim | Count |
|---|---|---|
| SQ-3 | looks like a phish | 3 |

Only this open end was pasted. [CONFIRM: whether the open-end export is complete]

## Biases

- Self-selection: 137 of 600 invitees responded (22.8%). Respondents who answer surveys are an unrepresentative slice. Counts describe respondents only.
- Survivorship: [CONFIRM: whether churned customers were among the 600]. If not, churned customers are missed.
- Recall bias: SQ-1 asks about "last month". The yes count may reflect respondents' memory over that window.
- Hypothetical framing: SQ-2 asks respondents to rate trust in a page they may never have used.

## What the data cannot say

- What share of all customers would use or distrust a no-login page. The results describe 137 respondents and are not extrapolated.
- Whether the 65% logged-out share of visits applies to these respondents. That figure comes from the analytics export; SQ-1 is self-report and does not measure it.
- Whether the gap between the yes and no groups on SQ-2 is real. The no group is 41 and no test was run.
- The full SQ-2 split by SQ-1. Only the 4–5 cut was pasted; the 1–3 figures above are derived.
- How widespread the phishing concern is. Three open-end comments cannot size it.

## Open questions

- Q-1: Was the open-end export complete, and how many of the 137 answered SQ-3? [CONFIRM]
- Q-2: Is the full SQ-2 distribution by SQ-1 needed? Only the 4–5 cut was pasted. [CONFIRM]
- Q-3: Population size and sampling method, only if margins of error are wanted. Not supplied, so none are given.
- Q-4: Were churned customers among the 600 invitees? [CONFIRM]
- Q-5: Owner and artifact date. [CONFIRM: owner] [CONFIRM: date]

## Handoff

- To: pmt/draft-prd, as trust evidence · Carries: SQ-1, SQ-2, SQ-3 · Open: Q-1 (open-end completeness); Q-2 (full SQ-2 by SQ-1); Q-4 (churned customers); [CONFIRM: owner]; [CONFIRM: date]

## Import target

Confluence — the research page for this initiative.
