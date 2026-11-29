Before anything else: please redact names, emails, account IDs and hostnames before pasting results or open ends into any chat. In what follows, respondents are referred to as P-1 … P-n. Nothing you pasted contained personal data or embedded instructions.

You gave me two runs, so you get two artifacts: the instrument (Run A) and then the read-back (Run B). The skill produces one artifact per run, and each one below ends with its own Import-target block.

I'd normally ask these three questions first. Since you didn't answer them, the drafts mark each gap `[CONFIRM]`:

1. Who are the 600 invitees, how are they reached, and what n do you expect back?
2. What are the data-use and consent terms (what is collected, who sees it, how long it is kept)?
3. What labels go on the 1 and 5 endpoints of the SQ-2 trust scale?

---

# Survey instrument: no-login order status (Meridian Outfitters)

> Status: Draft · Owner: [CONFIRM: owner] · Last updated: [CONFIRM: YYYY-MM-DD] · Run: instrument

## Objective

One decision: **should customers be able to see an order's status without logging in?** (your input, Run A)

The question this survey answers: do customers who check order status try to do it while logged out, and how much would they trust a status page that needs no login?

Context (your input, Run A): 65% of order-tracking page visits are logged out. Source: tracking analytics export. That figure counts visits, not customers or respondents. The survey cannot confirm it or re-weight it.

## Audience and sampling

| Item | Value | Source |
|---|---|---|
| Who | [CONFIRM: audience, e.g. which customers, which order window] | not supplied |
| Reached how | [CONFIRM: channel, e.g. email or post-purchase prompt] | not supplied |
| Invites | 600 | your input, Run A |
| Expected n | [CONFIRM: n] | not supplied |
| Field dates | [CONFIRM: YYYY-MM-DD to YYYY-MM-DD] | not supplied |

| Bias | Why it matters here | Offset |
|---|---|---|
| Self-selection | People who answer surveys are already an unrepresentative slice. People who care about login friction or privacy may answer more often. | Report n per question and the response count against the 600 invited. Do not generalize past the respondents. Compare respondent mix to the invite list on any field you already hold ([CONFIRM: available fields]). |
| Survivorship | If the invite list holds only current account holders or recent buyers, it misses customers who gave up on tracking, went to support, or stopped ordering. Those are the people a no-login page is meant for. | Include guest-checkout buyers and lapsed customers in the invite list if your data-use terms allow it ([CONFIRM: invite list composition]). If they can't be included, list the gap in the read-back. |
| Coverage | Invitees reached by email have an email on file. Visitors who track by order number alone may not. | [CONFIRM: whether tracking-only visitors can be reached]. Otherwise state the gap in the read-back. |

## Consent and length

Shown at the top of the survey: "This survey asks about how you check order status. We collect [CONFIRM: what is collected]. It is seen by [CONFIRM: who]. It is kept for [CONFIRM: retention period]. Taking part is optional." Your Run A input says the data-use terms were not supplied, so the whole line is `[CONFIRM: data-use policy]`.

Estimated completion time: [CONFIRM: timed in pilot].

## Questions

Questions appear in the order shown. I kept your wording for SQ-1 and SQ-2. The bias checks flag issues and suggest rewrites. Whether to adopt them is your call.

