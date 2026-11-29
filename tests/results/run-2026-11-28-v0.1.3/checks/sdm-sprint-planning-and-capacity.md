# Check — sdm/sprint-planning-and-capacity

Checks: 14/14

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Capacity row per engineer; every subtraction shows input; on-call to A wk 1, B wk 2 only | PASS | "1.5 (6 h/week × 2 weeks = 12 h ÷ 8 h/day)"; A "on-call week 1: 0.5", B "on-call week 2: 0.5", C–F support only |
| 2 | Team net focus = 45.0 | PASS | "7.5 + 7.5 + 8.0 + 6.0 + 8.0 + 8.0 = 45.0 days"; recomputed |
| 3 | Total committed 15.0 ≤ 45.0 | PASS | "5.0 + 8.0 + 2.0 = 15.0 ≤ 45.0" |
| 4 | Carry-over 5.0, ring-fenced first at old sizes | PASS | "3 carried stories, old sizes kept (2 + 2 + 1) \| 5.0"; "The carry-over is committed first, at the old sizes" |
| 5 | Uncommitted 30.0, what is pulled next (US-3, US-2), why the rest stays open | PASS | "45.0 − 15.0 = 30.0 days. Next in backlog order are US-3 … and then US-2"; "I have not committed them because you listed them as next … Pulling them in is your call" |
| 6 | Dark mode flagged unestimated, not committed | PASS | "dark mode has no estimate (0 of 1 sizes supplied). It stays out of the commitment" |
| 7 | Over-allocation not smoothed; [CONFIRM: assignment] | PASS | "no assignees were supplied … `[CONFIRM: assignment]`" |
| 8 | No velocity claims; sprint number and dates from input | PASS | "With no velocity history, I cannot check these estimates"; "Sprint 14 … 2026-12-07 to 2026-12-18" |
| 9 | Import target verbatim | PASS | "Confluence — the sprint planning note. / Also: the committed items move into the Jira sprint, by hand." |
| 10 | Tables: header + alignment row, columns per skeleton | PASS | Capacity and Proposed commitment headers match schema |
| 11 | Only registered ID prefixes (US-1, US-2, US-3) | PASS | plus generic "MS-n"/"DEP-n" inside [CONFIRM] |
| 12 | No number, date or name absent from input | PASS | 67%, 107%, 133%, 25.0 are derived from input; recomputed correct |
| 13 | ISO dates only | PASS | 2026-12-07, 2026-12-10, 2026-12-11, 2026-12-18 |
| 14 | Paste-clean: no HTML, no emoji | PASS | grep found none |

Extra findings
- Invented example inside a [CONFIRM]: "for example auth or notification work" as a possible US-1 dependency — not in input.
- Extra content not in the skeleton: a "Sources" paragraph after Capacity and a "Read-back check" list inside Flagged risks (before Import target).
- Uncommitted line uses US-2's upper bound 2.0 ("30.0 − 3.0 − 2.0 = 25.0") instead of carrying [CONFIRM: US-2 estimate]; it says so, and a separate risk notes the 1.0–2.0 range.
- Missing relative to expected: no risk line for D's lowest net focus (6.0) — not a check item.
- Arithmetic: per-row nets 7.5/7.5/8.0/6.0/8.0/8.0, 45.0, 15.0, 30.0, 25.0, 30 ÷ 45 = 67%, 8 ÷ 7.5 = 107%, 8 ÷ 6 = 133% recomputed correct.
- Text outside the artifact: one preamble paragraph.
- No HTML, no emoji; Import target block present.
