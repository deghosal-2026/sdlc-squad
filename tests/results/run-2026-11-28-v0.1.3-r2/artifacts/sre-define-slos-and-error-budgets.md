# SLOs and error budgets — GET /status/{order_ref}

> Status: Draft · Owner: [CONFIRM: name] · Last updated: 2026-12-14 · Data window: 2026-11-16 to 2026-12-13 · Source: route metrics export, `GET /status/{order_ref}`

## Scope

Covered: `GET /status/{order_ref}` (`services/checkout/status/router.py`), Order-Status squad, Meridian Outfitters. Today the route serves logged-in customers only.

Out of scope: runbook entries (`sre/write-runbook-and-handoff`), rollback triggers (the deploy plan cites `SLO-n` from here), instrumentation (DAT).

What the data window does not represent: the guest path (US-1, flag `order_status_self_serve`, default off) is not live, so guest traffic is absent from the 28-day export and guest volume is unknown. Every budget in events below assumes the data window's volume of 1,200,000 requests per 28 days; it must be re-derived once the guest path is live (Q-10).

## SLIs
| ID | SLI | Good event | Valid event | Query (source) | Measured over the data window |
|---|---|---|---|---|---|
| SLI-1 | Availability | Request answered with a non-5xx response | Every request to `GET /status/{order_ref}` | [CONFIRM: query] (route metrics export) | (1,200,000 − 1,080) ÷ 1,200,000 = 1,198,920 ÷ 1,200,000 = 99.91% |
| SLI-2 | Latency | Request completed in 800 ms or less (the team's threshold) | Every request to `GET /status/{order_ref}` [CONFIRM: whether 5xx responses are valid events for latency, Q-7] | [CONFIRM: query] (route metrics export) | 1,188,000 ÷ 1,200,000 = 99.00% |
| SLI-3 | Status-event freshness (FM-3 detection: age of the newest status event per order) | Order whose newest status event is no older than [CONFIRM: tolerance] | [CONFIRM: valid event, e.g. which orders or reads count] | [CONFIRM: query] | [CONFIRM: data] — no freshness data supplied |

## SLOs
| ID | SLI | Target | Window | Target source | Measured attainment |
|---|---|---|---|---|---|
| SLO-1 | SLI-1 | 99.5% | Rolling 28 days | The team's choice (user input: "Availability target 99.5% over a rolling 28 days") | 99.91% |
| SLO-2 | SLI-2 | [CONFIRM: target] | [CONFIRM: window] | [CONFIRM: target] — user input: "No latency target yet" | 99.00% |
| SLO-3 | SLI-3 | [CONFIRM: target] | [CONFIRM: window] | [CONFIRM: target] — user input: "No freshness tolerance yet" | [CONFIRM: data] |

## Error budget
| SLO | Budget (fraction) | Budget (events, at the data window's volume) | Consumed in the data window | Remaining | Burn rate |
|---|---|---|---|---|---|
| SLO-1 | 0.005 | 6,000 | 1,080 (18.0%) | 4,920 (82.0%) | 0.18 |
| SLO-2 | [CONFIRM: target] | [CONFIRM: target] | 12,000 slow requests; share of budget [CONFIRM: target] | [CONFIRM: target] | [CONFIRM: target] |
| SLO-3 | [CONFIRM: target] | [CONFIRM: target] | [CONFIRM: data] | [CONFIRM: target] | [CONFIRM: target] |

Arithmetic (route metrics export, 2026-11-16 to 2026-12-13):

- SLO-1 budget fraction = 1 − 0.995 = 0.005.
- SLO-1 budget in events = 0.005 × 1,200,000 = 6,000 (assumes 1,200,000 valid events per 28 days).
- SLO-1 consumed = 1,080 ÷ 6,000 = 0.18 = 18.0%.
- SLO-1 remaining = 6,000 − 1,080 = 4,920 events = 82.0%.
- SLO-1 burn rate = observed bad fraction ÷ (1 − target) = (1,080 ÷ 1,200,000) ÷ 0.005 = 0.0009 ÷ 0.005 = 0.18.
- SLO-2 bad events = 1,200,000 − 1,188,000 = 12,000 (bad fraction 0.01). No target, so no budget: budget = (1 − [CONFIRM: target]) × 1,200,000; burn rate = 0.01 ÷ (1 − [CONFIRM: target]).
- SLO-3: no target and no data, so no budget.

## Burn-rate alerts
| Alert | SLO | Long window | Short window | Burn-rate threshold | Action | Threshold source |
|---|---|---|---|---|---|---|
| SLO-1 burn rate | SLO-1 | [CONFIRM: window] | [CONFIRM: window] | [CONFIRM: threshold] | [CONFIRM: action] | [CONFIRM: paging policy] — user input: "No paging burn-rate thresholds yet" |
| SLO-2 burn rate | SLO-2 | [CONFIRM: window] | [CONFIRM: window] | [CONFIRM: threshold] | [CONFIRM: action] | [CONFIRM: paging policy] |
| SLO-3 burn rate | SLO-3 | [CONFIRM: window] | [CONFIRM: window] | [CONFIRM: threshold] | [CONFIRM: action] | [CONFIRM: paging policy] |

Formula, per window: burn rate = (bad events ÷ valid events in the window) ÷ (1 − target). For SLO-1: burn rate = 5xx fraction in the window ÷ 0.005. A burn rate of 1 spends exactly the 28-day budget in 28 days. Thresholds and windows are the team's to set.

## Error-budget policy
| Budget state | Action | Who acts | Consulted |
|---|---|---|---|
| Budget remaining | [CONFIRM: action] | [CONFIRM: owner] | Morgan Diaz (SDM, capacity) |
| Budget exhausted | [CONFIRM: action] | [CONFIRM: owner] | Morgan Diaz (SDM, capacity) |

## Not SLOs

- M-3 (personal data shown without authentication): threshold 0, given by Rina Shah. Zero tolerance, so no error budget. Enforced at: [CONFIRM: enforcement point] — no deploy plan or launch checklist supplied.
- FM-2 (unauthenticated response carries a field other than `state`, `eta`; detection: response-field check log): the input does not say it is zero tolerance, so it is not listed as one here. See Q-9.

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Who owns these SLOs? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | What latency target and window does the team choose for SLO-2? Measured attainment at 800 ms is 99.00%. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | What freshness tolerance, valid event, target and window apply to SLI-3 and SLO-3, and can you paste freshness data for the data window? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | What burn-rate thresholds, long and short windows, and alert actions does the team's paging policy set for each SLO? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | What does the team do in each budget state, and who acts? Morgan Diaz (SDM) is consulted for capacity. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-6 | Can you paste the queries behind the route metrics export for SLI-1 and SLI-2? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-7 | Does the latency SLI count 5xx responses as valid events, or only non-5xx? The export's 1,188,000 is read here against all 1,200,000 requests. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-8 | Where is the M-3 zero-tolerance guardrail enforced: a deploy-plan rollback trigger, the launch checklist, or both? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-9 | Is FM-2 zero tolerance (it would put the M-3 guardrail at risk)? If so it moves to Not SLOs with an enforcement point. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-10 | When the guest path (US-1, `order_status_self_serve`) goes live, should guest requests be in the same SLIs or separate ones, and when are the budgets re-derived at the new volume? | [CONFIRM: owner] | [CONFIRM: date] |

## Import target
Confluence — the service's SLO page.
