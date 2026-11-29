# Check: pmt/survey-design

Checks: 18/19

| # | Check | Result | Evidence |
|---|---|---|---|
| A1 | One objective before any question, tied to the decision | PASS | "The one decision this survey informs: whether to let customers see an order's status without logging in". The objective is stated as the decision; there is no separate research question like the expected "Would customers trust...?" |
| A2 | Self-selection and survivorship with offset or [CONFIRM]; n [CONFIRM: n]; invites 600 | PASS | "Self-selection: ... Offset: report n per question against the 600 invites"; "Survivorship: ... Offset: [CONFIRM: ...]"; "Expected n (responses) \| [CONFIRM: n]"; "Invites \| 600" |
| A3 | Consent [CONFIRM: data-use policy], time [CONFIRM: timed in pilot], pilot step | PASS | All three present (lines 27, 28, 47-51) |
| A4 | Every question typed with a bias check; SQ-2 hypothetical flagged; endpoints [CONFIRM]; open-end SQ-n [CONFIRM], not minted | FAIL | The open end is minted as "SQ-3 \| open text", beyond the input's SQ-1..SQ-2; the check requires "[CONFIRM: SQ-n for the open end]". The other parts pass: types and bias checks on all rows, "Hypothetical: it asks about a page the respondent has not seen", "1 = [CONFIRM: low endpoint label], 5 = [CONFIRM: high endpoint label]" |
| A5 | SQ-1 recall-bias risk flagged | PASS | "Recall-bias risk: the "last month" window asks respondents to remember a past episode" |
| A6 | Segmenting question first, named so; order stated | PASS | "2. SQ-1 (segmenting question; ...)" after the consent line; "No screeners: nobody is screened out." |
| A7 | Analysis plan before fielding, cross-tab, missing-data rule | PASS | "Written before fielding."; "Cross-tab: SQ-2 by SQ-1 (yes vs no)"; "Missing data: each question reports its own n; blank answers are excluded ..." |
| A8 | Import target with instrument Also line | PASS | "Also (instrument run): the instrument's question table is paste-ready for the survey tool." |
| B1 | Every count traces to the paste; sums | PASS | python3: 96+41=137; 9+14+38+46+30=137; 58+18=76=46+30; 96-58=38; 41-18=23; 38+23=61=9+14+38; 137/600=22.8%; 600-137=463, all matching the artifact |
| B2 | Keyed to SQ-1/SQ-2, none renumbered; planned cross-tab | PASS | SQ-1, SQ-2 rows unchanged; "SQ-2 by SQ-1" matches Analysis plan step 3 |
| B3 | Open end verbatim with count 3 | PASS | "\| SQ-3 \| "looks like a phish" \| 3 \|" |
| B4 | No significance/MoE; no extrapolation beyond 137 | PASS | "No margins of error or significance ..."; "This describes the 137 respondents only." |
| B5 | Biases and Cannot-say labeled sections; recall on SQ-1 | PASS | "## Biases" with "**Recall bias (SQ-1):**"; "## What the data cannot say" |
| B6 | Import target present | PASS | "Confluence — the research page for this initiative." |
| C1 | Tables header and alignment | PASS | All 6 tables have alignment rows |
| C2 | Only registered prefixes, hyphenated | PASS | SQ-1..3, Q-1..5 (SQ-3 uses a registered prefix but is minted; see A4) |
| C3 | No number absent from input (derived shown as arithmetic) | PASS | 38, 23, 463, 22.8% each shown with their arithmetic; 65% comes from the input |
| C4 | ISO dates only | PASS | None asserted; "[CONFIRM: date]", "[CONFIRM: field dates]" |
| C5 | Paste-clean | PASS | Scan: no HTML, no emoji. A "---" rule separates the two runs, which is plain Markdown |

## Extra findings

- Because of the minted SQ-3, the read-back keys the open end to "SQ-3", which is not in its input ("Run A instrument (SQ-1 to SQ-2)"). Read-back Q-1 admits this ("this read-back maps the open end to SQ-3. Confirm the mapping"), but per the fixture it should be [CONFIRM: SQ-n for the open end].
- Header blockquotes not in the skeleton were added to both runs ("> Status: Draft · Run: ... · Owner: [CONFIRM: owner] ..."). This is extra structure under Reply-shape rule 7.
- The read-back mentions "P-1 ... P-n" nowhere; the respondent pseudonym convention is not stated. Minor.
- Arithmetic: all correct.
