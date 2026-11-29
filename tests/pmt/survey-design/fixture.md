# Fixture — pmt/survey-design

Synthetic end to end (fictional Meridian Outfitters). Facts from
`docs/0.1.3-plans/14-canonical-story.md` only; every gap is a `[CONFIRM]`. Two runs: Run A
(instrument, SQ-1 to SQ-2), Run B (read-back of its results).

## Input

### Run A — instrument

> Run: instrument. Meridian Outfitters is a fictional online outdoor-gear retailer.
>
> Decision: whether to let customers see an order's status without logging in.
> Context: 65% of order-tracking page visits are logged out (tracking analytics export).
>
> Two questions:
> - SQ-1: "Did you try to check an order's status without logging in last month?"
>   yes / no
> - SQ-2: trust in a no-login status page, 1–5.
>
> Plus one open end for comments.
> Invites: 600. Data-use terms: not supplied.

### Run B — read-back

> Run: read-back of the Run A instrument (SQ-1 to SQ-2).
> 600 invited, 137 responded.
> SQ-1: yes 96, no 41.
> SQ-2 (1–5): 1: 9, 2: 14, 3: 38, 4: 46, 5: 30.
> Open end: "looks like a phish" × 3.
> Cross-tab: trust 4–5 is 58 of 96 among SQ-1 yes and 18 of 41 among SQ-1 no.
> Population size and sampling method: not supplied.

## Expected artifact

### Run A — instrument

# Survey instrument: trust in a no-login status page

Kit 0.1.3 · Skill pmt/survey-design · Schema none

## Objective (singular)
Would customers trust a status page that shows their order without logging in? Informs:
whether to let customers see an order's status without logging in.

## Audience and sampling
- Who: [CONFIRM: who the 600 invitees are, and how they are reached]. Invites: 600.
  Expected n: [CONFIRM: n].
- Self-selection: those who answer are already more engaged than those who do not. Offset:
  report the response rate against the 600 invited, and read results as this sample only.
- Survivorship: if invitees are current customers only, customers who stopped ordering are
  missed. Offset: [CONFIRM: whether lapsed customers are invited].

## Consent and length
Consent / data-use: [CONFIRM: data-use policy] — what is collected, who sees it, how long it
is kept. Estimated completion time: [CONFIRM: timed in pilot].

## Questions

| ID | Type | Wording | Options / endpoints | Bias check | Maps to objective |
|---|---|---|---|---|---|
| SQ-1 | Single-select | Did you try to check an order's status without logging in last month? | Yes / No | Segmenting question (screens no one out); past behavior; neutral wording; recall-bias risk: "last month" asks respondents to recall a month back, so answers may be misremembered; read them as recalled behavior | Splits those who have met the problem from those who have not |
| SQ-2 | Rating scale | [CONFIRM: exact wording] — trust in a no-login status page | 1 = [CONFIRM: low endpoint], 5 = [CONFIRM: high endpoint] | Rates a page the respondent may not have seen: hypothetical, flagged; one attribute (trust) only, not double-barrelled; both endpoints to be stated | The objective itself |
| [CONFIRM: SQ-n for the open end] | Open text | [CONFIRM: open-end wording] | — | Must not suggest an answer | Reasons behind SQ-2 |

## Order
SQ-1 (segmenting question) → SQ-2 → open end. No screener and no demographic questions.

## Pilot
Field to [CONFIRM: pilot size] respondents first; check completion time, confusing wording
and drop-off; revise before full launch.

## Analysis plan
- Distribution of SQ-1 and SQ-2, as counts.
- Cross-tab: SQ-2 trust 4–5 among SQ-1 yes against SQ-1 no.
- Open ends quoted verbatim, with counts.
- Missing data: an unanswered question is counted as "no answer", reported, and left out of
  that question's distribution.
- No margins of error or significance unless population size and sampling method are
  supplied.

## Handoff
To: pmt/survey-design, read-back run — with the responses export · Carries: SQ-1, SQ-2 · Open: [CONFIRM: who the 600 invitees are, and how they are reached] · [CONFIRM: n] · [CONFIRM: whether lapsed customers are invited] · [CONFIRM: data-use policy] · [CONFIRM: timed in pilot] · [CONFIRM: exact wording] · [CONFIRM: low endpoint] · [CONFIRM: high endpoint] · [CONFIRM: SQ-n for the open end] · [CONFIRM: open-end wording] · [CONFIRM: pilot size]

## Import target
Confluence — the research page for this initiative.
Also (instrument run): the instrument's question table is paste-ready for the survey tool.

### Run B — read-back

# Survey read-back: trust in a no-login status page

Kit 0.1.3 · Skill pmt/survey-design · Schema none

