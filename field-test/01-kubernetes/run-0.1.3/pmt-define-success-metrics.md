# Success metrics: In-place update of Pod resources

Kit 0.1.3 · Skill pmt/define-success-metrics · Schema confluence-prd-or-rfc@0.1.3

## Rollout & metrics

Outcome served: **G-1**, container resource requests and limits can change without necessarily restarting the container (from the PRD). G-2, G-3 and G-4 have no metric in this block: the input names no measure or source for them. Whether to add one is [CONFIRM: metrics for G-2, G-3, G-4].

| ID | Tier | Name | Numerator / denominator | Baseline | Target or threshold | Source | Owner |
|---|---|---|---|---|---|---|---|
| M-1 | north star | Resource changes applied without a container restart | Resource changes to a running container's CPU or memory request or limit applied with no container restart / resource changes to a running container's CPU or memory request or limit applied | [CONFIRM: baseline] | [CONFIRM: target] | [CONFIRM: source] | [CONFIRM: owner] |
| M-2 | guardrail | [CONFIRM: guardrail, none named in the input or the PRD] | [CONFIRM: numerator / denominator] | [CONFIRM: baseline] | [CONFIRM: threshold] | [CONFIRM: source] | [CONFIRM: owner] |

Supporting metrics: none defined. The input names no adoption or volume measure for G-1 and no source to measure one from. [CONFIRM: supporting metrics, if any]

Engineering guardrails for the design's §Observability: latency, error rate. Named only; thresholds are set in the design.

| Event | Fires when | Properties | Exists today? | Serves (M-n) | Emitting owner |
|---|---|---|---|---|---|
| [CONFIRM: event name] | [CONFIRM: trigger] | [CONFIRM: properties] | [CONFIRM: exists today or needs emitting] | M-1 | [CONFIRM: owner] |
| [CONFIRM: event name] | [CONFIRM: trigger] | [CONFIRM: properties] | [CONFIRM: exists today or needs emitting] | M-2 | [CONFIRM: owner] |

| Review date | Decision rule | Decider |
|---|---|---|
| [CONFIRM: review date] | If M-1 has not moved by at least [CONFIRM: target] from baseline by [CONFIRM: review date], hold the rollout at its current phase and revisit the resize flow (the PRD's journeys and REQ-1). | [CONFIRM: owner] |
| [CONFIRM: review date] | If M-2 breaches [CONFIRM: threshold], turn the feature flag off. The flag itself is [CONFIRM: phasing and flag] in the PRD. | [CONFIRM: owner] |

## Handoff

To: pmt/draft-prd §Rollout & metrics, then dat/instrumentation-and-dashboard-spec · Carries: M-1, M-2 · Open: [CONFIRM: metrics for G-2, G-3, G-4]; [CONFIRM: baseline]; [CONFIRM: target]; [CONFIRM: source]; [CONFIRM: owner]; [CONFIRM: guardrail, none named in the input or the PRD]; [CONFIRM: numerator / denominator]; [CONFIRM: threshold]; [CONFIRM: supporting metrics, if any]; [CONFIRM: event name]; [CONFIRM: trigger]; [CONFIRM: properties]; [CONFIRM: exists today or needs emitting]; [CONFIRM: review date]; [CONFIRM: phasing and flag]

## Import target

Confluence — the PRD page, as its §Rollout & metrics section.
