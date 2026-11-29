Checks: 12/16

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Period pinned; every count traces to the paste | PASS | Title "2026-11-23 to 2026-12-04"; counts 6, 8, 8 of 40, 3 tickets, 4 PRs all from the paste |
| 2 | Sum: 12.0 h ÷ 8 = 1.5; 8.0 h ÷ 8 = 1.0; 4.0 h ÷ 8 = 0.5 | PASS | "6 × 2.0 h = 12.0 h; 12.0 h ÷ 8 h per day = 1.5 days", "8 × 1.0 h = 8.0 h ... = 1.0 day", "8 × 0.5 h = 4.0 h ... = 0.5 days" |
| 3 | Sum: computable capacity stolen 1.5 + 1.0 + 0.5 = 3.0 days | FAIL | No total line anywhere in the artifact; Hotspots table ends at row 5 with no sum |
| 4 | Sum: median turnaround (8 + 26) ÷ 2 = 17 h | FAIL | Review row gives only "4 PRs: 26 h, 4 h, 30 h, 8 h"; no median computed; T-5 baseline "26 h, 4 h, 30 h, 8 h" |
| 5 | Every cost names who counted it; uncosted rows `[CONFIRM: cost input]`, ranked last | PASS | "cost counted by A/B/C"; rows 4 and 5 "[CONFIRM: cost input]" and ranked 4-5 |
| 6 | Bug cluster "duplicate status emails", cost not counted, ranked last (#5) | FAIL | Ranked 4: "\| 4 \| Duplicate status emails \| bug cluster \|"; review turnaround is #5 |
| 7 | Ranked by capacity stolen, descending | PASS | 1.5, 1.0, 0.5, then two [CONFIRM: cost input] |
| 8 | T-1 … T-5 in T-table columns; Serves = Hotspot #n; owner + DoD + outcome signal each; DoD and signal not merged | FAIL | Columns, Serves and owners correct, but T-2 DoD "Escalation count in the support queue export at or below [CONFIRM: target] over the watch period" is the outcome signal (same measure, same source, same watch period), so DoD and signal are merged |
| 9 | Flaky row names failure count, cost per failure, last blocked merge | PASS | "8 of 40 runs", "8 × 0.5 h", "last blocked merge ORD-99, 2026-12-02" |
| 10 | No blame; no R-n minted | PASS | No person named as a cause; no R- IDs |
| 11 | Import target verbatim | PASS | "Confluence — the team ops-health page." / "Also: each `T-n` remediation row becomes a Jira ticket, copied by hand." |
| 12 | Tables have header + alignment rows, skeleton columns | PASS | Both tables match the skeleton headers exactly |
| 13 | Only registered ID prefixes, hyphenated | PASS | T-1 … T-5, ORD-99 only |
| 14 | No number, date or name absent from input | PASS | All figures from paste or derived (12.0 h, 8.0 h); gaps marked [CONFIRM] |
| 15 | ISO dates only | PASS | 2026-11-23, 2026-12-04, 2026-12-02 |
| 16 | Paste-clean | PASS | Scripted scan: no HTML tags, no emoji |

Extra findings
- Arithmetic recomputed (python3): 1.5, 1.0, 0.5 correct; median of 4, 8, 26, 30 = 17.0 h (not shown in artifact).
- Reply shape: first line is the `#` title, last block is Import target; no violation.
- "Depends on" is `[CONFIRM: dependency]` on all five rows where the input implies none; acceptable placeholder, not invention.
- T-5 adds a "set a threshold" scope ("Threshold written on the team ops-health page"); not in the input but framed as an action with [CONFIRM: threshold], no invented value.
