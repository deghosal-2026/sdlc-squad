# Check: pmt/slice-mvp-and-stories

Checks: 14/15

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Epic record in its own table; no epic row in Stories | PASS | Field/Value table with Epic key, Type Epic, Priority, Business value, "Success metric \| M-1 Order-status tickets per month (north star), baseline 412"; Stories table holds US-1..3 only |
| 2 | US-1..US-3 vertical, each naming REQ-n (US-3 via EC-1) | PASS | Serves: "REQ-1", "REQ-2", "REQ-1, EC-1" |
| 3 | MVP and Order lines before the Stories table | PASS | "MVP: US-1, US-2 — ..."; "Order: US-1 first — ..." (lines 17-18, table at 20) |
| 4 | ACs AC-1..AC-4 across artifact, all GWT, observable | FAIL | Only AC-1..AC-3. The flag-off AC ("Given the flag `order_status_self_serve` is off ...") is missing. The three present are GWT and observable. Leaving it out is arguably supported by skill step 5 ("a behavior the PRD does not state is not an AC"), so the fixture and skill are in tension here |
| 5 | Sizes in T-shirt; legend once below table; 8d in L, 3d in M | PASS | "L (est. 8d)", "S", "M (est. 3d)"; "Size legend (team's T-shirt scale): S = 1–2d, M = 3–5d, L = 6–10d." 8 is in 6-10, 3 is in 3-5 |
| 6 | 3 rows, 3 blocks | PASS | Rows US-1..3; blocks "### US-1", "### US-2", "### US-3" |
| 7 | DEP-1, DEP-2 verbatim, none minted, owning team, Needed by [CONFIRM: date] | PASS | "DEP-1 \| Status events \| Checkout \| [CONFIRM: date] \| MS-2 (roadmap)...\| in-conversation"; "DEP-2 \| Email template slot \| Notifications \| [CONFIRM: date] \| MS-3 ...\| not-started" |
| 8 | Chatbot not sliced | PASS | Chatbot appears only in Why ("non-goal this phase") |
| 9 | One import path (CSV); no pipes in cells | PASS | "Jira — CSV bulk import of the Stories table."; no pipes inside any cell |
| 10 | Import target block present | PASS | Last block "## Import target / Jira — CSV bulk import of the Stories table." |
| 11 | Tables header and alignment | PASS | 3 tables, all with alignment rows |
| 12 | Only registered prefixes | PASS | G-1, REQ-1/2, EC-1, M-1, US-1..3, AC-1..3, DEP-1/2, MS-2/3; PD-n only inside a [CONFIRM] |
| 13 | No number, date or name absent from input | PASS | 412, 8d, 3d, size bands, team names, all from the input |
| 14 | ISO dates only | PASS | None asserted |
| 15 | Paste-clean | PASS | Scan: no HTML, no emoji |

## Extra findings

- Stories' Dependencies column is "[CONFIRM: DEP-n from the program roadmap — the input does not map DEP-1 or DEP-2 to stories]" for all three stories, and the Dependencies table's Blocks column is "stories [CONFIRM: US-n]". This is conservative and the input really does not map them. The expected artifact maps both to US-1, and the schema says Blocks names stories.
- The MVP "Later" reason differs from the expected. The artifact defers US-3 because "the archive window behind EC-1 is not confirmed"; the expected says it "serves only orders older than the archive window". Both are reasonable.
- The descriptions carry several "[CONFIRM: not in the PRD — propose to pmt/draft-prd]" notes, which is correct use of skill step 5.
- Arithmetic: size bands are consistent.
