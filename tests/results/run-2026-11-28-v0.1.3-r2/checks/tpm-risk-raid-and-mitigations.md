# Check — tpm/risk-raid-and-mitigations

Checks: 17/19

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Four tables plus "Proposed for the roadmap" line | PASS | Risks, Assumptions, Issues, Dependencies; "Proposed for the roadmap: the status cache purged …" |
| 2 | IDs R-1, R-2, A-1, I-1 kept | PASS | All four present, unrenumbered |
| 3 | DEP-2 in Dependencies; slip risk is R-2 | PASS | "DEP-2 / Email template slot (blocks MS-3)"; "R-2 / DEP-2 not started" |
| 4 | Scores H=3, M=2, L=1: 9 and 6 | PASS | R-2 "9", R-1 "6" (recomputed 3×3=9, 2×3=6) |
| 5 | Sorted by score descending | PASS | R-2 row above R-1 |
| 6 | Every risk row has all fields or CONFIRM | PASS | Both rows fill all 12 columns; Raised/Review by "[CONFIRM: date]" |
| 7 | Mitigation and fallback on every risk | PASS | "[CONFIRM: mitigation] / [CONFIRM: fallback]" on both |
| 8 | No rating defended with adjectives | PASS | Ratings are bare H/M |
| 9 | Every assumption has what breaks, verifier, method, by-when | FAIL | Verifier "[CONFIRM: owner — input names "engineer C"]". The input gives the verifier ("verified by engineer C") and the run swapped it for a placeholder |
| 10 | I-1 impact states only the input fact, rest CONFIRM | FAIL | Impact cell is only "[CONFIRM: impact]". The input fact (Q-1 has no owner) is not stated in Impact |
| 11 | Status "open" on every risk | PASS | Both "open" |
| 12 | DEP-1/DEP-2 verbatim; new dep a proposal, no DEP-n minted | PASS | "DEP-1", "DEP-2"; proposal "unnumbered; `program-roadmap-and-deps` mints its DEP-n" |
| 13 | Owners people or CONFIRM | PASS | Lee Park, Dana Ruiz, Rina Shah, "[CONFIRM: owner …]"; no team names |
| 14 | Import target verbatim | PASS | "Confluence — the program RAID page." |
| 15 | Tables header + alignment, skeleton columns | PASS | All four tables match the skeleton |
| 16 | Registered ID prefixes | PASS | MS-1, MS-2, MS-3, DEP-1, DEP-2, R-1, R-2, A-1, I-1, Q-1 |
| 17 | No number, date or name absent from input | PASS | All dates and names from input |
| 18 | ISO dates only | PASS | All YYYY-MM-DD |
| 19 | Paste-clean | PASS | No HTML; non-ASCII only — |

## Extra findings

- The R-1 signal cell adds "[CONFIRM: has this signal fired? Its date is before the 2026-12-01 update]". The fact is correct (2026-11-30 < 2026-12-01) and is not invention.
- The Dependencies "Depends on" cells add "(blocks MS-2)" / "(blocks MS-3)". These come from the input but are not verbatim names (minor).
- The Risk cells omit the milestone dates the expected artifact adds ("blocks MS-3 (2026-12-18)"). That is not required.
- The proposal line adds a condition the input does not give: "mints its DEP-n if the cache sits with a team outside the program". Minor.
- Reply shape: the first line is the title and the last block is the Import target. No HTML, no emoji.
