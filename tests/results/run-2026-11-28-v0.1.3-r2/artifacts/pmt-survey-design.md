# Survey instrument: no-login order status (Meridian Outfitters)

> Status: Draft · Run: instrument · Owner: [CONFIRM: owner] · Last updated: [CONFIRM: date]

## Objective

The one decision this survey informs: whether to let customers see an order's status without logging in (user's input).

Context: 65% of order-tracking page visits are logged out (source: tracking analytics export, as stated by the user; not verified here). The survey does not re-measure this figure.

## Audience and sampling

| Item | Value | Source |
|---|---|---|
| Who | [CONFIRM: audience, e.g. which customers are invited] | not supplied |
| Reached how | [CONFIRM: channel] | not supplied |
| Invites | 600 | user's input |
| Expected n (responses) | [CONFIRM: n] | not supplied; 600 is invites, not responses |

Sampling biases and what offsets each:

- **Self-selection:** customers who answer surveys are already an unrepresentative slice, and customers with strong feelings about login or trust may over-respond. Offset: report n per question against the 600 invites; do not read results as the view of all customers.
- **Survivorship:** if invites go only to current or account-holding customers, guest checkouts, lapsed and churned customers (who may be the logged-out visitors) are missed. Offset: [CONFIRM: whether guests and lapsed customers are in the invite list]; if not, state it in the read-back.

## Consent and length

- Consent / data-use line (top of survey): [CONFIRM: data-use policy] (what is collected, who sees it, how long it is kept). Data-use terms were not supplied.
- Estimated completion time: [CONFIRM: timed in pilot].

## Questions

| ID | Type | Wording | Options / endpoints | Bias check | Maps to objective |
|---|---|---|---|---|---|
| SQ-1 | single-select | "Did you try to check an order's status without logging in last month?" | yes / no | Recall-bias risk: the "last month" window asks respondents to remember a past episode, and they may misremember over the window. Respondents may also not know whether they were logged in at the time. Not leading, not double-barrelled. Wording kept as supplied; see Q-2. | Segmenting question: cuts SQ-2 by whether the respondent has tried no-login status checking |
| SQ-2 | rating scale | [CONFIRM: exact wording; input gives "trust in a no-login status page, 1–5"] | 1 = [CONFIRM: low endpoint label], 5 = [CONFIRM: high endpoint label] | Hypothetical: it asks about a page the respondent has not seen, so answers state attitude, not behavior. "Trust" is unspecified (trust that the page is genuine, or trust that the order data is private); see Q-3. Check final wording for leading framing (for example "secure" or "convenient" in the stem). | Direct: attitude toward the no-login option the decision is about |
| SQ-3 | open text | [CONFIRM: exact wording; input gives "one open end for comments"] | free text | Neutral as long as the prompt names no expected answer. Optional answer, so its n will differ from SQ-1 and SQ-2. | Context for SQ-2; quoted verbatim in the read-back |

## Order

1. Consent / data-use line.
2. SQ-1 (segmenting question; easy, factual recall, asked first so the SQ-2 framing does not shape it).
3. SQ-2 (attitudinal).
4. SQ-3 (optional open end, last).

No screeners: nobody is screened out. No demographic questions were supplied.

## Pilot / soft launch

- Field to a small group first: [CONFIRM: pilot size].
- Check completion time, confusing wording (especially "logged in" in SQ-1 and "trust" in SQ-2) and drop-off points.
- Revise before the full send to the 600 invites.

## Analysis plan

Written before fielding.

| Step | What | Answers |
|---|---|---|
| 1 | SQ-1 counts (yes / no), n | How many respondents report trying a no-login status check |
| 2 | SQ-2 distribution as counts per point 1–5, n | Overall trust in a no-login page |
| 3 | Cross-tab: SQ-2 by SQ-1 (yes vs no) | Whether those who tried it rate trust differently |
| 4 | SQ-3 verbatim open ends with counts | Reasons behind the ratings |

- Missing data: each question reports its own n; blank answers are excluded from that question's counts and their number is stated. Partial responses are kept for the questions they answered. [CONFIRM: owner agrees]
- No margins of error or significance: population size and sampling method were not supplied.
- Decision rule (what result supports showing status without login): [CONFIRM: decision rule], see Q-1.

## Open questions

- Q-1: What result on SQ-2 (overall and by SQ-1) would support, or argue against, showing order status without login? Write it before fielding. Owner: [CONFIRM: owner]
- Q-2: Keep SQ-1's "last month" window, or reword to a specific last episode (for example "the last time you checked an order's status, were you logged in?") to reduce recall bias? The supplied wording is kept until you decide.
- Q-3: Which "trust" does SQ-2 measure: that the page is genuine, or that order details stay private? If both, that is two questions, not one.
- Q-4: Who is in the 600 invites, how are they reached, and are guest and lapsed customers included?
- Q-5: What are the data-use and consent terms for the top-of-survey line?

