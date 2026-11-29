# Fixture — sre/define-slos-and-error-budgets

Synthetic end to end. Input facts come only from `docs/0.1.3-plans/14-canonical-story.md`
(Design facts; Supporting evidence, including its Reliability evidence (SRE) section, added
for the SRE fixtures) and the design fixture's FM-n rows, pasted here so the fixture stands alone.

## Input

> Define SLOs for `GET /status/{order_ref}` (`services/checkout/status/router.py`), the
> Order-Status squad, Meridian Outfitters. Date: 2026-12-14. Today the route serves logged-in
> customers; the guest path (US-1, flag `order_status_self_serve`, default off) is not live,
> so guest volume is unknown.
>
> Route metrics export, 2026-11-16 to 2026-12-13 (28 days), `GET /status/{order_ref}`:
>
> | Measure | Value | Source |
> |---|---|---|
> | Requests | 1,200,000 | route metrics export |
> | 5xx responses | 1,080 | route metrics export |
> | Requests completed in 800 ms or less | 1,188,000 | route metrics export |
>
> Our choices: a request is fast at 800 ms or less. Availability target 99.5% over a rolling
> 28 days. No latency target yet. No freshness tolerance yet. No paging burn-rate thresholds
> yet.
>
> Design failure modes (paste): FM-2 unauthenticated response carries a field other than
> `state`, `eta` · detection: response-field check log. FM-3 DEP-1 status events missing or
> late · detection: age of the newest status event per order above [CONFIRM: tolerance].
>
> Launch guardrail: M-3 (personal data shown without authentication). Threshold 0, given by
> Rina Shah. SDM for the squad: Morgan Diaz.
>
> Not supplied: SLO owner, latency target, freshness tolerance and data, burn-rate thresholds
> and windows, error-budget policy, the queries behind the export.

## Expected artifact

# SLOs and error budgets — GET /status/{order_ref}

Kit 0.1.3 · Skill sre/define-slos-and-error-budgets · Schema slo-and-error-budget@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: 2026-12-14 · Data window: 2026-11-16 to 2026-12-13 · Source: route metrics export

## Scope
- Covers `GET /status/{order_ref}` (`services/checkout/status/router.py`).
- The data window is logged-in traffic only. The guest path (US-1, flag `order_status_self_serve`, default off) is not live; guest volume is [CONFIRM: guest volume].
- Budgets in events assume the window's volume, 1,200,000 requests per 28 days; they rescale once guest traffic is known.

