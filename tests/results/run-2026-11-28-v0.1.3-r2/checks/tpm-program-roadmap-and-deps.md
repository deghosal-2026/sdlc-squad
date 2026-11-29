# Check — tpm/program-roadmap-and-deps

Checks: 17/17

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Title and status line | PASS | "# Program plan — order-status self-service (Meridian Outfitters)"; "Owner: Sam Ortiz · Last updated: 2026-12-01" |
| 2 | No date without a team; MS-2 CONFIRM | PASS | MS-1 "2026-12-04 … Checkout's own date, from Dana Ruiz"; MS-2 "[CONFIRM: date from Notifications]" |
| 3 | Every DEP has owning team, needed-by, status; no TBD | PASS | DEP-1 "Checkout / 2026-12-07 / in-conversation"; DEP-2 "Notifications / 2026-12-14 / not-started"; no "TBD" |
| 4 | Slack only from supplied dates | PASS | DEP-1 "3 days (needed by 2026-12-07 − Checkout ready 2026-12-04)" (recomputed: 3); DEP-2 "[CONFIRM: slack] — unknown slack" |
| 5 | DEP-2 unknown slack in Critical path, blocks MS-3 | PASS | "DEP-2 → MS-3: unknown slack. … It blocks MS-3 launch." |
| 6 | No link called zero-slack | PASS | "No link is flagged zero-slack" |
| 7 | Critical path from supplied edges only; MS-2 → MS-3 CONFIRM | PASS | "DEP-1 (Checkout) → MS-2 (Notifications) → [CONFIRM: edge MS-2 → MS-3] → MS-3"; MS-1 edge also "[CONFIRM: edge MS-1 → MS-2]" |
| 8 | Program risks by RAID IDs, fields copied or CONFIRM | PASS | R-1 "M / H / Dana Ruiz / No event schema agreed by 2026-11-30"; R-2 "H / H / Lee Park"; mitigation/fallback "[CONFIRM: …]" |
| 9 | R-1 signal date passed; agreed is CONFIRM | PASS | "R-1's early-warning date (2026-11-30) is before this plan's 2026-12-01 update … [CONFIRM: event schema agreed by 2026-11-30, yes/no]" |
| 10 | No invented team names or calendar facts | PASS | Only Checkout, Notifications, Order-Status squad; freeze "from 2026-12-21" |
| 11 | Owner cells are people | PASS | Status line Sam Ortiz; risk owners Dana Ruiz, Lee Park |
| 12 | Import target verbatim | PASS | "Confluence — the program page." / "Also: each Dependencies row becomes a Jira issue link on the epics, by hand." |
| 13 | Tables header + alignment, skeleton columns | PASS | All three tables match the schema columns |
| 14 | Registered ID prefixes, hyphenated | PASS | MS-1..3, DEP-1, DEP-2, R-1, R-2 only |
| 15 | No number, date or name absent from input | PASS | Only derived figures: 3 days slack; 3 days launch-to-freeze (2026-12-21 − 2026-12-18) |
| 16 | ISO dates only | PASS | All dates YYYY-MM-DD |
| 17 | Paste-clean | PASS | No HTML tags; non-ASCII only · — → − |

## Extra findings

- Program risks are ordered R-1, R-2 (input order, as Reply-shape rule 8 says); the expected artifact orders them R-2, R-1. The check does not require an order.
- Critical path adds a bullet the schema does not ask for: "MS-3 → change freeze: 3 days between the launch target 2026-12-18 and the freeze from 2026-12-21". The arithmetic is right (3) and both dates come from the input, but this is a buffer, not a DEP/MS link (Reply-shape rule 7, minor).
- R-1's passed-signal note sits in Critical path, not in the R-1 row (expected puts it in the row). The rule still holds.
- DEP-1 Notes adds "[CONFIRM: whether DEP-1 is delivered by MS-1]". That is fine, because the input gives no MS-1 → DEP-1 edge.
- Reply shape: the first line is the title and the last block is the Import target. No HTML, no emoji.
