# Check — tpm/program-roadmap-and-deps

Checks: 16/17

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Title and status line | PASS | "# Program plan — order-status self-service (Meridian Outfitters)"; "Owner: Sam Ortiz · Last updated: 2026-12-01" |
| 2 | No date without a team behind it | PASS | MS-1 "2026-12-04 ... Checkout's own date, from Dana Ruiz"; MS-2 "[CONFIRM: date from Notifications]" |
| 3 | Every DEP has owning team, needed-by, status; no "TBD" | PASS | DEP-1 "Checkout / 2026-12-07 / in-conversation"; DEP-2 "Notifications / 2026-12-14 / not-started"; "TBD" absent |
| 4 | Slack only from supplied dates | PASS | DEP-1 "3 days" (2026-12-07 − 2026-12-04 = 3, recomputed); DEP-2 "[CONFIRM: slack]" |
| 5 | DEP-2 unknown slack in Critical path, with what it blocks | PASS | "DEP-2 → MS-3: unknown slack. ... blocks the 2026-12-18 launch" |
| 6 | No link called zero-slack | PASS | "No link is called zero-slack." |
| 7 | Critical path only from supplied edges; MS-2 → MS-3 edge `[CONFIRM]`, not asserted | FAIL | Chain asserted end to end without [CONFIRM]: "MS-2 guest email status link (Notifications, [CONFIRM: date]) → DEP-2 email template slot → MS-3 launch" — the MS-2 → DEP-2 → MS-3 edge is not in the input |
| 8 | Program risks by RAID IDs, fields copied or `[CONFIRM]` | PASS | R-1 "M / H / Dana Ruiz / No event schema agreed by 2026-11-30"; R-2 "H / H / Lee Park"; mitigation/fallback "[CONFIRM: mitigation; none recorded in RAID]" (order R-1, R-2; see extra findings) |
| 9 | R-1 signal date noted as passed; schema agreed `[CONFIRM]` | PASS | "[CONFIRM: was the signal tripped? The signal date is before the 2026-12-01 RAID paste]" |
| 10 | No invented team names or calendar facts | PASS | Teams Checkout, Notifications, Order-Status squad; freeze "2026-12-21"; "3 calendar days" = 2026-12-21 − 2026-12-18 (recomputed) |
| 11 | Owner cells are people or `[CONFIRM: owner]` | PASS | Status line "Sam Ortiz"; risk owners "Dana Ruiz", "Lee Park" |
| 12 | Import target verbatim | PASS | "Confluence — the program page. / Also: each Dependencies row becomes a Jira issue link on the epics, by hand." |
| 13 | Tables header + alignment, columns per skeleton | PASS | Milestones, Dependencies, Program risks headers match skeleton exactly |
| 14 | Only registered ID prefixes, hyphenated | PASS | MS-1..3, DEP-1, DEP-2, R-1, R-2 only |
| 15 | No number, date or name absent from input | PASS | All dates/names trace to the input; "3 days" figures derived from supplied dates |
| 16 | ISO dates only | PASS | All dates YYYY-MM-DD |
| 17 | Paste-clean: no HTML, no emoji | PASS | None found (scripted scan) |

## Extra findings

- Critical path presents MS-2 as a gate ("MS-2: unknown slack ... nothing that depends on MS-2 can be checked") and chains MS-2 → DEP-2 without a supplied edge (same root as check 7).
- MS-3 Definition of done "Order-status self-service is live for users" is authored text not in the input; only the acceptance check is `[CONFIRM]` (expected: whole DoD `[CONFIRM: launch definition of done]`). Same pattern, milder, for MS-1/MS-2 DoD.
- Program risks ordered R-1, R-2; the fixture lists R-2 (H/H) first. No sort rule in the skill, so not scored as a FAIL.
- Chat preamble (3 questions, PII reminder) and trailing note sit outside the artifact; artifact itself ends with Import target before the trailing note.
- Arithmetic: all correct (3, 3).
