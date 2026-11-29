# Success metrics: In-place update of Pod resources

Kit 0.1.3 · Skill pmt/define-success-metrics · Schema confluence-prd-or-rfc@0.1.3

## Rollout & metrics

Outcome served: G-1 (primary), container resource requests and limits can change without necessarily restarting the container. M-2 serves G-3 and M-3 serves G-2. G-4 (CRI) has no metric here: see Q-2. No baselines, targets, thresholds, event lists or review date were supplied. Every such value is `[CONFIRM]`. Metric definitions marked `Proposed:` are for you to accept or reject.

| ID | Tier | Name | Numerator / denominator | Baseline | Target or threshold | Source | Owner |
|---|---|---|---|---|---|---|---|
| M-1 | north star | Resizes applied without a restart. Proposed: the outcome is a resize that takes effect with the container not restarted, one reading of "without necessarily restarting" (PRD Q-4). | Resize requests on running Pods applied with the container's start time and restart count unchanged / resize requests submitted on running Pods | [CONFIRM: baseline] | [CONFIRM: target] | [CONFIRM: source] | [CONFIRM: owner] |
| M-2 | supporting | Containers with a resize-without-restart setting specified (adoption, G-3). Proposed: shows whether users use the per-container choice behind REQ-2. | Running containers with the setting specified / running containers | [CONFIRM: baseline] | [CONFIRM: target] | [CONFIRM: source] | [CONFIRM: owner] |
| M-3 | supporting | Not-possible resizes the initiating actor is told about (G-2). Proposed: shows whether actors (user, VPA, StatefulSet, JobController) get what they need to decide how to proceed (EC-1, PRD Q-5). | Resize requests found not possible in place whose initiating actor received an outcome / resize requests found not possible in place | [CONFIRM: baseline] | [CONFIRM: target] | [CONFIRM: source] | [CONFIRM: owner] |
| M-4 | guardrail | Restarts or failures after an applied resize. Proposed: the resize must not make the workload worse than recreating the Pod today; stateful and batch workloads are the stated users. | Containers restarted or Pods failed within [CONFIRM: window] after an applied resize / applied resizes | [CONFIRM: baseline] | [CONFIRM: threshold] | [CONFIRM: source] | [CONFIRM: owner] |

Engineering guardrails for the design's §Observability: resize apply latency, kubelet resize error rate, `UpdateContainerResources` error rate per runtime.

Events needed. Proposed: the event names below are working names for DAT's instrumentation spec to confirm, which mints the `EV-n`.

| Event | Fires when | Properties | Exists today? | Serves (M-n) | Emitting owner |
|---|---|---|---|---|---|
| resize_requested | [CONFIRM: trigger] | [CONFIRM: properties] | [CONFIRM: exists today] | M-1, M-3 | [CONFIRM: owner] |
| resize_applied | [CONFIRM: trigger] | [CONFIRM: properties] | [CONFIRM: exists today] | M-1, M-4 | [CONFIRM: owner] |
| resize_not_possible | [CONFIRM: trigger] | [CONFIRM: properties] | [CONFIRM: exists today] | M-3 | [CONFIRM: owner] |
| resize_setting_specified | [CONFIRM: trigger] | [CONFIRM: properties] | [CONFIRM: exists today] | M-2 | [CONFIRM: owner] |
| container_restarted | [CONFIRM: trigger] | [CONFIRM: properties] | [CONFIRM: exists today] | M-1, M-4 | [CONFIRM: owner] |

| Review date | Decision rule | Decider |
|---|---|---|
| [CONFIRM: date] | If M-1 has not moved by at least [CONFIRM: target] from baseline by the review date, hold the rollout at its current phase and revisit the resize flow (PRD Q-1, Q-4). | [CONFIRM: owner] |
| [CONFIRM: date] | If M-4 breaches its threshold, turn off the in-place resize flag [CONFIRM: flag name]. | [CONFIRM: owner] |

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Do you accept M-1 as defined (applied with start time and restart count unchanged), given the PRD says "without necessarily restarting" and the cases where a restart is allowed are PRD Q-4? | — | — |
| Q-2 | G-4 (CRI) has no metric here, and REQ-3 to REQ-5 are testable as written. Proposed: leave G-4 to those tests rather than add a metric. Do you agree? | — | — |
| Q-3 | Which existing metric measures the primary goal, and what are the baselines? This is PRD Q-7, still open. | — | — |

Owners and needed-by dates: [CONFIRM]

## Handoff

To: dat/instrumentation-and-dashboard-spec, then pmt/draft-prd §Rollout & metrics · Carries: M-1, M-2, M-3, M-4 · Open: [CONFIRM: baseline]; [CONFIRM: target]; [CONFIRM: source]; [CONFIRM: owner]; [CONFIRM: window]; [CONFIRM: threshold]; [CONFIRM: trigger]; [CONFIRM: properties]; [CONFIRM: exists today]; [CONFIRM: date]; [CONFIRM: flag name]

## Import target

Confluence — the PRD page, as its §Rollout & metrics section.