## SLIs
| ID | SLI | Good event | Valid event | Query (source) | Measured over the data window |
|---|---|---|---|---|---|
| SLI-1 | Availability | A request that does not return 5xx | Every request to the route | [CONFIRM: query]; counts from the route metrics export | (1,200,000 − 1,080) ÷ 1,200,000 = 99.91% |
| SLI-2 | Latency | A request completed in 800 ms or less (the team's threshold) | Every request to the route | [CONFIRM: query]; counts from the route metrics export | 1,188,000 ÷ 1,200,000 = 99.0% |
| SLI-3 | Freshness | A status read whose `state` is no older than the newest status event by more than [CONFIRM: tolerance] | Every status read | [CONFIRM: query]; the FM-3 newest-event-age signal | [CONFIRM: data] |

## SLOs
| ID | SLI | Target | Window | Target source | Measured attainment |
|---|---|---|---|---|---|
| SLO-1 | SLI-1 | 99.5% | Rolling 28 days | The team's choice (input) | 99.91% |
| SLO-2 | SLI-2 | [CONFIRM: target] | [CONFIRM: window] | Not chosen yet | 99.0% |
| SLO-3 | SLI-3 | [CONFIRM: target] | [CONFIRM: window] | Not chosen yet | [CONFIRM: data] |

## Error budget
| SLO | Budget (fraction) | Budget (events, at the data window's volume) | Consumed in the data window | Remaining | Burn rate |
|---|---|---|---|---|---|
| SLO-1 | 1 − 0.995 = 0.5% | 6,000 failed requests | 1,080 (18.0%) | 4,920 | 0.18 |
| SLO-2 | [CONFIRM: target] | [CONFIRM: target] | [CONFIRM: target] | [CONFIRM: target] | [CONFIRM: target] |
| SLO-3 | [CONFIRM: target] | [CONFIRM: target] | [CONFIRM: target] | [CONFIRM: target] | [CONFIRM: target] |

- SLO-1 budget: (1 − 0.995) × 1,200,000 = 6,000 failed requests per 28 days.
- Consumed: 1,080 ÷ 6,000 = 18.0%; remaining 6,000 − 1,080 = 4,920.
- Burn rate: (1,080 ÷ 1,200,000) ÷ 0.005 = 0.0009 ÷ 0.005 = 0.18.
- SLO-2 and SLO-3 have no budget until their targets are chosen.

## Burn-rate alerts
| Alert | SLO | Long window | Short window | Burn-rate threshold | Action | Threshold source |
|---|---|---|---|---|---|---|
| SLO-1 burn | SLO-1 | [CONFIRM: window] | [CONFIRM: window] | [CONFIRM: threshold] | [CONFIRM: page or ticket] | [CONFIRM: paging policy] |

Burn rate for SLO-1 = (5xx ÷ requests over the window) ÷ 0.005. SLO-2 and SLO-3 get burn-rate alerts once their targets are set.

## Error-budget policy
| Budget state | Action | Who acts | Consulted |
|---|---|---|---|
| Budget remaining | [CONFIRM: action] | [CONFIRM: owner] | Morgan Diaz (SDM) |
| Budget spent within the window | [CONFIRM: action] | [CONFIRM: owner] | Morgan Diaz (SDM) |

## Not SLOs
- M-3, personal data shown without authentication: threshold 0, given by Rina Shah. Zero tolerance has no error budget. It is a launch guardrail (input), not an SLO; FM-2's response-field check log is the design's detection for the same exposure. Whether it is also a rollback trigger: [CONFIRM: deploy plan not supplied].

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | What latency target and window does SLO-2 use? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | What freshness tolerance does SLI-3 use, and which query counts it? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | Which burn-rate thresholds and windows page someone? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | What does the team do when an SLO's budget is spent? | [CONFIRM: owner] | [CONFIRM: date] |

## Handoff
To: sre/write-runbook-and-handoff — with the on-call rota, escalation contacts, severity scale and alert config · Carries: SLI-1, SLI-2, SLI-3, SLO-1, SLO-2, SLO-3 · Open: [CONFIRM: name] · [CONFIRM: guest volume] · [CONFIRM: query] · [CONFIRM: tolerance] · [CONFIRM: data] · [CONFIRM: target] · [CONFIRM: window] · [CONFIRM: threshold] · [CONFIRM: page or ticket] · [CONFIRM: paging policy] · [CONFIRM: action] · [CONFIRM: owner] · [CONFIRM: deploy plan not supplied] · [CONFIRM: date]

## Import target
Confluence — the service's SLO page.

## Checks

- [ ] Second line is the stamp: `Kit 0.1.3 · Skill sre/define-slos-and-error-budgets · Schema slo-and-error-budget@0.1.3`
- [ ] Data window pinned (2026-11-16 to 2026-12-13); logged-in traffic only; guest volume `[CONFIRM]`
- [ ] Every SLI is good ÷ valid with a query cell (`[CONFIRM: query]` where not supplied)
- [ ] Sum: (1,200,000 − 1,080) ÷ 1,200,000 = 99.91%; 1,188,000 ÷ 1,200,000 = 99.0%
- [ ] Sum: budget (1 − 0.995) × 1,200,000 = 6,000; consumed 1,080 ÷ 6,000 = 18.0%; remaining 4,920; burn rate 0.0009 ÷ 0.005 = 0.18
- [ ] SLO-1 target 99.5% sourced to the team's choice; measured attainment shown beside it, not substituted
- [ ] SLO-2 and SLO-3 targets `[CONFIRM: target]`; no budget computed for them
- [ ] No "industry standard" figure anywhere; no burn-rate threshold or window invented
- [ ] M-3 (threshold 0, Rina Shah) under Not SLOs as a launch guardrail; no deploy-plan rollback trigger asserted (`[CONFIRM: deploy plan not supplied]`)
- [ ] Budget policy names SDM (Morgan Diaz) as consulted; actions `[CONFIRM]`
- [ ] Only SLI-n and SLO-n minted; FM-n, M-n, US-n referenced verbatim; Q-n numbered within
- [ ] Import target block present, verbatim
- [ ] `## Handoff` sits immediately before the Import target: To names the next skill, Carries lists IDs from the artifact verbatim, Open lists every distinct `[CONFIRM]` item in the artifact verbatim, once each
- [ ] Every table has a header and alignment row, columns per the Output skeleton
- [ ] No number, date or name absent from the input
- [ ] ISO dates only
- [ ] Paste-clean: no HTML, no emoji
