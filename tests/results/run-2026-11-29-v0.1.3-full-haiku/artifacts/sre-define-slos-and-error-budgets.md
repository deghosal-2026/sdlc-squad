# SLOs and error budgets — GET /status/{order_ref}

Kit 0.1.3 · Skill sre/define-slos-and-error-budgets · Schema slo-and-error-budget@0.1.3

> Status: Draft · Owner: [CONFIRM: owner] · Last updated: 2026-12-14 · Data window: 2026-11-16 to 2026-12-13 · Source: route metrics export

## Scope

- Route: `GET /status/{order_ref}`, in `services/checkout/status/router.py`. Squad: Order-Status. SDM: Morgan Diaz.
- Covered: logged-in customers, the only path live today.
- Out of scope: the guest path (US-1, flag `order_status_self_serve`, default off, not live).
- The data window does not represent guest traffic, and guest volume is unknown. Every SLO below covers logged-in traffic only.

## SLIs

| ID | SLI | Good event | Valid event | Query (source) | Measured over the data window |
|---|---|---|---|---|---|
| SLI-1 | Availability | Responses that are not 5xx: 1,200,000 − 1,080 = 1,198,920 | All requests to the route: 1,200,000 | [CONFIRM: query] (route metrics export, 2026-11-16 to 2026-12-13) | 1,198,920 ÷ 1,200,000 = 99.91% |
| SLI-2 | Latency | Requests completed in 800 ms or less (threshold: team's choice): 1,188,000 | All requests to the route: 1,200,000 | [CONFIRM: query]; whether 5xx responses count as fast is not stated | 1,188,000 ÷ 1,200,000 = 99.00% |

## SLOs

| ID | SLI | Target | Window | Target source | Measured attainment |
|---|---|---|---|---|---|
| SLO-1 | SLI-1 | 99.5% | Rolling 28 days | Team's choice, from the input: "Availability target 99.5% over a rolling 28 days" | 99.91% over 2026-11-16 to 2026-12-13 |

No SLO is minted for SLI-2, because the input says "No latency target yet." Its measured attainment (99.00%) is shown for reference only and is not a target. Target: [CONFIRM: target] (Q-1).

## Error budget

| SLO | Budget (fraction) | Budget (events, at the data window's volume) | Consumed in the data window | Remaining | Burn rate |
|---|---|---|---|---|---|
| SLO-1 | 0.005 (1 − 0.995) | 6,000 (assumes 1,200,000 valid events per 28 days) | 1,080 = 18.0% | 4,920 = 82.0% | 0.18 |

Arithmetic:

- Budget = (1 − 0.995) × 1,200,000 = 6,000 events.
- Consumed = 1,080 ÷ 6,000 = 18.0%.
- Remaining = 6,000 − 1,080 = 4,920 events = 82.0%.
- Burn rate = bad fraction ÷ (1 − target) = (1,080 ÷ 1,200,000) ÷ 0.005 = 0.0009 ÷ 0.005 = 0.18.
- The event budget assumes the data window's volume of 1,200,000 logged-in requests per 28 days. If guest traffic goes live, the volume and the budget change (Q-9).
- SLI-2 has no budget until a target exists: [CONFIRM: target].

## Burn-rate alerts

| Alert | SLO | Long window | Short window | Burn-rate threshold | Action | Threshold source |
|---|---|---|---|---|---|---|
| SLO-1 burn-rate page | SLO-1 | [CONFIRM: window] | [CONFIRM: window] | [CONFIRM: threshold] | [CONFIRM: action] | [CONFIRM: threshold source] |

Formula: burn rate = observed error rate ÷ 0.005. Over the data window the burn rate is 0.18. The input supplies no paging thresholds, so none is set here. No burn-rate alert exists for SLO-2 until it has a target.

## Error-budget policy

| Budget state | Action | Who acts | Consulted |
|---|---|---|---|
| Budget spent (remaining 0 or less) | [CONFIRM: action] | [CONFIRM: owner] | Morgan Diaz (SDM, Order-Status), for capacity |
| Burn rate at or above the paging threshold | [CONFIRM: action] | [CONFIRM: owner] | Morgan Diaz (SDM, Order-Status), for capacity |

## Not SLOs

- M-3, personal data shown without authentication. Threshold 0, given by Rina Shah. Zero tolerance: no error budget, so it is not an SLO. Enforced at: [CONFIRM: enforcement point] (no deploy plan or launch checklist was supplied).
- FM-2 (unauthenticated response carries a field other than `state`, `eta`) is not stated as zero tolerance in the input, so it is not listed here (Q-7).

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | What latency target applies to SLI-2? The 800 ms threshold is set, but no target is. This blocks SLO-2, its error budget and its burn-rate alert. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | Who is the SLO owner for SLO-1? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | What freshness tolerance applies to FM-3 (age of the newest status event per order, DEP-1)? Is there freshness data to measure it against? [CONFIRM: tolerance] | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | Which long and short windows and burn-rate thresholds does the team's paging policy use? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | What does the team do when the budget is spent, and who acts? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-6 | What are the queries behind the 28-day export, and do 5xx responses count as fast in SLI-2? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-7 | Is FM-2 zero tolerance? If yes, it moves to Not SLOs. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-8 | Where is M-3 enforced: a deploy-plan rollback trigger, a launch-checklist row, or both? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-9 | When does the guest path (US-1, flag `order_status_self_serve`) go live, and should its volume be included in the budget? | [CONFIRM: owner] | [CONFIRM: date] |

## Handoff

To: sre/write-runbook-and-handoff, and sde/deploy-plan-and-release for rollback triggers · Carries: SLI-1, SLI-2, SLO-1, M-3 (Not SLOs), FM-3 detection · Open: [CONFIRM: target], [CONFIRM: owner], [CONFIRM: date], [CONFIRM: query], [CONFIRM: window], [CONFIRM: threshold], [CONFIRM: action], [CONFIRM: threshold source], [CONFIRM: enforcement point], [CONFIRM: tolerance]

## Import target

Confluence — the service's SLO page.
