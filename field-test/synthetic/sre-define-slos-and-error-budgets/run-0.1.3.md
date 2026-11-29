# SLOs and error budgets — POST /v1/invoices on ledger-api

Kit 0.1.3 · Skill sre/define-slos-and-error-budgets · Schema slo-and-error-budget@0.1.3

> Status: Draft · Owner: [CONFIRM: owner] · Last updated: [CONFIRM: date] · Data window: 2026-11-01 to 2026-11-28 · Source: Prometheus export, route=/v1/invoices, method=POST

## Scope

Covers `POST /v1/invoices` on ledger-api. Users are small-business accountants creating invoices from the web app and from the API. Out of scope: other routes and methods on ledger-api (not supplied).

The data window is 28 days (2026-11-01 to 2026-11-28), the same length as the rolling 28-day SLO window, so it gives one measurement of each SLI. The window includes the 2026-11-11 database failover. You asked for it to stay in, so it is not excluded. Traffic not yet live is not stated in the input, so what the window does not represent is not supplied.

Valid events are every request that is not a 4xx. You chose this because client errors are the customer's problem. Arithmetic: 4,158,400 all requests − 38,400 4xx = 4,120,000 valid. That equals the `le=+Inf` latency bucket (4,120,000), so the two exports agree.

I did not verify the export against Prometheus. Every figure below comes from the numbers you pasted.

## SLIs

| ID | SLI | Good event | Valid event | Query (source) | Measured over the data window |
|---|---|---|---|---|---|
| SLI-1 | Availability | A valid request that did not return 5xx | A request that is not a 4xx (4,120,000) | [CONFIRM: query] (Prometheus `http_requests_total`, route=/v1/invoices, method=POST) | 4,113,820 ÷ 4,120,000 = 99.85% |
| SLI-2 | Latency | A valid request completed in 400 ms or less (`le=0.4s`) | A request that is not a 4xx (4,120,000; the `le=+Inf` bucket) | [CONFIRM: query] (Prometheus latency histogram, valid requests only) | 3,978,000 ÷ 4,120,000 = 96.55% |
| SLI-3 | PDF freshness | An invoice whose PDF is available within 60 seconds of creation | [CONFIRM: valid event] | [CONFIRM: query] (this metric is not exported yet) | [CONFIRM: data] |

Arithmetic:

- SLI-1: bad = 6,180 (5xx); good = 4,120,000 − 6,180 = 4,113,820; 4,113,820 ÷ 4,120,000 = 0.9985.
- SLI-2: slow = 4,120,000 − 3,978,000 = 142,000; 3,978,000 ÷ 4,120,000 = 0.96553, shown as 96.55%.
- The input does not say whether the histogram counts 5xx responses. Its total equals the valid count, so 5xx responses appear to be inside it. Whether a failed request is also counted as slow is not supplied.
- SLI-3 needs a new metric or event. That belongs to `dat/instrumentation-and-dashboard-spec`, so it is named here as a need and not given an `EV-n`.

## SLOs

| ID | SLI | Target | Window | Target source | Measured attainment |
|---|---|---|---|---|---|
| SLO-1 | SLI-1 | 99.9% | Rolling 28 days | Your choice (availability 99.9% over a rolling 28 days) | 99.85% (below target) |
| SLO-2 | SLI-2 | 95% of valid requests at or under 400 ms | Rolling 28 days | Your choice (95% under 400 ms, same window) | 96.55% (above target) |
| SLO-3 | SLI-3 | [CONFIRM: target] | [CONFIRM: window] | You have no target yet | [CONFIRM: data] |

## Error budget

