# SLOs and error budgets — POST /v1/invoices on ledger-api

Kit 0.1.3 · Skill sre/define-slos-and-error-budgets · Schema slo-and-error-budget@0.1.3

> Status: Draft · Owner: [CONFIRM: name] (input names Callum Reid as SRE on point) · Last updated: [CONFIRM: date] · Data window: 2026-11-01 to 2026-11-28 · Source: Prometheus export pasted in the input (http_requests_total, route=/v1/invoices, method=POST)

## Scope

- Covers POST /v1/invoices on ledger-api, called from the web app and from the API by small-business accountants who create invoices. The export does not split by client, so both paths are in every figure.
- Data window: 28 days, 2026-11-01 to 2026-11-28, one fixed window. The target is stated as "rolling 28 days". One fixed window gives the figure for that window only (Q-5).
- The 2026-11-11 database failover is inside the window and is included, as you asked. The export has no daily split, so its share of the 5xx count is not known (Q-4).
- Not represented: any request outside this route and method, and any client split.

## SLIs

| ID | SLI | Good event | Valid event | Query (source) | Measured over the data window |
|---|---|---|---|---|---|
| SLI-1 | Availability | Valid request whose response is not 5xx | POST /v1/invoices request whose response is not 4xx | http_requests_total, route=/v1/invoices, method=POST (Prometheus export); query text [CONFIRM: query] | 4,113,820 ÷ 4,120,000 = 99.85% |
| SLI-2 | Latency | Valid request with duration ≤ 400 ms (histogram bucket le=0.4s) | Same as SLI-1 | Latency histogram, valid requests, bucket le=0.4s (export); query text [CONFIRM: query] | 3,978,000 ÷ 4,120,000 = 96.55% |
| SLI-3 | PDF freshness | Invoice PDF available within 60 s of creation | Proposed: successful invoice creations (2xx). Reason: freshness applies only to created invoices; the input does not define it | No export exists for this metric; query [CONFIRM: query] | [CONFIRM: data] |

## SLOs

| ID | SLI | Target | Window | Target source | Measured attainment |
|---|---|---|---|---|---|
| SLO-1 | SLI-1 | ≥ 99.9% | Rolling 28 days (stated); export is fixed (Q-5) | User: "Targets I chose" | 99.85%, below target |
| SLO-2 | SLI-2 | ≥ 95% of valid requests ≤ 400 ms | Rolling 28 days (stated); export is fixed (Q-5) | User: "Targets I chose" | 96.55%, met |
| SLO-3 | SLI-3 | [CONFIRM: target] | [CONFIRM: window] | None supplied (input: "no target for it") | — |

## Error budget

