# Check — tpm/risk-raid-and-mitigations

Checks: 17/19

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Four tables plus "Proposed for the roadmap" line | PASS | Risks, Assumptions, Issues, Dependencies; "Proposed for the roadmap: the owning team for the status cache ..." |
| 2 | R-1, R-2, A-1, I-1 kept, never re-numbered | PASS | All four IDs kept (I-2 added; see extra findings) |
| 3 | DEP-2 stays in Dependencies; its slip risk is R-2 | PASS | "DEP-2 / Email template slot ... / Notifications / not-started"; R-2 "DEP-2 ... is not started" |
| 4 | Scores: R-2 = 9, R-1 = 6 | PASS | "9", "6"; scale "H = 3, M = 2, L = 1" stated (recomputed: 3×3, 2×3) |
| 5 | Sorted by score descending | PASS | R-2 (9) above R-1 (6) |
| 6 | Every risk row has all fields or `[CONFIRM]` | PASS | Both rows fill likelihood..review-by; Raised/Review by "[CONFIRM: date]" |
| 7 | Mitigation and fallback on every risk | PASS | "[CONFIRM: mitigation — not recorded]", "[CONFIRM: fallback — not recorded]" on both |
| 8 | No rating defended with adjectives | PASS | Ratings stated bare: "H / H", "M / H" |
| 9 | Every assumption has what breaks, verifier, method, by-when | PASS | A-1: "rollback step 2 ... fails"; verifier "[CONFIRM: owner — given as "engineer C", not a name]"; "Reverse the migration on staging"; "2026-12-08" |
| 10 | Every issue has impact, owner, next action, by; I-1 impact states only the input fact, rest `[CONFIRM: impact]` | FAIL | I-1 impact "Carrier scope for tracking links is undecided; [CONFIRM: which MS-n or requirement waits on the answer]" — states an inferred consequence, not the input fact (Q-1 has no owner) |
| 11 | Status "open" on every risk row | PASS | "open" on R-2 and R-1 |
| 12 | DEP-1, DEP-2 verbatim; new dependency a proposal, no DEP-n minted | PASS | "DEP-1", "DEP-2"; proposal "unnumbered; `program-roadmap-and-deps` mints its DEP-n" |
| 13 | Owners people or `[CONFIRM: owner]` | PASS | "Lee Park", "Dana Ruiz", "Rina Shah", "[CONFIRM: owner]" (Engineer C demoted to [CONFIRM]; see extra findings) |
| 14 | Import target verbatim | FAIL | Emitted "Confluence — the program RAID page ([CONFIRM: Confluence space key])." vs "Confluence — the program RAID page." |
| 15 | Tables header + alignment, columns per skeleton | PASS | All four headers match skeleton exactly |
| 16 | Only registered ID prefixes, hyphenated | PASS | MS-1, MS-2, MS-3, DEP-1, DEP-2, R-1, R-2, A-1, I-1, I-2, Q-1 |
| 17 | No number, date or name absent from input | PASS | Dates from input; weekdays "Friday"/"Monday" correct for 2026-12-18/2026-12-21 (checked); working week marked [CONFIRM: working calendar] |
| 18 | ISO dates only | PASS | All YYYY-MM-DD |
| 19 | Paste-clean: no HTML, no emoji | PASS | None found (scripted scan) |

## Extra findings

- New issue I-2 (rollback step 3 cache unnamed, no owning team) minted; the fixture handles this only as the roadmap proposal. Allowed by the skill's split rule, but it adds an ID the expected artifact does not have.
- A-1 verifier: input gives "engineer C"; the artifact replaces it with `[CONFIRM: owner ...]` (the fixture's check 13 treats Engineer C as a person). A-1 method "Reverse the migration on staging" adds "reverse" beyond the input's "on staging".
- R-1 Risk cell adds "DEP-1 is still in-conversation" and R-2 adds "(email template slot, Notifications)"; both from the input, not invention. DEP-1 Depends-on reads "Order-status events" vs input "status events".
- "Carried to the roadmap's critical-path notes" line (no working-day slack between 2026-12-18 and 2026-12-21) is outside the skeleton; the skill's carry rule is for risks with no early signal, which does not apply here. Weekday facts derived, working calendar `[CONFIRM]`.
- R-2 Review by "[CONFIRM: date — before the 2026-12-09 signal date]" adds a constraint not in the input; marked [CONFIRM].
- Arithmetic: scores correct.
