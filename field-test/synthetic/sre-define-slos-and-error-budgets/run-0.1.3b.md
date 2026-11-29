# SLOs and error budgets — POST /v1/invoices on ledger-api

Kit 0.1.3 · Skill sre/define-slos-and-error-budgets · Schema slo-and-error-budget@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] · Data window: 2026-11-01 to 2026-11-28 · Source: Prometheus export, route=/v1/invoices, method=POST (user paste)

## Scope

Covered: POST /v1/invoices on ledger-api, used by small-business accountants creating invoices from the web app and from the API. Out of scope: other routes and methods, and 4xx client errors, which the user excluded from the SLO by choice (valid event = any request that is not a 4xx).

The data window is 28 days (2026-11-01 to 2026-11-28) and includes the 2026-11-11 database failover. The user chose to keep it in. The export does not say how many of the 6,180 5xx responses fell in the failover; this artifact did not verify that and does not attribute them to it.

The PDF freshness indicator has no exported metric and no target (SLI-3). Its rows carry `[CONFIRM]`.

## SLIs

| ID | SLI | Good event | Valid event | Query (source) | Measured over the data window |
|---|---|---|---|---|---|
| SLI-1 | Availability | A valid request that did not return 5xx | Any request that is not a 4xx (all requests − 4xx) | Proposed: `sum(increase(http_requests_total{route="/v1/invoices",method="POST"}[28d]))` minus the 4xx and 5xx subsets, with the status label name `[CONFIRM: query]`. Source for the counts: the Prometheus export. | (4,120,000 − 6,180) ÷ 4,120,000 = 4,113,820 ÷ 4,120,000 = 99.85% |
| SLI-2 | Latency | A valid request completed in 400 ms or less (histogram le=0.4s) | Any request that is not a 4xx (histogram le=+Inf) | Histogram bucket series for le=0.4 and le=+Inf; metric name `[CONFIRM: query]`. Source for the counts: the Prometheus export. | 3,978,000 ÷ 4,120,000 = 96.55% |
| SLI-3 | PDF freshness | Invoice PDF available within 60 seconds of invoice creation | Proposed: invoices successfully created in the window (see Q-2) | `[CONFIRM: query]`. The metric is not exported yet, so this SLI needs a new event; DAT owns it (`dat/instrumentation-and-dashboard-spec`). No `EV-n` is minted here. | `[CONFIRM: data]` |

Check: all requests 4,158,400 − 4xx 38,400 = 4,120,000, which equals the histogram's le=+Inf count. The export is consistent with the stated valid definition.

## SLOs

| ID | SLI | Target | Window | Target source | Measured attainment |
|---|---|---|---|---|---|
| SLO-1 | SLI-1 | 99.9% | Rolling 28 days | The user's own choice (input: "availability 99.9% over a rolling 28 days") | 99.85% (target not met) |
| SLO-2 | SLI-2 | 95% of valid requests under 400 ms | Rolling 28 days | The user's own choice (input: "95% of valid requests under 400 ms over the same window") | 96.55% (target met) |
| SLO-3 | SLI-3 | `[CONFIRM: target]` | `[CONFIRM: window]` | No target supplied; see Q-2 | `[CONFIRM: data]` |

## Error budget

