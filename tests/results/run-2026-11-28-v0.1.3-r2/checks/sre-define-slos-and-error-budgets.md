# Check — sre/define-slos-and-error-budgets

Checks: 15/15

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Data window pinned; logged-in only; guest volume [CONFIRM] | PASS | "Data window: 2026-11-16 to 2026-12-13"; "Today the route serves logged-in customers only"; "guest volume is unknown" (no `[CONFIRM]` token, but stated as unknown and carried to Q-10) |
| 2 | Every SLI good ÷ valid with a query cell | PASS | SLI-1/2/3 each have Good, Valid and "[CONFIRM: query]" |
| 3 | 99.91%; 99.0% | PASS | "(1,200,000 − 1,080) ÷ 1,200,000 = 1,198,920 ÷ 1,200,000 = 99.91%"; "1,188,000 ÷ 1,200,000 = 99.00%" (recomputed: 99.91%, 99.00%) |
| 4 | Budget 6,000; consumed 18.0%; remaining 4,920; burn 0.18 | PASS | "0.005 × 1,200,000 = 6,000"; "1,080 ÷ 6,000 = 0.18 = 18.0%"; "6,000 − 1,080 = 4,920"; "0.0009 ÷ 0.005 = 0.18" (recomputed) |
| 5 | SLO-1 99.5% sourced to team; attainment beside | PASS | "The team's choice (user input: ...)" with "99.91%" in Measured attainment |
| 6 | SLO-2/3 [CONFIRM: target]; no budget | PASS | Targets "[CONFIRM: target]"; budget cells [CONFIRM]; "No target, so no budget" |
| 7 | No industry standard; no threshold/window invented | PASS | All alert windows/thresholds "[CONFIRM: ...]" |
| 8 | M-3 under Not SLOs; no rollback trigger asserted | PASS | "M-3 ... threshold 0, given by Rina Shah ... Enforced at: [CONFIRM: enforcement point] — no deploy plan or launch checklist supplied" (wording differs from fixture's "[CONFIRM: deploy plan not supplied]"; rule holds) |
| 9 | Policy consults Morgan Diaz; actions [CONFIRM] | PASS | "Morgan Diaz (SDM, capacity)"; "[CONFIRM: action]" |
| 10 | Only SLI-n/SLO-n minted; refs verbatim; Q-n within | PASS | FM-2, FM-3, M-3, US-1 referenced; Q-1..Q-10 |
| 11 | Import target verbatim | PASS | "Confluence — the service's SLO page." |
| 12 | Tables header + alignment, columns per skeleton | PASS | All 7 tables match skeleton headers |
| 13 | No number, date or name absent from input | PASS | Extra numbers are derived: 12,000 (1,200,000 − 1,188,000), 0.01, 82.0% (4,920 ÷ 6,000) |
| 14 | ISO dates only | PASS | 2026-12-14, 2026-11-16, 2026-12-13 |
| 15 | Paste-clean | PASS | No HTML, no emoji (non-ASCII only · × ÷ — −) |

## Extra findings
- Check 1 nit: guest volume is written "unknown" in prose, not as a `[CONFIRM: guest volume]` token.
- SLO-2 Error-budget row puts "12,000 slow requests" in the Consumed column while the budget is [CONFIRM]; derived and correct, but a consumed figure in a row with no budget is beyond the expected shape.
- Burn-rate alerts table adds SLO-2 and SLO-3 rows (all [CONFIRM]); allowed by skill step 6 ("Per SLO").
- Scope adds an "Out of scope" list (runbook, rollback triggers, instrumentation) taken from the skill's Boundaries, not the input; harmless.
- Reply shape: first line is the title; last block is Import target. No violations.
