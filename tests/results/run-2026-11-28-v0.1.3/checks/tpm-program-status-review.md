# Check — tpm/program-status-review

Checks: 13/17

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Header: review date, period, cadence `[CONFIRM]`, overall, `[CONFIRM: evidence]` count 1 matching | PASS | "Review date 2026-12-18 · Period 2026-12-04 (previous review) to 2026-12-18 · Cadence [CONFIRM: bi-weekly or monthly] · Overall [CONFIRM: ...; if used, Red ...] · [CONFIRM: evidence] rows: 1" — only MS-2 status is [CONFIRM: evidence] |
| 2 | Evidence predates review date or `[CONFIRM: evidence]`; no fourth rating; closed item reads "closed" | PASS | Evidence dated 2026-12-01/04/16; MS-2 "[CONFIRM: evidence]"; R-1 Status "Closed" |
| 3 | Fixed definitions: MS-1 Green; R-2 Yellow; DEP-2 Red; MS-3 Red | FAIL | R-2 rated "Red" ("The risk has happened"), not Yellow; it has a named mitigation owner, so the Red definition does not apply. MS-1 Green, DEP-2 Red, MS-3 Red correct |
| 4 | No named open risk Red (all have mitigation owners); R-1 "closed", not re-rated | FAIL | R-2 Status "Red" although "Lee Park is the named mitigation owner"; skill also says "Does not ... re-rate risks". R-1 "Closed" correct |
| 5 | R-2 evidence cites RAID 2026-12-01 and review 2026-12-04 (mitigation open) | FAIL | Cites "[RAID 2026-12-01; period update]"; "mitigation open [review 2026-12-04]" absent |
| 6 | Deltas trace to 2026-12-04 review; others "new since last review" | PASS | "Green → Green", "Yellow → Red", "Yellow → Closed"; others "Not rated at the 2026-12-04 review; first rating here" (wording differs, rule holds) |
| 7 | R-2 realised is an ask to the RAID log, not a new ID | PASS | "RAID log proposals: (a) R-2 has happened, so propose recording it as an issue, I-n [CONFIRM: I-n from the RAID log]" |
| 8 | Every ask has owner, needed-by, cost | PASS | All six asks have owner (name or [CONFIRM]), "[CONFIRM: date...]", and a cost cell |
| 9 | Overall no greener than reddest critical-path item | PASS | "if used, Red, because MS-3 on the critical path is Red" |
| 10 | No ID minted; IDs referenced verbatim | PASS | Only G-1, MS-1..3, DEP-2, R-1, R-2; "I-n" left as [CONFIRM] placeholder |
| 11 | Owners people or `[CONFIRM: owner]` | PASS | "Dana Ruiz", "Lee Park", "Sam Ortiz", "[CONFIRM: owner at Notifications]", "[CONFIRM: owner in Order-Status squad]" |
| 12 | Import target verbatim | FAIL | Emitted "Confluence: the program status page for order-status self-service, in space [CONFIRM: Confluence space key]. The review runs from this page." vs "Confluence — the program status page; the review itself runs from it." |
| 13 | Tables header + alignment, columns per skeleton | PASS | Items and Asks headers match skeleton exactly |
| 14 | Only registered ID prefixes, hyphenated | PASS | G-1, MS-1..3, DEP-2, R-1, R-2 (plus ORD-90 Jira key from input) |
| 15 | No number, date or name absent from input | PASS | "two days after its 2026-12-14 needed-by" = 2026-12-16 − 2026-12-14 (recomputed); "412/month" from input |
| 16 | ISO dates only | PASS | All YYYY-MM-DD |
| 17 | Paste-clean: no HTML, no emoji | PASS | None found (scripted scan) |

## Extra findings

- R-2 re-rated Red on a "risk has happened" rationale that is not one of the skill's fixed definitions (root of checks 3 and 4).
- Asks table adds three asks beyond the expected (commit DEP-2 dates, set G-1 target, confirm cadence); each has owner/by/cost, no invented facts.
- R-1 evidence "You closed it this period" attributes the closure to the user; the input says only "R-1 closed".
- Header adds "Program owner Sam Ortiz" and a separate Objective line; not in the skeleton's header line but not contradicting it.
- Preamble claims "You said to go ahead" — not in the fixture input (harness context, outside the artifact).
- Arithmetic: "14 days earlier" (2026-12-18 − 2026-12-04) and "two days" correct.