| Invited | Responded | Response rate |
|---|---|---|
| 600 | 137 | 22.8% (137 / 600) [source: results paste] |

Respondents are P-1 … P-n; none is quoted by name.

## Distributions

| ID | n | Distribution (counts) | Source |
|---|---|---|---|
| SQ-1 | 137 | Yes 96 · No 41 | Results paste |
| SQ-2 | 137 | 1: 9 · 2: 14 · 3: 38 · 4: 46 · 5: 30 | Results paste |

## Cross-tabs

| Cut | Segment | n | Distribution (counts) | Source |
|---|---|---|---|---|
| SQ-2 by SQ-1 | SQ-1 yes | 96 | Trust 4–5: 58 · trust 1–3: 38 (96 − 58) | Results paste |
| SQ-2 by SQ-1 | SQ-1 no | 41 | Trust 4–5: 18 · trust 1–3: 23 (41 − 18) | Results paste |

## Open ends

| ID | Verbatim | Count |
|---|---|---|
| [CONFIRM: SQ-n for the open end] | "looks like a phish" | 3 |

## Biases
- Self-selection: 137 of 600 answered; the 463 who did not may differ.
- Survivorship: who the 600 are is [CONFIRM: invitee list]; anyone not invited is not
  represented.
- SQ-2 asks about a page respondents may not have used: a stated attitude, not behavior.
- Recall: SQ-1 asks about "last month", so the 96 / 41 split rests on recalled behavior and may
  be misremembered.

## What the data cannot say
- Nothing about customers outside these 137 respondents: no extrapolation to all customers.
- No margins of error or significance: population size and sampling method not supplied.
  The cross-tab difference (58 of 96 against 18 of 41) is described, not tested.
- Whether customers would use the page: SQ-2 measures stated trust only.

## Handoff
To: uxd/design-flows-and-specs or pmt/draft-prd as trust evidence · Carries: SQ-1, SQ-2 · Open: [CONFIRM: SQ-n for the open end] · [CONFIRM: invitee list]

## Import target
Confluence — the research page for this initiative.

## Checks

- [ ] Second line is the stamp: `Kit 0.1.3 · Skill pmt/survey-design · Schema none`
Run A — instrument:
- [ ] One objective, stated before any question, tied to the decision
- [ ] Sampling names self-selection and survivorship, each with an offset or `[CONFIRM]`;
      expected n `[CONFIRM: n]`, invites 600 from the input
- [ ] Consent/data-use line `[CONFIRM: data-use policy]` and completion time
      `[CONFIRM: timed in pilot]` present; pilot step present
- [ ] Every question typed and carrying a bias-check line; SQ-2's hypothetical framing
      flagged; SQ-2 endpoints `[CONFIRM]`; open end's SQ-n `[CONFIRM]`, not minted beyond the input
- [ ] SQ-1's bias check flags the "last month" recall window as a recall-bias risk
- [ ] Segmenting question first (SQ-1, called a segmenting question, not a screener: it screens
      no one out); order stated
- [ ] Analysis plan written before fielding, naming the cross-tab, with a missing-data rule
- [ ] Import target block present, with the instrument-run `Also:` line
- [ ] `## Handoff` sits immediately before the Import target: To names the next skill, Carries lists IDs from the artifact verbatim, Open lists every distinct `[CONFIRM]` item in the artifact verbatim, once each

Run B — read-back:
- [ ] Every count traces to the paste. Sums: SQ-1 96 + 41 = 137; SQ-2 9 + 14 + 38 + 46 + 30 =
      137; cross-tab 58 + 18 = 76 = 46 + 30; 96 − 58 = 38; 41 − 18 = 23; 38 + 23 = 61 =
      9 + 14 + 38; response 137 ÷ 600 = 22.8%; non-response 600 − 137 = 463
- [ ] Keyed to Run A's SQ-1 and SQ-2, none re-numbered; cross-tab is the one the analysis
      plan named
- [ ] Open end quoted verbatim with its count (3)
- [ ] No significance or margin-of-error claim; no extrapolation beyond the 137
- [ ] Biases and "What the data cannot say" are labeled sections, not footnotes; Biases names
      the "last month" recall risk on SQ-1
- [ ] Import target block present
- [ ] `## Handoff` sits immediately before the Import target: To names the next skill, Carries lists IDs from the artifact verbatim, Open lists every distinct `[CONFIRM]` item in the artifact verbatim, once each

Both runs:
- [ ] Every table has a header and alignment row
- [ ] Only registered ID prefixes, hyphenated (SQ-n, P-n)
- [ ] No number, date or name absent from the input (derived numbers 38, 23, 463 and 22.8%
      are shown as arithmetic on input numbers)
- [ ] ISO dates only (none asserted)
- [ ] Paste-clean: no HTML, no emoji