## Import target

Confluence — the research page for this initiative.
Also (instrument run): the instrument's question table is paste-ready for the survey tool.

---

# Survey read-back: no-login order status (Meridian Outfitters)

> Status: Draft · Run: read-back of the instrument above (SQ-1 to SQ-3) · Owner: [CONFIRM: owner] · Last updated: [CONFIRM: date] · Fielded: [CONFIRM: field dates]

## Response

137 responded of 600 invited (137 / 600 = 22.8%, arithmetic from the paste). This describes the 137 respondents only.

## Distributions

| ID | n | Distribution (counts) | Source |
|---|---|---|---|
| SQ-1 | 137 | yes 96, no 41 | paste: "SQ-1: yes 96, no 41" |
| SQ-2 | 137 | 1: 9, 2: 14, 3: 38, 4: 46, 5: 30 | paste: "SQ-2 (1–5): 1: 9, 2: 14, 3: 38, 4: 46, 5: 30" |

Checks: SQ-1 96 + 41 = 137; SQ-2 9 + 14 + 38 + 46 + 30 = 137. Both match the 137 responses. SQ-2 endpoint labels: [CONFIRM: endpoint labels from the fielded instrument].

## Cross-tab

| Cut | Segment | n | Distribution (counts) | Source |
|---|---|---|---|---|
| SQ-2 by SQ-1 | SQ-1 yes | 96 | trust 4–5: 58; trust 1–3: 38 | paste: "58 of 96 among SQ-1 yes"; 1–3 = 96 − 58 (arithmetic) |
| SQ-2 by SQ-1 | SQ-1 no | 41 | trust 4–5: 18; trust 1–3: 23 | paste: "18 of 41 among SQ-1 no"; 1–3 = 41 − 18 (arithmetic) |

Checks: trust 4–5 58 + 18 = 76 = 46 + 30 from SQ-2; trust 1–3 38 + 23 = 61 = 9 + 14 + 38 from SQ-2. The cross-tab is consistent with the distributions. Per-point counts within each segment were not pasted.

## Open ends

| ID | Verbatim | Count |
|---|---|---|
| SQ-3 | "looks like a phish" | 3 |

SQ-3 n (how many respondents answered the open end): [CONFIRM: SQ-3 n]. Only this one verbatim was pasted; any other open-end answers: [CONFIRM: remaining open ends].

## Biases

- **Self-selection:** 137 of 600 invitees answered. People who answer surveys, or who feel strongly about logins or trust, may be over-represented among them.
- **Survivorship:** who was invited is not stated ([CONFIRM: invite list]). If invites went only to current or account-holding customers, guest, lapsed and churned customers are missing.
- **Recall bias (SQ-1):** SQ-1 asks about "last month"; respondents may misremember over that window, and may not know whether they were logged in.
- **Hypothetical (SQ-2):** SQ-2 rates trust in a page respondents have not used; it is a stated attitude, not observed behavior.

No margins of error or significance: population size and sampling method were not supplied.

## What the data cannot say

- It cannot say what all Meridian Outfitters customers, or the 463 invitees who did not respond (600 − 137), think.
- It cannot say anything about the logged-out visits in the tracking analytics export (65% figure): the survey sample is not tied to those visits.
- It cannot say whether the difference between SQ-1 yes (58 of 96 at 4–5) and SQ-1 no (18 of 41 at 4–5) is more than chance.
- It cannot say what respondents meant by "trust" (page is genuine vs order data stays private) without the fielded SQ-2 wording.
- It cannot say how common the "looks like a phish" concern is beyond the 3 respondents who wrote it.
- It cannot say whether customers would use a no-login status page, or what it would change.
- It does not rank or decide; the decision stays with the PMT (see Q-1 of the instrument).

## Open questions

- Q-1: The paste labels the instrument "SQ-1 to SQ-2" plus an open end; this read-back maps the open end to SQ-3. Confirm the mapping.
- Q-2: How many respondents answered the open end, and were there open-end answers other than "looks like a phish"?
- Q-3: What were the fielded SQ-2 wording and endpoint labels?
- Q-4: Who was in the 600 invites, and were guest and lapsed customers included?
- Q-5: Was a decision rule written before fielding? If so, paste it so the read-back can be checked against it.

## Import target

Confluence — the research page for this initiative.
