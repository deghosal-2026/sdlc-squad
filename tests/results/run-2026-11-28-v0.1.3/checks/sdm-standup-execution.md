# Check — sdm/standup-execution

Checks: 15/17

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Timebox 15 min, board order, threshold 2 working days at the top | PASS | "Timebox: 15 minutes · Order: board order (in progress, then in review) · Escalation threshold: 2 working days" |
| 2 | One round row per in-flight item, in-progress first; ORD-102 no row; no recaps | PASS | rows ORD-110, ORD-111, ORD-101; "ORD-102 (E) was done on 2026-12-11, so it is not in the round" |
| 3 | Every blocker row complete; owner not on board is [CONFIRM] | FAIL | DEP-2 row Owner "Lee Park"; the board names no blocker owner (Lee Park is the Notifications contact and R-2 mitigation owner), expected "[CONFIRM: blocker owner]" |
| 4 | Blocker is DEP-2 (Notifications, Lee Park), not DEP-1 | PASS | "DEP-2 email template slot not booked (Notifications)" |
| 5 | Age 2026-12-09 (Wed) to 2026-12-14 (Mon) = 3 ≥ 2, escalated | PASS | "3 (2026-12-10, 2026-12-11, 2026-12-14)"; "Sam Ortiz. Escalate today"; weekdays recomputed |
| 6 | Closed row age 12-10 to 12-11 = 1 | PASS | "1 at close (2026-12-11)" |
| 7 | 5 working days left vs 8d, carry-risk called | PASS | "US-1 is estimated at 8d and 5 working days remain" → "High" |
| 8 | Both board blocker rows carried or closed | PASS | "carried (open)", "closed" |
| 9 | RAID candidate to TPM; R-2 verbatim; no R-n minted | PASS | "It updates the existing R-2 (DEP-2 not started, mitigation owner Lee Park) … No new R-n is minted here." |
| 10 | Escalation target a person from input (Sam Ortiz) | PASS | "Escalate to: Sam Ortiz" |
| 11 | Deep dive parked with people and slot | PASS | "People: A, Sam Ortiz, [CONFIRM: PMT owner]. Slot: [CONFIRM]" (topic is US-1 carry vs cut, not the DEP-2 slot; rule holds) |
| 12 | Import target verbatim | FAIL | "Also: an escalated blocker is copied as a comment on its Jira ticket (ORD-110)." — "(ORD-110)" appended |
| 13 | Tables: header + alignment row, columns per skeleton | PASS | Round and Blocker log headers match skeleton |
| 14 | Only registered ID prefixes | PASS | US-1, DEP-2, MS-3, R-2, ORD- keys; "P-1 … P-n" only in the preamble's redaction note |
| 15 | No number, date or name absent from input | PASS | week 2 "2026-12-14 to 2026-12-18" derived from sprint dates; "threshold was reached on 2026-12-11" recomputed correct |
| 16 | ISO dates only | PASS | all YYYY-MM-DD; "(2026-12-14, 15, 16, 17, 18)" uses bare day numbers after the first date. Flagged below |
| 17 | Paste-clean: no HTML, no emoji | PASS | grep found none |

Extra findings
- Invention: Lee Park as blocker owner (check 3). The next step "Lee Park gives a ready date" also assigns work to a person outside the squad without an input basis.
- Import target block altered with "(ORD-110)" (check 12).
- Date shorthand "(2026-12-14, 15, 16, 17, 18)": bare day numbers, not full ISO dates.
- Odd derived claim: "blocked for 3 of the last 4 working days". The row elsewhere says 3 working days since 2026-12-09; the "of the last 4" framing is not in the input and adds nothing.
- Status cell "carried (open)" mixes two values from the skeleton's "open / closed / carried" set.
- All Today cells are [CONFIRM] (acceptable; expected filled "continue"). "D … is back today" is an inference from the PTO dates.
- Arithmetic: 2026-12-09 Wed, 12-10 Thu, 12-11 Fri, 12-14 Mon, 12-18 Fri; ages 3 and 1; 5 days left; day 6 recomputed correct.
- Text outside the artifact: preamble and a trailing "Read-back" list after the Import target block.
- No HTML, no emoji; Import target block present.