| SLO | Budget (fraction) | Budget (events, at the data window's volume) | Consumed in the data window | Remaining | Burn rate |
|---|---|---|---|---|---|
| SLO-1 | 0.001 | 4,120 | 6,180 ÷ 4,120 = 150.0% | −2,060 events (−50.0%): overspent | 1.5 |
| SLO-2 | 0.05 | 206,000 | 142,000 ÷ 206,000 = 68.9% | 64,000 events (31.1%) | 0.69 |
| SLO-3 | `[CONFIRM: target]` | `[CONFIRM: target]` | `[CONFIRM: data]` | `[CONFIRM: target]` | `[CONFIRM: data]` |

Arithmetic, from the export only. The events figures assume the window's volume of 4,120,000 valid events.

- SLO-1: budget = (1 − 0.999) × 4,120,000 = 4,120. Bad events = 6,180 (5xx). Consumed = 6,180 ÷ 4,120 = 1.50, so 150.0%. Remaining = 4,120 − 6,180 = −2,060. Bad fraction = 6,180 ÷ 4,120,000 = 0.0015. Burn rate = 0.0015 ÷ 0.001 = 1.5.
- SLO-2: budget = (1 − 0.95) × 4,120,000 = 206,000. Bad events = 4,120,000 − 3,978,000 = 142,000. Consumed = 142,000 ÷ 206,000 = 0.6893, so 68.9%. Remaining = 206,000 − 142,000 = 64,000. Bad fraction = 142,000 ÷ 4,120,000 = 0.03447. Burn rate = 0.03447 ÷ 0.05 = 0.69.
- Burn rate above 1 over the full window means the budget is spent before the window ends. SLO-1 is in that state now.
- The histogram is described as valid requests only, so it includes 5xx responses. A fast 5xx counts as a good latency event in SLI-2. See Q-4.

## Burn-rate alerts

Formula for every row: burn rate = observed bad fraction ÷ (1 − target). SLO-1 divides by 0.001. SLO-2 divides by 0.05.

| Alert | SLO | Long window | Short window | Burn-rate threshold | Action | Threshold source |
|---|---|---|---|---|---|---|
| Availability fast burn | SLO-1 | `[CONFIRM: window]` | `[CONFIRM: window]` | `[CONFIRM: threshold]` (see Q-1) | `[CONFIRM: action]` | The team has no burn-rate policy yet. "14.4x over an hour" was mentioned by someone and not adopted. |
| Availability slow burn | SLO-1 | `[CONFIRM: window]` | `[CONFIRM: window]` | `[CONFIRM: threshold]` (see Q-1) | `[CONFIRM: action]` | No policy; see Q-1 |
| Latency burn | SLO-2 | `[CONFIRM: window]` | `[CONFIRM: window]` | `[CONFIRM: threshold]` (see Q-1) | `[CONFIRM: action]` | No policy; see Q-1 |
| PDF freshness burn | SLO-3 | `[CONFIRM: window]` | `[CONFIRM: window]` | `[CONFIRM: threshold]` | `[CONFIRM: action]` | No target and no data; see Q-2 |

Proposed: two alerts per SLO, a fast one and a slow one, each with a long and a short window. This keeps a short spike from paging alone. The user accepts or rejects this shape. Every number stays `[CONFIRM]` until the team adopts a paging policy.

## Error-budget policy

Current state, from the budget arithmetic: SLO-1 is spent (150.0% consumed), so its policy applies today. SLO-2 is at 68.9% consumed.

| Budget state | Action | Who acts | Consulted |
|---|---|---|---|
| Spent (consumed above 100%) | Freeze non-critical deploys. Priya Raman decides when to lift the freeze. | `[CONFIRM: owner]` for applying the freeze; Priya Raman decides the lift | SDM (Priya Raman) |
| Proposed: nearly spent (a consumed fraction the team chooses) | `[CONFIRM: action]` | `[CONFIRM: owner]` | SDM (Priya Raman) |
| Proposed: burning faster than the budget allows | `[CONFIRM: action]` | `[CONFIRM: owner]` | SDM (Priya Raman) |
| Healthy | `[CONFIRM: action]` | `[CONFIRM: owner]` | SDM (Priya Raman) |

Only the spent state is decided. The in-between states are proposed rows. The user names the states, the cut-over points and the actions (Q-3). SDM commits any capacity; this policy names actions only.

## Not SLOs

Zero-tolerance items have no error budget. They are rollback triggers or release gates.

| Item | Source | Why not an SLO | Where enforced |
|---|---|---|---|
| FM-2 "invoice created without a ledger entry" | The design doc: "must never happen" | Zero tolerance | `[CONFIRM: enforcement point]`. The deploy plan and launch checklist were not supplied. |
| M-1 "duplicate invoices created" | Threshold 0 | Zero tolerance | `[CONFIRM: enforcement point]`. The design says writes use an idempotency key. That is a prevention mechanism in the design, not a stated enforcement point, so it is not recorded as one. |

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Will the team adopt a burn-rate paging policy? Which thresholds and windows? Is "14.4x over an hour" adopted or only a suggestion? | — | — |
| Q-2 | PDF freshness: what is the target and window? What is the denominator (Proposed: invoices successfully created)? Who will add the metric (DAT)? | — | — |
| Q-3 | Which budget states does the policy define, at what consumed fractions, and what is the action for each state other than "spent"? Who applies the freeze? | — | — |
| Q-4 | Should a 5xx that returns within 400 ms count as a good latency event in SLI-2, as the current histogram does? Or should SLI-2 count only successful valid requests? | — | — |
| Q-5 | Who owns this SLO page, and what is its last-updated date? | — | — |
| Q-6 | Which enforcement point covers FM-2 and M-1 (deploy-plan rollback trigger, launch checklist)? Neither document was supplied. | — | — |
| Q-7 | What are the Prometheus metric names and the status label name for the SLI queries? | — | — |

Owners and needed-by dates: [CONFIRM]

## Handoff

To: sre/write-runbook-and-handoff, or sde/deploy-plan-and-release for rollback triggers · Carries: SLI-1, SLI-2, SLI-3, SLO-1, SLO-2, SLO-3 · Open: [CONFIRM: owner]; [CONFIRM: date]; [CONFIRM: query]; [CONFIRM: data]; [CONFIRM: target]; [CONFIRM: window]; [CONFIRM: threshold]; [CONFIRM: action]; [CONFIRM: enforcement point]

## Import target

Confluence — the service's SLO page.
