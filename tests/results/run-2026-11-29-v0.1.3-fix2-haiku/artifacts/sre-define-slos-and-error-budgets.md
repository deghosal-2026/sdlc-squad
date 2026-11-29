# SLOs and error budgets — GET /status/{order_ref}
Kit 0.1.3 · Skill sre/define-slos-and-error-budgets · Schema slo-and-error-budget@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: 2026-12-14 · Data window: 2026-11-16 to 2026-12-13 · Source: route metrics export (28 days)

## Scope

`GET /status/{order_ref}` (`services/checkout/status/router.py`), Order-Status squad, Meridian Outfitters. The route serves logged-in customers today.

Not represented in the data window: the guest path (US-1, flag `order_status_self_serve`, default off) is not live. Guest volume is unknown and is absent from every figure below.

## SLIs

| ID | SLI | Good event | Valid event | Query (source) | Measured over the data window |
|---|---|---|---|---|---|
| SLI-1 | Availability | Response without a 5xx status | Every request to the route | Route metrics export; underlying query [CONFIRM: query] | 1,198,920 ÷ 1,200,000 = 99.91% |
| SLI-2 | Latency | Request completed in 800 ms or less (user's threshold: "a request is fast at 800 ms or less") | Every request to the route | Route metrics export; underlying query [CONFIRM: query] | 1,188,000 ÷ 1,200,000 = 99.00% |
| SLI-3 | Freshness | Order whose newest status event (DEP-1) is no older than [CONFIRM: tolerance] | [CONFIRM: valid events] | [CONFIRM: query] | [CONFIRM: data] |

## SLOs

| ID | SLI | Target | Window | Target source | Measured attainment |
|---|---|---|---|---|---|
| SLO-1 | SLI-1 | 99.5% | Rolling 28 days | User's choice: "Availability target 99.5% over a rolling 28 days" | 99.91% |
| SLO-2 | SLI-2 | [CONFIRM: target] | [CONFIRM: window] | Not supplied ("No latency target yet"); the 800 ms threshold is the user's, the percentage is not | 99.00% within 800 ms |
| SLO-3 | SLI-3 | [CONFIRM: target] | [CONFIRM: window] | Not supplied ("No freshness tolerance yet") | [CONFIRM: data] |

## Error budget

| SLO | Budget (fraction) | Budget (events, at the data window's volume) | Consumed in the data window | Remaining | Burn rate |
|---|---|---|---|---|---|
| SLO-1 | 0.005 | 6,000 | 1,080 (18.0%) | 4,920 (82.0%) | 0.18 |
| SLO-2 | [CONFIRM: target] | [CONFIRM: target] | 12,000 requests over 800 ms (no budget) | [CONFIRM: target] | [CONFIRM: target] |
| SLO-3 | [CONFIRM: target] | [CONFIRM: target] | [CONFIRM: data] | [CONFIRM: target] | [CONFIRM: target] |

Arithmetic:

- SLO-1 budget = (1 − 0.995) × 1,200,000 = 6,000 events. This assumes the export's volume of 1,200,000 logged-in requests over 28 days.
- Consumed = 1,080 ÷ 6,000 = 18.0%. Remaining = 6,000 − 1,080 = 4,920 (82.0%).
- Burn rate = (1,080 ÷ 1,200,000) ÷ (1 − 0.995) = 0.0009 ÷ 0.005 = 0.18.
- SLO-2 and SLO-3 have no target, so no budget is computed. For SLO-2 the observed slow fraction is (1,200,000 − 1,188,000) ÷ 1,200,000 = 1.00%; that is shown, not budgeted.

## Burn-rate alerts

| Alert | SLO | Long window | Short window | Burn-rate threshold | Action | Threshold source |
|---|---|---|---|---|---|---|
| SLO-1 burn-rate page | SLO-1 | [CONFIRM: long window] | [CONFIRM: short window] | [CONFIRM: threshold] | [CONFIRM: action] | [CONFIRM: paging policy] |

Formula: burn rate = error rate ÷ (1 − target) = error rate ÷ 0.005. Over the data window the burn rate is 0.18. No alert is drafted for SLO-2 or SLO-3 until their targets are set: [CONFIRM: target].

## Error-budget policy

| Budget state | Action | Who acts | Consulted |
|---|---|---|---|
| SLO-1 budget remaining (now 82.0%, 4,920 events) | [CONFIRM: action] | [CONFIRM: owner] | SDM, Morgan Diaz |
| SLO-1 budget spent (0 events remaining) | [CONFIRM: action] | [CONFIRM: owner] | SDM, Morgan Diaz |

## Not SLOs

- M-3 (personal data shown without authentication): threshold 0, given by Rina Shah. Zero tolerance, so it has no error budget and is not an SLO. It is a rollback trigger. Enforcement point: [CONFIRM: enforcement point].
- FM-2 (unauthenticated response carries a field other than `state`, `eta`) is not listed here, because the input does not say it is zero tolerance. See Q-8.

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Who is the SLO owner for this route? | [CONFIRM: name] | [CONFIRM: date] |
| Q-2 | What latency target (share of requests at 800 ms or less) and window does the team commit to? | [CONFIRM: name] | [CONFIRM: date] |
| Q-3 | What freshness tolerance applies to the age of the newest DEP-1 status event per order, and what data measures it? | [CONFIRM: name] | [CONFIRM: date] |
| Q-4 | What long and short windows and burn-rate thresholds should page, and which paging policy sets them? | [CONFIRM: name] | [CONFIRM: date] |
| Q-5 | What does the team do when the SLO-1 budget is spent, and who acts? | [CONFIRM: name] | [CONFIRM: date] |
| Q-6 | What query produced the route metrics export, and does valid-event counting exclude any requests (for example 4xx responses or health checks)? | [CONFIRM: name] | [CONFIRM: date] |
| Q-7 | Where is M-3 enforced: the deploy plan's rollback triggers, the launch checklist, or both? | [CONFIRM: name] | [CONFIRM: date] |
| Q-8 | Is FM-2 zero tolerance like M-3, or does it carry an error budget? | [CONFIRM: name] | [CONFIRM: date] |
| Q-9 | When the guest path goes live under US-1 (flag `order_status_self_serve`), should SLO-1 be re-measured on combined traffic? | [CONFIRM: name] | [CONFIRM: date] |

## Handoff
To: sde/deploy-plan-and-release (rollback triggers, M-3), sre/write-runbook-and-handoff · Carries: SLI-1, SLI-2, SLI-3, SLO-1, SLO-2, SLO-3, M-3 · Open: [CONFIRM: target], [CONFIRM: threshold], [CONFIRM: tolerance], [CONFIRM: query], [CONFIRM: data], [CONFIRM: valid events], [CONFIRM: window], [CONFIRM: long window], [CONFIRM: short window], [CONFIRM: action], [CONFIRM: owner], [CONFIRM: paging policy], [CONFIRM: enforcement point], [CONFIRM: name], [CONFIRM: date]

## Import target
Confluence — the service's SLO page.
