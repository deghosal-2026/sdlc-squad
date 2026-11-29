# Check — pmt/slice-mvp-and-stories (emitted: f3/out/pmt-slice-mvp-and-stories.md)

Checks: 14/15

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Epic record its own table (Epic key, Type, Priority, Business value, Success metric M-1); no epic row in Stories | PASS | Field/Value table with all five rows; "Success metric \| M-1 Order-status tickets per month (north star), baseline 412"; Stories table rows are US-1..US-3, Type "Story" |
| 2 | US-1..US-3 vertical, each naming REQ-n Served (US-3 serves REQ-1 via EC-1) | PASS | Serves: REQ-1, REQ-2, REQ-1; US-3 description "…instead of a status (EC-1)" |
| 3 | MVP line and Order line before the Stories table | PASS | "MVP: US-1, US-2. …" and "Order: US-2 is built and checked alongside US-1 …" precede the table |
| 4 | ACs numbered AC-1..AC-4 across the artifact, all Given/When/Then, observable | FAIL | Nine ACs (AC-1..AC-9). AC-6 is not observable product behavior: "Given AC-4 and AC-5 have not been verified, when the flag … is considered for turning on, then it stays off" (a process gate). Numbering is sequential and all are G/W/T |
| 5 | Sizes only in T-shirt scale; legend once below table; US-1 8d in L, US-3 3d in M | PASS | Sizes L, S, M; "Size legend (your scale, T-shirt): S = 1–2d, M = 3–5d, L = 6–10d. … US-1 est. 8d (inside L), US-3 est. 3d (inside M)"; 6 ≤ 8 ≤ 10, 3 ≤ 3 ≤ 5 |
| 6 | Every table row has its story block and vice versa (3 rows, 3 blocks) | PASS | Rows US-1..US-3; blocks "### US-1 —", "### US-2 —", "### US-3 —" |
| 7 | DEP-1, DEP-2 verbatim from roadmap, none minted; owning team; Needed by [CONFIRM: date] | PASS | "DEP-1 \| Status events \| Checkout \| [CONFIRM: date] \| … \| in-conversation"; "DEP-2 \| Email template slot \| Notifications \| [CONFIRM: date] \| … \| not-started"; "No new dependency IDs are minted here." |
| 8 | Chatbot not sliced as a story | PASS | Only in Why: "The chatbot is a non-goal this phase." |
| 9 | One import path (CSV), never both; no pipes in cell bodies | PASS | "Jira: CSV bulk import of the Stories table (US-1 to US-3). Cells are kept free of pipe characters."; scripted column count: no stray pipes |
| 10 | Import target block present | PASS | "## Import target" at end |
| 11 | Every table has header and alignment row | PASS | 3 tables; headers identical to schema |
| 12 | Only registered ID prefixes, hyphenated | PASS | G-1, REQ-1/2, EC-1, M-1, US-1..3, AC-1..9, DEP-1/2, MS-2/3 |
| 13 | No number, date or name absent from the input | PASS | Numbers 412, 8d, 3d, scale ranges — all from input; no dates; names only Checkout, Notifications, Meridian Outfitters |
| 14 | ISO dates only (none asserted) | PASS | No dates; Needed by "[CONFIRM: date]" |
| 15 | Paste-clean: no HTML, no emoji | PASS | Scripted scan: none |

## Extra findings

- Scope added beyond the PRD input, not marked [CONFIRM]: AC-3 ("shows the status of that order only and no other order"), AC-9 (no personal data on the archived page — duplicates REQ-2 inside US-3), AC-5 (server-side "returned" — partially marked [CONFIRM: scope]), AC-8 (archive boundary — marked [CONFIRM]).
- Dependency mapping diverges from the canonical story: US-1 lists only DEP-1 (DEP-2 left unlinked, "[CONFIRM: DEP-2 link to US-1]"); US-3 gains DEP-1 by inference ("[CONFIRM: blocks US-3]"). Both are flagged [CONFIRM], so not invention, but US-3 now shows a dependency the input does not give.
- Business value reworded as "Customers check an order's status themselves instead of filing a ticket (G-1)" — G-1 in the input is "Cut order-status tickets from 412/month"; the reworded value is an interpretation.
- Size column drops the user's day estimates ("L" not "L (est. 8d)"); estimates moved to the legend line — acceptable.
- Arithmetic: estimates fall inside their T-shirt bands (8 in 6–10, 3 in 3–5) — correct.
- HTML / emoji: none. Import target present.
