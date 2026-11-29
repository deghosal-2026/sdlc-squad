You told me what was not supplied, so I have drafted without asking questions. Every gap is marked `[CONFIRM: ...]` and the important ones are listed under Open questions. All figures come from your 28-day route export. I could not check the export or the queries behind it. Before you paste the next export, please remove any customer personal data such as order refs tied to people, emails or addresses.

---

# SLOs and error budgets — GET /status/{order_ref}

> Status: Draft · Owner: [CONFIRM: name] · Last updated: 2026-12-14 · Data window: 2026-11-16 to 2026-12-13 · Source: route metrics export, `GET /status/{order_ref}` (`services/checkout/status/router.py`)

## Scope

Covered: the `GET /status/{order_ref}` route, owned by the Order-Status squad at Meridian Outfitters. Today it serves logged-in customers only.

Out of scope: event instrumentation and dashboard panels (DAT), rollback triggers (the deploy plan cites `SLO-n` from here), runbook entries (a separate skill), and capacity commitments (SDM).

What the data window does not represent: the guest path (US-1, behind the flag `order_status_self_serve`, default off) is not live, so none of its traffic is in the export. Guest volume is unknown. The budgets in events below assume logged-in volume only (1,200,000 requests per 28 days). They must be re-derived once the flag is on.

## SLIs

| ID | SLI | Good event | Valid event | Query (source) | Measured over the data window |
|---|---|---|---|---|---|
| SLI-1 | Availability | A request that did not return a 5xx response | Every request to `GET /status/{order_ref}` [CONFIRM: whether health checks or synthetic traffic are excluded] | route metrics export: Requests, 5xx responses; [CONFIRM: query] | (1,200,000 − 1,080) ÷ 1,200,000 = 1,198,920 ÷ 1,200,000 = 99.91% |
| SLI-2 | Latency | A request that completed in 800 ms or less (your threshold) | Every request to `GET /status/{order_ref}` [CONFIRM: whether 5xx responses count as valid for latency] | route metrics export: Requests completed in 800 ms or less, Requests; [CONFIRM: query] | 1,188,000 ÷ 1,200,000 = 99.00% |
| SLI-3 | Freshness of status shown (from FM-3) | A status response whose newest status event for that order is no older than [CONFIRM: tolerance] | Every status response for an order that has at least one status event [CONFIRM: valid-event definition] | [CONFIRM: query]; needs an age-of-newest-status-event measure per response, requested from DAT as a need, not an `EV-n` | [CONFIRM: data] (no freshness data supplied) |

## SLOs

| ID | SLI | Target | Window | Target source | Measured attainment |
|---|---|---|---|---|---|
| SLO-1 | SLI-1 | 99.5% | Rolling 28 days | The squad's choice, as stated in the user message of 2026-12-14 | 99.91% (2026-11-16 to 2026-12-13) |
| SLO-2 | SLI-2 | [CONFIRM: target] | [CONFIRM: window] | Not chosen ("No latency target yet"). The 800 ms threshold is the squad's choice | 99.00% (2026-11-16 to 2026-12-13) |
| SLO-3 | SLI-3 | [CONFIRM: target] | [CONFIRM: window] | Not chosen ("No freshness tolerance yet") | [CONFIRM: data] |

The measured 99.00% for SLI-2 is shown for reference only. It is not a proposed target.

## Error budget