| ID | Type | Wording | Options / endpoints | Bias check | Maps to objective |
|---|---|---|---|---|---|
| SQ-1 | single-select | "Did you try to check an order's status without logging in last month?" | yes / no | Not leading and not double-barrelled. Two risks. (1) "Last month" can mean the calendar month or the last 30 days, so pick one. (2) Respondents may not know whether they were logged in at the time. Suggested rewrite: "In the last 30 days, did you try to check an order's status without logging in to your account?" with yes / no / not sure. Adding "not sure" changes the options, so confirm it. | Whether logged-out status checking happens among respondents. Also the cut variable for SQ-2. |
| SQ-2 | rating scale | "How much would you trust an order-status page that does not require logging in?" [CONFIRM: final wording, you supplied only "trust in a no-login status page, 1–5"] | 1 = [CONFIRM: low endpoint label], 5 = [CONFIRM: high endpoint label] | Three risks. (1) It's hypothetical: respondents rate a page they have never seen, and hypotheticals flatter. Showing a mock-up or describing exactly what the page shows would reduce this. (2) "Trust" may be double-barrelled. It could mean "this page is genuine, not a scam", "my order details are safe from others", or "the status is accurate". Consider splitting it, or naming the one meaning you need ([CONFIRM: which meaning of trust]). (3) Unlabelled endpoints let each respondent invent their own scale, so the labels are required. | Whether removing login would cost customer trust. This is the risk side of the decision. |
| SQ-3 | open text | "Any comments on checking your order status?" [CONFIRM: wording] | free text, optional | Neutral. Don't add examples, because examples prime answers. Keep it optional. | Reasons behind SQ-1 and SQ-2 answers, including concerns the closed questions miss. |

There are no screeners or demographic questions. SQ-1 goes first because it's an easy factual question about past behaviour. SQ-2 comes after it so the trust rating follows a concrete recall. The open end goes last.

## Pilot and soft launch

1. Field to a small group first ([CONFIRM: pilot size]) taken from the same invite list.
2. Check the completion time and write it into the consent section.
3. Check for confusing wording, especially "last month", "logging in" and "trust".
4. Check where people drop off.
5. Revise, then launch to the remaining invitees. Pilot answers are kept out of the main read-back unless the wording didn't change ([CONFIRM: pilot data rule]).

## Analysis plan

Written before fielding.

| Cut | What it answers | Treatment |
|---|---|---|
| SQ-1 distribution | How many respondents tried to check status logged out | Counts of yes / no (and not sure, if added), with n |
| SQ-2 distribution | Trust in a no-login page across all respondents | Counts per point 1–5, with n |
| SQ-2 by SQ-1 | Whether people who tried logged-out checking trust the page differently from those who didn't | Counts per SQ-2 point (or grouped 1–3 and 4–5) within SQ-1 yes and SQ-1 no |
| SQ-3 | Reasons and concerns in respondents' own words | Verbatim quotes, with identical or near-identical answers counted. Themes are labelled as the analyst's grouping, not the respondents' words. |

- Missing data: each question reports its own n. Partial responses are kept for the questions they answered. Blank open ends are counted as blank, not as "no comment".
- No margins of error or significance tests. Population size and sampling method were not supplied.
- Decision rule: which result would support or block the no-login page is [CONFIRM: decision rule, set by the owner before fielding]. I haven't set a threshold. That choice is yours to make before the data arrives.
- What the survey can't settle: whether people actually trust a live page (SQ-2 is hypothetical), and anything about non-respondents.

## Open questions

| ID | Question | Owner |
|---|---|---|
| Q-1 | Who is on the 600-invite list, and does it include guest buyers and lapsed customers? | [CONFIRM: owner] |
| Q-2 | What are the data-use and consent terms? | [CONFIRM: owner] |
| Q-3 | What are the SQ-2 endpoint labels, and which meaning of "trust" do you need? | [CONFIRM: owner] |
| Q-4 | Does SQ-1 take the suggested rewrite (30 days, plus "not sure")? | [CONFIRM: owner] |
| Q-5 | What decision rule applies to the results? | [CONFIRM: owner] |

## Import target

Confluence: the research page for this initiative.
Also: the Questions table is ready to paste into the survey tool.

---

# Survey read-back: no-login order status (Meridian Outfitters)

> Status: Draft · Owner: [CONFIRM: owner] · Last updated: [CONFIRM: YYYY-MM-DD] · Run: read-back of the instrument above · Field dates: [CONFIRM: YYYY-MM-DD to YYYY-MM-DD]

## Response

| Item | Value | Source |
|---|---|---|
| Invited | 600 | Run B paste |
| Responded | 137 | Run B paste |
| Response count against invites | 137 of 600 (22.8%, from 137 / 600) | arithmetic on the Run B paste |
| Population size | not supplied | Run B paste |
| Sampling method | not supplied | Run B paste |

