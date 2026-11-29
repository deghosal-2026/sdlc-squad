# Check — sdm/sprint-retro

Checks: 16/19

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Window pinned: two sprints, numbers and dates from input | PASS | "Sprint 13 (2026-11-23 to 2026-12-04) and Sprint 14 (2026-12-07 to 2026-12-18)" |
| 2 | Done days 7.0 and 7.0 | PASS | "2d + 1d + 3d + 1d = 7d"; "2d + 2d + 1d + 2d = 7d" |
| 3 | Committed 15.0; completion 7.0 ÷ 15.0 = 0.47 | PASS | "5d (2d + 2d + 1d) + US-1 8d + flaky-test fix 2d = 15d"; "7d ÷ 15d = 46.7%" (equivalent) |
| 4 | Sprint 14 done 7.0 + carried 8.0 = 15.0 = committed | FAIL | reconciliation never written; only "US-1 was 8d of the 15d commitment" and "46.7% of committed days" |
| 5 | Sprint 13 carried 2 + 2 + 1 = 5.0 | PASS | "3 stories, 5d (ORD-101, ORD-102, ORD-103)"; Committed cell "5d (2d + 2d + 1d)" |
| 6 | ORD-110 in review and carried, never counted done | PASS | "I count it as carry-over, not done"; "1 story, 8d (ORD-110, US-1, in review)" |
| 7 | Reopen rate as division: 2 ÷ 4 = 0.50; 1 ÷ 4 = 0.25 | PASS | "2 reopened ÷ 4 done = 50%"; "1 reopened ÷ 4 done = 25%" |
| 8 | Sprint 13 commitment [CONFIRM], never estimated | PASS | "[CONFIRM: Sprint 13 plan not available]" |
| 9 | Every went-well / hurt row cites ticket keys; every key in input | FAIL | last hurt row: Tickets "none" ("Interrupts weren't logged …") |
| 10 | T-n actions: owner + DoD + destination sprint, each addressing a hurt row | PASS | T-1…T-4 each "[CONFIRM: owner]", DoD, "Next sprint's debt-buffer"; each maps to a hurt row (T-4 has four actions, not three) |
| 11 | Every carried item dispositioned (ORD-101…103, ORD-110) | PASS | "`ORD-110` … re-committed to the next sprint"; "`ORD-101`, `ORD-102`, `ORD-103` … closed, done in Sprint 14" |
| 12 | No blame; no interrupts claimed; no cause claimed for US-1 carry | FAIL | no blame and no interrupts claimed, but T-2 "Agree a size threshold above which an item goes to PMT to be split", addressing "US-1 single 8d item carried over", and hurt row "8d of the 15d commitment (53.3%) in one item" treat item size as the cause of the carry. The export gives no cause |
| 13 | Next sprint not numbered | PASS | "Next sprint's debt-buffer [CONFIRM: sprint number and dates]" |
| 14 | Import target verbatim | PASS | "Confluence — the team retro page. / Also: each `T-n` action item becomes a Jira ticket, copied by hand." |
| 15 | Tables: header + alignment row, columns per skeleton | PASS | all three headers match skeleton |
| 16 | Only registered ID prefixes | PASS | US-1, T-1…T-4, ORD- keys from export |
| 17 | No number, date or name absent from input | PASS | 46.7%, 80%, 37.5%, 53.3%, 33.3% derived; recomputed correct |
| 18 | ISO dates only | PASS | all dates YYYY-MM-DD |
| 19 | Paste-clean: no HTML, no emoji | PASS | grep found none |

Extra findings
- Cause implied: T-2 (size threshold and PMT split) presupposes the 8d size caused the US-1 carry (see check 12).
- Unsourced inference: "The carry-over didn't grow" (went-well row); the export shows sizes held, but nothing about growth beyond that.
- Extra metric row "Interrupts / unplanned work" and an extra hurt row about unlogged interrupts with no ticket (check 9). This is meta-observation, not data.
- Carry-over disposition for ORD-101…103 reads "closed, done in Sprint 14", outside the skeleton vocabulary "[re-committed / deferred / dropped]"; extra bullet "Any other Sprint 13 work still open: [CONFIRM …]".
- Arithmetic: 7, 7, 15, 7/15 = 46.7%, 4/5 = 80%, 3/8 = 37.5%, 8/15 = 53.3%, 5/15 = 33.3% recomputed correct.
- Text outside the artifact: preamble and a trailing "Read-back" paragraph after the Import target block.
- No HTML, no emoji; Import target block present.
