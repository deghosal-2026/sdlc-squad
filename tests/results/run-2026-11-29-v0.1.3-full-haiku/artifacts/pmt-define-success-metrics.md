# Order-status self-serve: success metrics

Kit 0.1.3 · Skill pmt/define-success-metrics · Schema confluence-prd-or-rfc@0.1.3

## Rollout & metrics

Goal served: **G-1**, cut "where is my order" tickets from 412 per month. Target not agreed: [CONFIRM: target].
Flag: order_status_self_serve, default off. Requirement guarded: **REQ-2**, no personal data is shown without authentication.

| ID | Tier | Name | Numerator / denominator | Baseline | Target or threshold | Source | Owner |
|---|---|---|---|---|---|---|---|
| M-1 | North star | "Where is my order" support tickets | "Where is my order" tickets / [CONFIRM: denominator], per month | 412 tickets last month | Cut from 412 per month to [CONFIRM: target] | Support queue export (last month) | Rina Shah (PMT) |
| M-2 | Supporting | Logged-out share of order-tracking page visits | Order-tracking page visits while logged out / all order-tracking page visits | 65% | [CONFIRM: target]; relationship to M-1: [CONFIRM: relationship to M-1] | Tracking analytics export | Rina Shah (PMT) |
| M-3 | Guardrail | Personal data shown without authentication | Order-status views showing personal data while logged out / [CONFIRM: denominator] | [CONFIRM: baseline] | 0 (given by Rina Shah) | [CONFIRM: source] | Rina Shah (PMT) |

Engineering guardrails for the design's §Observability: [CONFIRM: engineering guardrails].

| Event | Fires when | Properties | Exists today? | Serves (M-n) | Emitting owner |
|---|---|---|---|---|---|
| status-read event [CONFIRM: event name] | [CONFIRM: trigger] | [CONFIRM: properties] | No — needs emitting | [CONFIRM: which M-n] | [CONFIRM: owner] |

| Review date | Decision rule | Decider |
|---|---|---|
| [CONFIRM: review date] | If M-1 has not moved from 412 per month to at least [CONFIRM: target] by the review date, then hold order_status_self_serve at its current state and revisit the flow. | [CONFIRM: owner] |
| [CONFIRM: review date] (a guardrail breach acts on any date) | If M-3 is above 0 (any personal data shown without authentication), then turn off the flag order_status_self_serve. | [CONFIRM: owner] |

## Handoff

To: pmt/draft-prd §Rollout & metrics; dat/instrumentation-and-dashboard-spec for the status-read event · Carries: G-1, REQ-2, M-1, M-2, M-3 · Open: [CONFIRM: target], [CONFIRM: review date], [CONFIRM: owner], [CONFIRM: denominator], [CONFIRM: baseline], [CONFIRM: source], [CONFIRM: relationship to M-1], [CONFIRM: trigger], [CONFIRM: properties], [CONFIRM: which M-n], [CONFIRM: event name], [CONFIRM: engineering guardrails]

## Import target

Confluence — the PRD page, as its §Rollout & metrics section.