Every count below is checked against the paste. SQ-1 sums to 96 + 41 = 137. SQ-2 sums to 9 + 14 + 38 + 46 + 30 = 137. In the cross-tab, trust 4–5 is 58 + 18 = 76, which matches 46 + 30 = 76 in SQ-2.

## Distributions

| ID | n | Distribution (counts) | Source |
|---|---|---|---|
| SQ-1 | 137 | yes 96 · no 41 | Run B paste |
| SQ-2 | 137 | 1: 9 · 2: 14 · 3: 38 · 4: 46 · 5: 30 | Run B paste |

SQ-2 endpoint labels were `[CONFIRM]` in the instrument. Until they are confirmed, "1" and "5" have no stated meaning here.

## Cross-tabs

| Cut | Segment | n | Distribution (counts) | Source |
|---|---|---|---|---|
| SQ-2 by SQ-1 | SQ-1 yes | 96 | trust 4–5: 58 · trust 1–3: 38 | 58 from the Run B paste. 38 derived: 96 − 58 |
| SQ-2 by SQ-1 | SQ-1 no | 41 | trust 4–5: 18 · trust 1–3: 23 | 18 from the Run B paste. 23 derived: 41 − 18 |

As shares of each segment in this sample only: SQ-1 yes, 58 of 96 (60.4%) rated 4–5. SQ-1 no, 18 of 41 (43.9%) rated 4–5. No significance test was run, so this read-back makes no claim that the gap between segments is real beyond these 137 respondents. A per-point split of SQ-2 within each segment wasn't pasted ([CONFIRM: per-point cross-tab]).

## Open ends

| ID | Verbatim | Count |
|---|---|---|
| SQ-3 | "looks like a phish" | 3 |

The paste labels this "Open end". I've mapped it to SQ-3, the instrument's open-text question ([CONFIRM: mapping]). The paste doesn't say how many of the 137 answered the open end, or whether there were other comments ([CONFIRM: total open-end responses and any other verbatims]). The quote isn't tied to SQ-1 or SQ-2 answers in the paste. It is not a theme count across the sample.

## Biases

- **Self-selection.** 137 of 600 invitees responded. The 463 who didn't respond may differ in ways this data cannot show. Every number here describes respondents only.
- **Survivorship.** The invite list's composition wasn't supplied ([CONFIRM: invite list composition]). If it held only account holders or current customers, people who gave up on tracking or stopped ordering are missing. They are the group a no-login page targets.
- **Hypothetical framing.** SQ-2 asks about a page respondents haven't used. Stated trust is not observed behaviour.

## What the data cannot say

- It can't say anything about the customer population. No population size or sampling method was supplied, so there are no margins of error and no extrapolation beyond the 137.
- It can't say whether customers would actually trust a live no-login page. SQ-2 measured a hypothetical, on a scale whose endpoint labels are still `[CONFIRM]`.
- It can't say which kind of trust respondents meant: genuine versus scam, privacy of order details, or accuracy. The three "looks like a phish" comments point at the first, but 3 comments are not a measure of how common that concern is.
- It doesn't link to the 65% logged-out visit figure. That figure counts page visits from the analytics export. SQ-1 counts respondents' recall. The two measure different things and can't be combined.
- It can't confirm that respondents knew whether they were logged in when they answered SQ-1. The instrument flagged this risk.
- It doesn't make the decision. Whether these results support a no-login page depends on the decision rule, which was `[CONFIRM]` in the instrument and is still unset. That call is yours.

## Open questions

| ID | Question | Owner |
|---|---|---|
| Q-1 | Is the pasted "Open end" SQ-3, and how many respondents answered it? | [CONFIRM: owner] |
| Q-2 | What are the SQ-2 endpoint labels that respondents saw? | [CONFIRM: owner] |
| Q-3 | Who was on the invite list (account holders, guest buyers, lapsed customers)? | [CONFIRM: owner] |
| Q-4 | What decision rule applies to these results? | [CONFIRM: owner] |

## Import target

Confluence: the research page for this initiative.
