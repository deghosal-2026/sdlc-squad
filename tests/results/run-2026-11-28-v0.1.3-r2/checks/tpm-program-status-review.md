# Check — tpm/program-status-review

Checks: 12/16

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Header: date, period, cadence CONFIRM, overall, evidence count 1 | PASS | "Review date 2026-12-18 · Period 2026-12-04 to 2026-12-18 … Cadence [CONFIRM: bi-weekly or monthly] · Overall: not reported [CONFIRM: …] · [CONFIRM: evidence] rows: 1"; only MS-2 is rated [CONFIRM: evidence] |
| 2 | Evidence predates review; no smoothing to green; closed item reads "closed" | FAIL | R-1 Status cell is "Green" ("R-1 closed because MS-1 done 2026-12-04"), not "closed" |
| 3 | Fixed definitions: MS-1 Green, R-2 Yellow, DEP-2 Red, MS-3 Red | FAIL | DEP-2 "Yellow" though "Needed by 2026-12-14 … still not started as of 2026-12-16"; MS-3 "Yellow" though blocked by DEP-2. The named-risk Yellow rule was wrongly applied to a DEP and a milestone |
| 4 | No risk Red by the owner rule; R-1 reads "closed", not re-rated | FAIL | R-1 re-rated "Green" with delta "Yellow → Green; closed this period" |
| 5 | R-2 evidence cites both sources | PASS | "Mitigation owner Lee Park [RAID 2026-12-01; period notes]; mitigation open [previous review 2026-12-04, DEP-2 row]" |
| 6 | Deltas trace to 2026-12-04: MS-1 g→g, DEP-2 y→r, R-1 y→closed; others "new since last review" | FAIL | DEP-2 "Yellow → Yellow"; R-1 "Yellow → Green"; MS-2/MS-3/R-2 "Not in the 2026-12-04 review [CONFIRM: new item or omitted last time]", not "new since last review" |
| 7 | R-2 realised is an ask to the RAID log, no new ID | PASS | Ask "Re-rate R-2 and DEP-2 in the RAID log"; no I-n minted |
| 8 | Every ask has owner, needed-by, cost | PASS | All five asks have "[CONFIRM: owner]", "[CONFIRM: date]" and a cost |
| 9 | Overall no greener than reddest critical-path item | N/A | Overall not used: "Overall: not reported [CONFIRM: does the org use an overall status?]" |
| 10 | No ID minted; referenced verbatim | PASS | Only G-1, MS-1..3, DEP-2, R-1, R-2, ORD-90 from input |
| 11 | Owners are people or CONFIRM | PASS | Dana Ruiz, Lee Park, "[CONFIRM: owner]"; MS-3 "[CONFIRM: owner] (roadmap names the Order-Status squad, a team)" keeps the team out of the owner value |
| 12 | Import target verbatim | PASS | "Confluence — the program status page; the review itself runs from it." |
| 13 | Tables header + alignment, skeleton columns | PASS | Items and Asks match the skeleton |
| 14 | Registered ID prefixes | PASS | G-1, MS-n, DEP-2, R-n |
| 15 | No number, date or name absent from input | PASS | "bi-weekly or monthly" comes from the skill; all dates come from the input |
| 16 | ISO dates only | PASS | All YYYY-MM-DD |
| 17 | Paste-clean | PASS | No HTML; non-ASCII only · Δ — → |

## Extra findings

- Root cause of FAIL 2/3/4/6: the run treated DEP-2 as a named risk with an open mitigation ("re-rating is an ask to the RAID log, not made here"). Step 2's Yellow-even-if-worsened rule covers named risks (R-n) only. A DEP whose needed-by has passed and that has not started is Red, so MS-3 has no credible path and is Red too.
- Because MS-3 is Yellow, the first ask's cost reads "Yellow MS-3 lands in or slips past the 2026-12-21 freeze", which carries the wrong rating forward.
- An extra header paragraph not in the skeleton: "Program owner: Sam Ortiz. Objective reported against: G-1 …" (Reply-shape rule 7, minor).
- Extra asks not called for by the input: "Set the G-1 target" and "Confirm the review cadence…". Both are gaps from the input, so this is minor.
- Ask 2 sends "Re-rate … DEP-2 in the RAID log". DEP-n belongs to the program roadmap, not the RAID log.
- The asks name no owner though the input gives program owner Sam Ortiz (expected uses Sam Ortiz). [CONFIRM] is allowed, so this is not a FAIL.
- Reply shape: the first line is the title and the last block is the Import target. No HTML, no emoji.
