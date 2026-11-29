Checks: 17/17

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Timebox, board order, threshold stated at top | PASS | "Timebox: 15 minutes · Order: board order · Escalation threshold: 2 working days" |
| 2 | One round row per in-flight item, in-progress first; ORD-102 no row; no recaps | PASS | Rows ORD-110, ORD-111, ORD-101 in that order; no ORD-102 row; Today cells are "[CONFIRM: what moves today]", no recap |
| 3 | Every blocker row has all fields; owner not on board `[CONFIRM]` | PASS | DEP-2 row Owner "[CONFIRM: blocker owner]"; By "[CONFIRM: by when]"; all columns filled |
| 4 | Blocker is DEP-2 (Notifications, Lee Park) | PASS | "DEP-2 email template slot not booked (Notifications, contact Lee Park)" |
| 5 | Sum: 2026-12-09 (Wed) to 2026-12-14 (Mon) = 3 working days ≥ 2, escalated | PASS | "3 (2026-12-10, 2026-12-11, 2026-12-14). Over the 2-day threshold"; Escalate to "Sam Ortiz" |
| 6 | Sum: closed row 2026-12-10 to 2026-12-11 = 1 | PASS | "1 (closed 2026-12-11)" |
| 7 | Sum: 5 working days left vs est. 8d, carry-risk called | PASS | "Yes. US-1 is est. 8d. 5 working days remain including today (2026-12-14 to 2026-12-18)" |
| 8 | Both blocker rows carried or closed | PASS | Status "carried" and "closed" |
| 9 | RAID candidate to TPM; R-2 verbatim; no R-n minted | PASS | "an update to the existing R-2 (DEP-2 not started ...)"; "This standup mints no new ID." |
| 10 | Escalation target a person from input | PASS | "Sam Ortiz" |
| 11 | Deep dive parked with people and slot | PASS | "A, Sam Ortiz, Lee Park — [slot: CONFIRM]" |
| 12 | Import target verbatim | PASS | Both lines match |
| 13 | Tables header + alignment, skeleton columns | PASS | Round and Blocker log headers match skeleton |
| 14 | Only registered ID prefixes | PASS | US-1, DEP-2, MS-3, R-2, ORD- keys |
| 15 | No number, date or name absent from input | PASS | "week 2 (2026-12-14 to 2026-12-18)" and "3 of the 6 sprint days" derived correctly |
| 16 | ISO dates only | PASS | All YYYY-MM-DD |
| 17 | Paste-clean | PASS | Scripted scan: no HTML, no emoji |

Extra findings
- Weekdays and working-day ages recomputed (python3): 12-09 Wed, 12-14 Mon, 12-18 Fri; DEP-2 age 3; ORD-102 age 1; days remaining incl. today 5; sprint days through 12-14 = 6; PTO days 2 of 5 before today. All correct.
- Skill step 4 says an escalated row has "escalation target and by-when filled"; the DEP-2 row's By is "[CONFIRM: by when]" although the input gives "needed by 2026-12-14". Not invention, but the by-when is not filled as the skill asks.
- ORD-102 closed row Owner "[CONFIRM: blocker owner]" where the expected uses F ("closed 2026-12-11 by F"); conservative, defensible.
- Extra prose not in the skeleton: the line under the threshold header (holiday-calendar CONFIRM, "B has no item on the board") and the note above the Blocker log ("Yesterday's blocker log was not supplied"). Reply-shape rule 7 borderline; both are factual or [CONFIRM].
- "The R-2 signal ... has fired" is an inference from "open since 2026-12-09" and "status not-started"; supported by the input.