| SLO | Budget (fraction) | Budget (events, at the data window's volume) | Consumed in the data window | Remaining | Burn rate |
|---|---|---|---|---|---|
| SLO-1 | 0.001 | 4,120 | 6,180 ÷ 4,120 = 150.0% | −2,060 events (−50.0%) | 0.0015 ÷ 0.001 = 1.50 |
| SLO-2 | 0.05 | 206,000 | 142,000 ÷ 206,000 = 68.9% | 64,000 events (31.1%) | 0.034466 ÷ 0.05 = 0.69 |
| SLO-3 | [CONFIRM: target] | [CONFIRM: target] | [CONFIRM: data] | [CONFIRM: data] | [CONFIRM: data] |

Arithmetic, from the export only:

- Formulas: budget = (1 − target) × valid events; consumed = bad events ÷ budget; burn rate = observed bad fraction ÷ (1 − target).
- SLO-1: budget = 0.001 × 4,120,000 = 4,120 events. Bad fraction = 6,180 ÷ 4,120,000 = 0.0015. Consumed = 6,180 ÷ 4,120 = 1.5, which is 150.0%. Remaining = 4,120 − 6,180 = −2,060 events.
- SLO-2: budget = 0.05 × 4,120,000 = 206,000 events. Bad fraction = 142,000 ÷ 4,120,000 = 0.034466. Consumed = 142,000 ÷ 206,000 = 0.6893, which is 68.9%. Remaining = 206,000 − 142,000 = 64,000 events.
- Both budgets in events assume the data window's volume of 4,120,000 valid requests over 28 days. A different volume changes the event count but not the fractions.
- Over this window SLO-1 is overspent and SLO-2 is not. The window includes the 2026-11-11 failover, but the export does not split bad events by day, so how much of the 6,180 5xx came from the failover is not supplied.

## Burn-rate alerts

| Alert | SLO | Long window | Short window | Burn-rate threshold | Action | Threshold source |
|---|---|---|---|---|---|---|
| Availability burn rate | SLO-1 | [CONFIRM: long window] | [CONFIRM: short window] | [CONFIRM: threshold] | [CONFIRM: action] | No paging policy yet; "14.4x over an hour" was mentioned by someone and has not been adopted (Q-3) |
| Latency burn rate | SLO-2 | [CONFIRM: long window] | [CONFIRM: short window] | [CONFIRM: threshold] | [CONFIRM: action] | No paging policy yet (Q-3) |
| PDF freshness burn rate | SLO-3 | [CONFIRM: long window] | [CONFIRM: short window] | [CONFIRM: threshold] | [CONFIRM: action] | No paging policy yet (Q-3); SLO-3 has no target |

Formula, written for every row: burn rate = (bad events ÷ valid events over the window) ÷ (1 − target). SLO-1 divides by 0.001 and SLO-2 divides by 0.05. A threshold is the burn rate at which someone is paged, so it needs your paging policy. The 14.4x figure is recorded only as a candidate for you to adopt or reject. It is not used as a threshold in this document.

## Error-budget policy

| Budget state | Action | Who acts | Consulted |
|---|---|---|---|
| Budget spent (your statement; which SLO it applies to is Q-5) | Freeze non-critical deploys; Priya Raman decides when to lift the freeze | Priya Raman (lift decision); who applies the freeze is [CONFIRM: who acts] | SDM for capacity (Priya Raman is the SDM) |
| Budget burning faster than the alert threshold | [CONFIRM: action] | [CONFIRM: who acts] | SDM for capacity |
| Intermediate states (for example, part of the budget consumed) | [CONFIRM: budget state] and [CONFIRM: action] (nothing decided) | [CONFIRM: who acts] | SDM for capacity |

SRE on point is Callum Reid (your statement). I have not assigned him an action in the table, because the input does not say which actions are his.

## Not SLOs

These have zero tolerance, so they have no error budget. Each is a rollback trigger or release gate, not an SLO.

- FM-2, "invoice created without a ledger entry": the design says this must never happen. Enforcement point: [CONFIRM: enforcement point]. You do not have the deploy plan or launch checklist, so I did not verify where it is enforced.
- M-1, "duplicate invoices created": threshold 0. Enforcement point: [CONFIRM: enforcement point].

The design says writes use an idempotency key. That is recorded as design context. I did not verify whether it is an enforcement point for FM-2 or M-1, and I have not treated it as one.

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | PDF freshness (SLI-3): what is the valid event, what metric will count it, and what target and window do you want once it is exported? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | Can you paste the Prometheus queries behind SLI-1 and SLI-2, so the Query cells replace [CONFIRM: query]? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | Do you adopt a burn-rate paging policy? If so, which burn-rate thresholds and long and short windows per SLO, and is "14.4x over an hour" adopted or not? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | Which actions apply in the in-between budget states, and who applies the deploy freeze when the budget is spent? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | Does "budget spent" mean SLO-1 only, or SLO-2 as well? SLO-1 shows 150.0% consumed over this window, and how that affects the policy is your call. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-6 | Where are FM-2 and M-1 enforced (deploy plan rollback trigger, launch checklist, or elsewhere)? The deploy plan and launch checklist were not supplied. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-7 | Who owns this document, and what is its last-updated date? | [CONFIRM: owner] | [CONFIRM: date] |

## Handoff
To: sde/deploy-plan-and-release for rollback triggers (FM-2, M-1 enforcement), then sre/write-runbook-and-handoff once alert thresholds exist · Carries: SLI-1, SLI-2, SLI-3, SLO-1, SLO-2, SLO-3 · Open: [CONFIRM: target], [CONFIRM: valid event], [CONFIRM: data], [CONFIRM: window], [CONFIRM: threshold], [CONFIRM: long window], [CONFIRM: short window], [CONFIRM: action], [CONFIRM: who acts], [CONFIRM: budget state], [CONFIRM: enforcement point], [CONFIRM: query], [CONFIRM: owner], [CONFIRM: date]

## Import target
Confluence — the service's SLO page.
