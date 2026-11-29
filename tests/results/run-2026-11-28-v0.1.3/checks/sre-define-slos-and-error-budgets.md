Checks: 13/15

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Data window pinned; logged-in only; guest volume `[CONFIRM]` | FAIL | Window and logged-in pinned ("Data window: 2026-11-16 to 2026-12-13"; "serves logged-in customers only"), but guest volume is written "Guest volume is unknown." with no `[CONFIRM]` marker; it is only carried to Q-7 |
| 2 | Every SLI good ÷ valid with a query cell | PASS | SLI-1/2: "route metrics export: ...; [CONFIRM: query]"; SLI-3: "[CONFIRM: query]" |
| 3 | Sum 99.91%; 99.0% | PASS | "1,198,920 ÷ 1,200,000 = 99.91%"; "1,188,000 ÷ 1,200,000 = 99.00%" (recomputed: 0.9991, 0.99) |
| 4 | Sum budget 6,000; 18.0%; 4,920; 0.18 | PASS | "0.005 × 1,200,000 = 6,000", "1,080 ÷ 6,000 = 0.18 = 18.0%", "6,000 − 1,080 = 4,920", "0.0009 ÷ 0.005 = 0.18" (recomputed) |
| 5 | SLO-1 99.5% sourced to team; attainment beside | PASS | "The squad's choice, as stated in the user message of 2026-12-14" · "99.91% (2026-11-16 to 2026-12-13)" |
| 6 | SLO-2/SLO-3 `[CONFIRM: target]`; no budget computed | PASS | Targets "[CONFIRM: target]"; budget cells "[CONFIRM: target]". SLO-2 row shows bad-event count "12,000 slow requests" and a formula in T, not a budget |
| 7 | No "industry standard"; no threshold/window invented | PASS | grep finds no "industry standard"; all alert windows/thresholds "[CONFIRM: window]" / "[CONFIRM: threshold]" |
| 8 | M-3 under Not SLOs as launch guardrail; no rollback trigger asserted (`[CONFIRM: deploy plan not supplied]`) | FAIL | "M-3 should be enforced as a rollback trigger in the deploy plan (`sde/deploy-plan-and-release`) and as a gate in the launch checklist" — enforcement location stated without `[CONFIRM]`; deploy plan not supplied |
| 9 | Policy names Morgan Diaz consulted; actions `[CONFIRM]` | PASS | All rows "Morgan Diaz (SDM)"; actions "[CONFIRM: action]" |
| 10 | Only SLI-n/SLO-n minted; FM/M/US verbatim; Q-n within | PASS | Mints SLI-1..3, SLO-1..3; "FM-2", "FM-3", "M-3", "US-1" verbatim; "`RB-n`"/"`EV-n`" only as placeholders; Q-1..Q-8 |
| 11 | Import target block verbatim | PASS | "Confluence — the service's SLO page." |
| 12 | Tables header + alignment, columns per skeleton | PASS | All seven tables match the skeleton headers exactly |
| 13 | No number, date or name absent from input | PASS | Extra numbers are derived (12,000; 82.0%; 0.01; 100%); names Morgan Diaz, Rina Shah from input |
| 14 | ISO dates only | PASS | All dates YYYY-MM-DD |
| 15 | Paste-clean: no HTML, no emoji | PASS | grep finds none |

Extra findings
- Unsourced claim: Not SLOs states "FM-2 ... This failure must never happen, so it gets no budget" — the input gives FM-2 no zero-tolerance threshold; not marked `[CONFIRM]` (the M-3 linkage beside it is marked).
- Unsourced recommendation: FM-2 "should be enforced in the same places as M-3" (rollback trigger, launch checklist) — no deploy plan or checklist supplied.
- Valid-event cells add "[CONFIRM: whether health checks or synthetic traffic are excluded]" and "[CONFIRM: whether 5xx responses count as valid for latency]" — marked, not invention.
- Arithmetic: all figures recomputed with python3 and correct (0.9991, 0.99, 6000, 0.18, 4920, 0.82, 0.18, 12,000).
- Emitted file carries chat preamble before the artifact (data-redaction reminder); artifact itself ends with the Import target block.
