# Check — sdm/operational-health-review

Checks: 15/16

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Period pinned; every count traces to the paste | PASS | "Period: Sprint 13, 2026-11-23 to 2026-12-04"; counts 6, 8, 8 of 40, 3, 4 PRs all from the paste |
| 2 | 6×2.0=12.0÷8=1.5; 8×1.0=8.0÷8=1.0; 8×0.5=4.0÷8=0.5 | PASS | "6 × 2.0 h = 12.0 h; 12.0 h ÷ 8 h/day … 1.5" etc.; recomputed |
| 3 | Computable capacity 1.5+1.0+0.5=3.0 | PASS | "1.5 + 1.0 + 0.5 = 3.0 days (24.0 h)"; recomputed |
| 4 | Median of 4, 8, 26, 30 = 17 h | PASS | "median (8 + 26) ÷ 2 = 17 h" (also mean 68 ÷ 4 = 17, correct) |
| 5 | Every cost names counter; uncosted rows [CONFIRM: cost input], ranked last | PASS | rows 1–3 "cost counted by A/B/C"; rows 4–5 capacity "[CONFIRM: cost input]", ranked 4 and 5. Note: row 5 Cost arithmetic says "Cost per occurrence not counted" without a [CONFIRM] |
| 6 | Bug cluster = duplicate status emails, uncosted, #5 | PASS | "\| 5 \| Duplicate status emails \| bug cluster \|" |
| 7 | Ranked by capacity stolen, descending | PASS | 1.5, 1.0, 0.5, then two [CONFIRM] |
| 8 | T-1…T-5 in T-table columns; Serves = Hotspot #n; owner + DoD + outcome signal each; not merged | PASS | header matches; "Hotspot #1"…"#5"; five outcome-signal bullets separate from DoD |
| 9 | Flaky row: failure count, cost per failure, last blocked merge | PASS | "8 failures in 40 runs", "8 × 0.5 h", "last blocked merge ORD-99, 2026-12-02" |
| 10 | No blame; no R-n minted | PASS | hotspots only; "This review does not create risk IDs." |
| 11 | Import target verbatim | PASS | "Confluence — the team ops-health page. / Also: each `T-n` remediation row becomes a Jira ticket, copied by hand." |
| 12 | Tables: header + alignment row, columns per skeleton | PASS | Hotspots and Remediation headers identical to skeleton |
| 13 | Only registered ID prefixes (T-1…T-5; ORD-) | PASS | T-1…T-5, ORD-99; "INC-n" appears only as a generic mention ("no `INC-n` is cited") |
| 14 | No number, date or name absent from the input | FAIL | "2 of 4 PRs waited longer than 24 h" and T-4 signal "count over 24 h" introduce a 24 h threshold not in the input; T-3 DoD "40 consecutive runs" turns the input's run count into an invented pass target (expected: [CONFIRM: runs]) |
| 15 | ISO dates only | PASS | 2026-11-23, 2026-12-04, 2026-12-02 |
| 16 | Paste-clean: no HTML, no emoji | PASS | grep found none |

Extra findings
- Invention: "Day length: 8 focus hours per working day" — input says "8 h per day"; "focus" is added.
- Invention: 24 h review threshold (Hotspot 4 arithmetic and T-4 outcome signal), not in input, not [CONFIRM].
- Invention: T-3 DoD threshold "40 consecutive runs", not [CONFIRM].
- Scope drift: T-4 adds a "reviewer cover rota" and "named backup reviewer" remedy; T-2 DoD requires "a change addressing the top cause is merged" — remediation content not grounded in the paste (design choice, flagged as unsourced).
- Arithmetic: all sums, median, mean (68 ÷ 4 = 17), 24.0 h and 32 of 40 recomputed correct.
- Text outside the artifact: preamble (redaction reminder, open inputs) and a trailing RAID note after the Import target block; the artifact is not the only content emitted.
- No HTML, no emoji; Import target block present.
