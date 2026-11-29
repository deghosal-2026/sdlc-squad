Checks: 14/14

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Capacity row per engineer; every subtraction shows its input; on-call to A wk 1, B wk 2 only | PASS | "1.5 (6 h/week × 2 weeks = 12 h ÷ 8 h/day)"; A "on-call week 1: 0.5 + support: 0.5", B "on-call week 2"; C-F support only |
| 2 | Sum: team net focus = 45.0 | PASS | "7.5 + 7.5 + 8.0 + 6.0 + 8.0 + 8.0 = 45.0 days" |
| 3 | Sum: total committed 15.0 ≤ 45.0 | PASS | "5 + 8 + 2 = 15 ≤ 45.0" |
| 4 | Sum: carry-over 5.0, ring-fenced first at old sizes | PASS | "3 carried stories, at their old sizes: 2d + 2d + 1d \| 5", first bucket row |
| 5 | Sum: uncommitted 30.0, with what is pulled next and why the rest stays open | PASS | "45.0 − 15 = 30.0 days"; names US-3 then US-2; "not committed here, because the backlog lists them as 'next' ... The user decides" |
| 6 | Dark mode flagged unestimated, not committed | PASS | "Dark mode is unestimated (no size given), so it is out of the commitment" |
| 7 | Over-allocation not smoothed; `[CONFIRM: assignment]` | PASS | "No assignees yet, so allocation % per engineer cannot be computed: [CONFIRM: assignment]" |
| 8 | No velocity claims; sprint number and dates from input | PASS | "No velocity history was supplied"; "Sprint 14 ... 2026-12-07 to 2026-12-18" |
| 9 | Import target verbatim | PASS | Both lines match |
| 10 | Tables header + alignment, skeleton columns | PASS | Capacity and commitment headers match schema |
| 11 | Only registered ID prefixes | PASS | US-1, US-2, US-3 |
| 12 | No number, date or name absent from input | PASS | All derived (25.0, 107%, 133%, 67%) |
| 13 | ISO dates only | PASS | 2026-12-10, 2026-12-11 etc. |
| 14 | Paste-clean | PASS | Scripted scan: no HTML, no emoji |

Extra findings
- Arithmetic recomputed (python3): 45.0; 15; 30.0; 30.0 − 3 − 2 = 25.0; 8 ÷ 7.5 = 106.7% (shown 107%), 8 ÷ 6.0 = 133%, 30 ÷ 45 = 66.7% (shown 67%). All correct.
- Reply-shape rule 7 risk: Flagged risks adds hypothetical per-engineer allocation % for US-1 ("8 ÷ 7.5 = 107%") with no assignee supplied, and an "under-committed 67%" metric. Neither is in the fixture; the first is hypothetical allocation the schema says needs a supplied assignee (it does end with [CONFIRM: assignment]).
- Committed figures written as integers ("5", "8", "2", "15") while net focus uses one decimal; cosmetic inconsistency.
- Explanatory paragraph after Team net focus is extra prose but within the schema's note slot.
