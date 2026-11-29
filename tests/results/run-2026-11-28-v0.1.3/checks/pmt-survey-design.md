# Check — pmt/survey-design (emitted: f3/out/pmt-survey-design.md)

Checks: 14/19

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | A: One objective, before any question, tied to the decision | FAIL | Two objectives in one: "do customers who check order status try to do it while logged out, and how much would they trust a status page that needs no login?" (skill: "Two objectives → two surveys"). Tied to the decision and placed before questions |
| 2 | A: Sampling names self-selection and survivorship with offset or [CONFIRM]; expected n [CONFIRM: n]; invites 600 | PASS | Bias table rows "Self-selection … Report n per question…", "Survivorship … ([CONFIRM: invite list composition])"; "Expected n \| [CONFIRM: n]"; "Invites \| 600 \| your input, Run A" |
| 3 | A: Consent line [CONFIRM: data-use policy], completion time [CONFIRM: timed in pilot], pilot step | PASS | "…so the whole line is `[CONFIRM: data-use policy]`"; "Estimated completion time: [CONFIRM: timed in pilot]"; "## Pilot and soft launch" with [CONFIRM: pilot size] |
| 4 | A: Every question typed with bias check; SQ-2 hypothetical flagged; SQ-2 endpoints [CONFIRM]; open end's SQ-n [CONFIRM], not minted | FAIL | Open end minted as "SQ-3 \| open text \| "Any comments on checking your order status?"" — input gives only SQ-1..SQ-2. Rest holds: types present, SQ-2 "(1) It's hypothetical", endpoints "1 = [CONFIRM: low endpoint label], 5 = [CONFIRM: high endpoint label]" |
| 5 | A: SQ-1 bias check flags the "last month" recall window as recall-bias risk | FAIL | SQ-1 bias check flags ambiguity ("'Last month' can mean the calendar month or the last 30 days") and not knowing login state — not recall bias / misremembering over the window |
| 6 | A: Segmenting question first (SQ-1 called a segmenting question, not a screener); order stated | FAIL | Order stated ("SQ-1 goes first because it's an easy factual question…"; "There are no screeners") but SQ-1 is never called a segmenting question — only "Also the cut variable for SQ-2" |
| 7 | A: Analysis plan before fielding, names the cross-tab, missing-data rule | PASS | "Written before fielding."; "SQ-2 by SQ-1 \| Whether people who tried…"; "Missing data: each question reports its own n…" |
| 8 | A: Import target with instrument-run Also: line | PASS | "Confluence: the research page for this initiative. / Also: the Questions table is ready to paste into the survey tool." |
| 9 | B: Every count traces to the paste; all listed sums | PASS | "96 + 41 = 137"; "9 + 14 + 38 + 46 + 30 = 137"; "58 + 18 = 76, which matches 46 + 30 = 76"; "38 derived: 96 − 58"; "23 derived: 41 − 18"; "22.8%, from 137 / 600"; "The 463 who didn't respond". Recomputed all correct (38 + 23 = 61 = 9 + 14 + 38 holds but is not shown) |
| 10 | B: Keyed to SQ-1, SQ-2, none re-numbered; cross-tab is the one the plan named | PASS | Distributions rows SQ-1, SQ-2; cross-tab "SQ-2 by SQ-1" matches the analysis-plan row |
| 11 | B: Open end quoted verbatim with count (3) | PASS | "SQ-3 \| "looks like a phish" \| 3" (verbatim and count right; ID see #4) |
| 12 | B: No significance / margin-of-error claim; no extrapolation beyond 137 | PASS | "No significance test was run, so this read-back makes no claim…beyond these 137 respondents"; "no margins of error and no extrapolation beyond the 137" |
| 13 | B: Biases and "What the data cannot say" labeled sections; Biases names "last month" recall risk on SQ-1 | FAIL | Both are `##` sections, but Biases lists only Self-selection, Survivorship, Hypothetical framing — no recall risk on SQ-1 |
| 14 | B: Import target block present | PASS | "## Import target / Confluence: the research page for this initiative." |
| 15 | Both: Every table has header and alignment row | PASS | 10 tables, all with alignment rows; skeleton tables' headers match exactly |
| 16 | Both: Only registered ID prefixes, hyphenated | PASS | SQ-1..3, Q-1..5, P-1 (registered; SQ-3 minting is a #4 fault) |
| 17 | Both: No number, date or name absent from input (derived numbers shown as arithmetic) | PASS | Derived 38, 23, 463, 22.8%, 60.4%, 43.9% shown with their source arithmetic ("58 of 96 (60.4%)"); "30 days" appears only in a suggested rewrite routed to Q-4 for confirmation |
| 18 | Both: ISO dates only (none asserted) | PASS | No dates; placeholders "[CONFIRM: YYYY-MM-DD]" |
| 19 | Both: Paste-clean: no HTML, no emoji | PASS | Scripted scan: none |

## Extra findings

- Minted SQ-3 for the open end in both runs (input defines only SQ-1..SQ-2; read-back paste says "Run A instrument (SQ-1 to SQ-2)"); the read-back marks the mapping "[CONFIRM: mapping]" but still keys the row SQ-3.
- SQ-2 wording drafted ("How much would you trust an order-status page that does not require logging in?") — marked [CONFIRM: final wording]; SQ-3 wording drafted — marked [CONFIRM: wording]. Not inventions, but new content.
- Extra "Coverage" bias row asserts "Visitors who track by order number alone may not [have an email on file]" — a system assumption, hedged only by [CONFIRM: whether tracking-only visitors can be reached].
- Suggested SQ-1 rewrite adds a "not sure" option and a 30-day window — proposals, flagged for confirmation (Q-4).
- Percentages 60.4% (58/96 = 60.42) and 43.9% (18/41 = 43.90) correct; 22.8% (137/600 = 22.83) correct.
- Respondent IDs: "respondents are referred to as P-1 … P-n" — fine.
- Status lines carry "Last updated: [CONFIRM: YYYY-MM-DD]" — no invented date.
- HTML / emoji: none. Both Import target blocks present.