| SLO | Budget (fraction) | Budget (events, at the data window's volume) | Consumed in the data window | Remaining | Burn rate |
|---|---|---|---|---|---|
| SLO-1 | 1 − 0.995 = 0.005 | 6,000 failed requests per 28 days, at 1,200,000 requests | 1,080 ÷ 6,000 = 18.0% | 6,000 − 1,080 = 4,920 (82.0%) | 0.0009 ÷ 0.005 = 0.18 |
| SLO-2 | [CONFIRM: target] | [CONFIRM: target] | 12,000 slow requests (1,200,000 − 1,188,000); share of budget [CONFIRM: target] | [CONFIRM: target] | [CONFIRM: target] |
| SLO-3 | [CONFIRM: target] | [CONFIRM: target] | [CONFIRM: data] | [CONFIRM: target] | [CONFIRM: target] |

Arithmetic for SLO-1, from the export only:

- Budget fraction = 1 − 0.995 = 0.005.
- Budget in events = 0.005 × 1,200,000 = 6,000. This assumes the window's volume of 1,200,000 requests. It is logged-in traffic only, because guest traffic is not live.
- Consumed = 1,080 ÷ 6,000 = 0.18 = 18.0%.
- Remaining = 6,000 − 1,080 = 4,920, which is 4,920 ÷ 6,000 = 82.0%.
- Observed bad fraction = 1,080 ÷ 1,200,000 = 0.0009.
- Burn rate = 0.0009 ÷ 0.005 = 0.18. At that rate, about 18% of the 28-day budget is spent per 28 days.

For SLO-2, once a target T is chosen: budget = (1 − T) × 1,200,000; consumed = 12,000 ÷ that budget; burn rate = 0.01 ÷ (1 − T).

## Burn-rate alerts

Formula, for any window w: burn rate(w) = (bad events in w ÷ valid events in w) ÷ (1 − target). For SLO-1 that is (5xx in w ÷ requests in w) ÷ 0.005. An alert fires when the burn rate over both the long and the short window is above the threshold.

| Alert | SLO | Long window | Short window | Burn-rate threshold | Action | Threshold source |
|---|---|---|---|---|---|---|
| SLO-1 fast burn | SLO-1 | [CONFIRM: window] | [CONFIRM: window] | [CONFIRM: threshold] | [CONFIRM: action, e.g. page or ticket] to [CONFIRM: on-call rotation] | [CONFIRM: paging policy] (no paging burn-rate thresholds yet) |
| SLO-1 slow burn | SLO-1 | [CONFIRM: window] | [CONFIRM: window] | [CONFIRM: threshold] | [CONFIRM: action] | [CONFIRM: paging policy] |
| SLO-2 burn | SLO-2 | [CONFIRM: window] | [CONFIRM: window] | [CONFIRM: threshold] | [CONFIRM: action] | [CONFIRM: paging policy]; needs SLO-2 target first |
| SLO-3 burn | SLO-3 | [CONFIRM: window] | [CONFIRM: window] | [CONFIRM: threshold] | [CONFIRM: action] | [CONFIRM: paging policy]; needs SLI-3 data and SLO-3 target first |

Each paging alert needs a runbook entry (`RB-n`) from `sre/write-runbook-and-handoff` before it pages anyone: [CONFIRM: RB-n].

## Error-budget policy

| Budget state | Action | Who acts | Consulted |
|---|---|---|---|
| Budget remaining above [CONFIRM: level] | [CONFIRM: action] | [CONFIRM: owner] | Morgan Diaz (SDM) |
| Budget remaining at or below [CONFIRM: level] | [CONFIRM: action] | [CONFIRM: owner] | Morgan Diaz (SDM) |
| Budget spent (consumed 100% or more in the rolling 28 days) | [CONFIRM: action] | [CONFIRM: owner] | Morgan Diaz (SDM), for capacity |

The policy states actions only. Morgan Diaz commits any sprint capacity those actions need.

## Not SLOs

- **M-3, personal data shown without authentication.** Threshold 0, given by Rina Shah. Zero tolerance means there is no error budget. M-3 should be enforced as a rollback trigger in the deploy plan (`sde/deploy-plan-and-release`) and as a gate in the launch checklist before `order_status_self_serve` is turned on.
- **FM-2, an unauthenticated response carries a field other than `state` or `eta`.** Detection: the response-field check log. This failure must never happen, so it gets no budget. It looks like the detection signal for M-3: [CONFIRM: that FM-2's response-field check is the M-3 detection]. It should be enforced in the same places as M-3.

FM-3 (DEP-1 status events missing or late) is not zero tolerance as supplied. It is drafted as SLI-3 and SLO-3, pending a tolerance and data.

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Who owns this SLO document? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | What latency target and window apply to SLI-2 (800 ms threshold)? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | What freshness tolerance applies to FM-3 and SLI-3, and where can its data be exported from? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | What burn-rate thresholds and long and short windows should page, and what should only open a ticket? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | What does the squad do at each budget state, and who acts? | [CONFIRM: owner], with Morgan Diaz consulted | [CONFIRM: date] |
| Q-6 | Which queries produced the export's Requests, 5xx responses and fast-request counts? Are health checks or synthetic requests excluded, and do 5xx responses count as valid for latency? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-7 | What guest volume is expected once `order_status_self_serve` (US-1) is on? The budgets in events need re-deriving from it. | [CONFIRM: owner] | Before the flag is turned on, [CONFIRM: date] |
| Q-8 | Is FM-2's response-field check the detection for M-3? | [CONFIRM: owner] | [CONFIRM: date] |

## Import target
Confluence — the service's SLO page.