| SLO | Budget (fraction) | Budget (events, at the data window's volume) | Consumed in the data window | Remaining | Burn rate |
|---|---|---|---|---|---|
| SLO-1 | 0.1% (1 − 0.999) | 4,120 | 6,180 = 150.0% | −2,060 (spent) | 1.50 |
| SLO-2 | 5% (1 − 0.95) | 206,000 | 142,000 = 68.9% | 64,000 (31.1%) | 0.69 |
| SLO-3 | — | — | — | — | — |

Arithmetic:

- Valid events = 4,158,400 − 38,400 (4xx) = 4,120,000. The latency histogram's +Inf bucket is also 4,120,000, so the denominators agree.
- SLO-1: bad events = 6,180 (5xx). Budget = (1 − 0.999) × 4,120,000 = 4,120. Consumed = 6,180 ÷ 4,120 = 150.0%. Remaining = 4,120 − 6,180 = −2,060. Burn rate = (6,180 ÷ 4,120,000) ÷ 0.001 = 0.0015 ÷ 0.001 = 1.50.
- SLO-2: bad events = 4,120,000 − 3,978,000 = 142,000 valid requests over 400 ms. Budget = (1 − 0.95) × 4,120,000 = 206,000. Consumed = 142,000 ÷ 206,000 = 68.9%. Remaining = 206,000 − 142,000 = 64,000 (31.1%). Burn rate = (142,000 ÷ 4,120,000) ÷ 0.05 = 0.0345 ÷ 0.05 = 0.69.
- Budgets in events assume the export's volume: 4,120,000 valid events over the 28 days.
- Sensitivity: the 6,180 5xx include the 2026-11-11 failover. With no daily counts ([CONFIRM: daily 5xx counts]), the arithmetic cannot say whether SLO-1 would be spent without those days.
- SLO-3 has no target, so no budget is computed for it.

## Burn-rate alerts

| Alert | SLO | Long window | Short window | Burn-rate threshold | Action | Threshold source |
|---|---|---|---|---|---|---|
| Availability burn | SLO-1 | [CONFIRM: long window] (candidate: 1 h, not adopted) | [CONFIRM: short window] | [CONFIRM: threshold] (candidate 14.4x, not adopted) | [CONFIRM: action] | [CONFIRM: team paging policy] |
| Latency burn | SLO-2 | [CONFIRM: long window] | [CONFIRM: short window] | [CONFIRM: threshold] | [CONFIRM: action] | [CONFIRM: team paging policy] |

Formula: burn rate = observed bad fraction ÷ (1 − target). For SLO-1 that is error rate ÷ 0.001. If 14.4x were adopted, it would mean an error rate of 14.4 × 0.001 = 1.44% over the long window. For SLO-2 it is slow fraction ÷ 0.05. No alert row for SLO-3 until it has a target.

## Error-budget policy

Current state: SLO-1 is spent (150.0% consumed), so the spent-state action applies today. SLO-2 is partly consumed (68.9%).

| Budget state | Action | Who acts | Consulted |
|---|---|---|---|
| SLO-1 spent (≥ 100% consumed), applies today | Freeze non-critical deploys; lift when decided (user's stated action) | [CONFIRM: who enforces the freeze] | Priya Raman (SDM), who decides when to lift |
| SLO-1 partly consumed (> 0%, < 100%) | [CONFIRM: action] | [CONFIRM: owner] | [CONFIRM: consulted] |
| SLO-2 spent (≥ 100% consumed) | [CONFIRM: action] (whether the freeze applies, see Q-2) | [CONFIRM: owner] | [CONFIRM: consulted] |
| SLO-2 partly consumed (> 0%, < 100%), applies today | [CONFIRM: action] | [CONFIRM: owner] | [CONFIRM: consulted] |

## Not SLOs

- M-1 "duplicate invoices created", threshold 0: zero tolerance, so no budget and not an SLO. The design says writes use an idempotency key. No deploy plan or launch checklist was supplied, so the enforcement point is [CONFIRM: enforcement point]. Counts are not in the export: [CONFIRM: data] (Q-9).
- FM-2 "invoice created without a ledger entry": must never happen (input). Zero tolerance, no budget. Enforcement point [CONFIRM: enforcement point]. Detection count [CONFIRM: data] (Q-9).

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Do you adopt "14.4x over 1 h" for the availability burn alert? You said you do not know. What short window pairs with it, and what action does each burn alert take? | — | — |
| Q-2 | When the budget is spent, does the non-critical deploy freeze apply to SLO-1 only, to SLO-2 too, or to both? Who executes the freeze, and what counts as non-critical? | — | — |
| Q-3 | What action applies to each partly consumed state? Nothing is decided for these states. Who acts and who is consulted? | — | — |
| Q-4 | Can you paste daily 5xx counts for 2026-11-01 to 2026-11-28? They show how much of the 6,180 came from the 2026-11-11 failover and whether SLO-1 is spent without it. | — | — |
| Q-5 | Is the target a rolling 28-day window or the fixed window 2026-11-01 to 2026-11-28? A rolling figure needs daily counts. | — | — |
| Q-6 | Latency: is the good event "≤ 400 ms" (bucket le=0.4s, what the export counts) or "< 400 ms" (your words)? As exported, a fast 5xx counts as good latency. Keep that? | — | — |
| Q-7 | 4xx is excluded as the customer's problem. The export gives only the 4xx total. Confirm that 429 (rate limit) stays excluded too. | — | — |
| Q-8 | PDF freshness: what target do you want, does the proposed valid event (successful creations, 2xx) fit, and what metric export can show "available within 60 s of creation"? | — | — |
| Q-9 | For M-1 and FM-2: what counts do you have, and where is the enforcement point (a deploy plan rollback trigger or the launch checklist)? | — | — |

Owners and needed-by dates: [CONFIRM]

## Handoff

To: sre/write-runbook-and-handoff (each paging alert needs an RB-n entry); sde/deploy-plan-and-release (budget-spent freeze as a rollback trigger) · Carries: SLI-1, SLI-2, SLI-3, SLO-1, SLO-2 (SLO-3 has no target yet) · Open: [CONFIRM: threshold], [CONFIRM: action], [CONFIRM: who enforces the freeze], [CONFIRM: owner], [CONFIRM: consulted], [CONFIRM: target], [CONFIRM: window], [CONFIRM: long window], [CONFIRM: short window], [CONFIRM: team paging policy], [CONFIRM: enforcement point], [CONFIRM: daily 5xx counts], [CONFIRM: query], [CONFIRM: data], [CONFIRM: name], [CONFIRM: date]

## Import target
Confluence — the service's SLO page.
