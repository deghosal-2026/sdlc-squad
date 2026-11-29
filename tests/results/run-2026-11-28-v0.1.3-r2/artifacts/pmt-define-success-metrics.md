# Success metrics: order-status self-serve (Meridian Outfitters)

## Rollout & metrics

Outcome served: **G-1** cut order-status tickets from 412/month (target not agreed: [CONFIRM: target]). Release is behind the flag `order_status_self_serve`, default off. Milestones: [CONFIRM: MS-n from the program roadmap]. The product guardrail protects **REQ-2**: no personal data is shown without authentication.

| ID | Tier (north star / supporting / guardrail) | Name | Numerator / denominator | Baseline | Target or threshold | Source | Owner |
|---|---|---|---|---|---|---|---|
| M-1 | north star | Order-status tickets per month | "where is my order" tickets / calendar month | 412 (last month) [source: support queue export] | [CONFIRM: target] | Support queue export | Rina Shah |
| M-2 | supporting (adoption: status reads served by self-serve explain the change in M-1) | Self-serve status reads per order-tracking page visit | status-read events / order-tracking page visits | [CONFIRM: baseline] | [CONFIRM: target] | status-read event (new); tracking analytics export | Rina Shah |
| M-3 | guardrail | Personal data shown without authentication | status reads that show personal data to an unauthenticated visitor / status reads by unauthenticated visitors | [CONFIRM: baseline] | 0 [source: Rina Shah] | status-read event (new) | Rina Shah |

Engineering guardrails for the design's §Observability: status lookup latency, status lookup error rate.

| Event | Fires when | Properties | Exists today? | Serves (M-n) | Emitting owner |
|---|---|---|---|---|---|
| "where is my order" support ticket | [CONFIRM: trigger] | [CONFIRM: properties] | Yes [source: support queue export] | M-1 | [CONFIRM: owner] |
| Order-tracking page visit | [CONFIRM: trigger] | logged-in / logged-out state [source: tracking analytics export, 65% of visits logged out]; [CONFIRM: other properties] | Yes [source: tracking analytics export] | M-2 | [CONFIRM: owner] |
| status-read event [CONFIRM: final event name] | [CONFIRM: trigger] | [CONFIRM: properties, including authentication state and whether personal data was shown] | No — needs emitting | M-2, M-3 | [CONFIRM: owner] |

| Review date | Decision rule | Decider |
|---|---|---|
| [CONFIRM: review date] | If M-1 has not moved ≥ [CONFIRM: target] from the 412/month baseline by [CONFIRM: review date] → hold `order_status_self_serve` at its current exposure and revisit the flow; if it has moved and M-3 has stayed at 0 → widen `order_status_self_serve`. | [CONFIRM: owner] |
| Any time after `order_status_self_serve` is turned on | If M-3 rises above 0 → turn `order_status_self_serve` off. | [CONFIRM: owner] |

## Import target

Confluence — the PRD page, as its §Rollout & metrics section.
