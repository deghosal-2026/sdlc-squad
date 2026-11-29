# Success metrics: in-place update of Pod resources

Kit 0.1.3 · Skill pmt/define-success-metrics · Schema confluence-prd-or-rfc@0.1.3

## Rollout & metrics

Upstream goals: G-1 to G-4 from the PRD draft (`pmt/draft-prd`, run-0.1.3). No metric, baseline, target, threshold, event or owner was supplied in the input, so every number and name below is `[CONFIRM]` or marked `Proposed:`.

| ID | Tier | Name | Numerator / denominator | Baseline | Target or threshold | Source | Owner |
|---|---|---|---|---|---|---|---|
| M-1 | north star | In-place resizes that complete without a container restart | Numerator: in-place resizes completed with no container restart. Denominator: in-place resize requests on running Pods. Serves G-1. | [CONFIRM: baseline] | [CONFIRM: target] | [CONFIRM: source] | [CONFIRM: owner] |
| M-2 | supporting | Failed in-place resizes that the initiating actor acts on | Numerator: failed in-place resizes where the initiating actor (user, VPA, StatefulSet or JobController) records a next step. Denominator: failed in-place resizes. Serves G-2. | [CONFIRM: baseline] | [CONFIRM: target] | [CONFIRM: source] | [CONFIRM: owner] |
| M-3 | supporting | Resizable containers that take a resize without a restart | Numerator: containers marked resizable that take a resize with no restart. Denominator: containers marked resizable that receive a resize request. Serves G-3. | [CONFIRM: baseline] | [CONFIRM: target] | [CONFIRM: source] | [CONFIRM: owner] |
| M-4 | guardrail | Container restarts caused by a resize | Numerator: container restarts attributed to a resize. Denominator: resize requests on stateful or batch Pods. Guards G-1 against the availability and cost loss the input describes. | [CONFIRM: baseline] | [CONFIRM: threshold] | [CONFIRM: source] | [CONFIRM: owner] |

Proposed: M-1 to M-4 definitions above. Reason: the input states the goals (G-1 to G-3) but no metric; each definition measures the outcome its goal names, not the feature. M-4 guards the restart cost the input's Problem section names for stateful and batch workloads.

G-4 (CRI: `UpdateContainerResources` on Windows and other runtimes, a CRI query for current CPU and memory, documented runtime behavior) has no M-n. Reason: it is a runtime outcome, not a product outcome. [CONFIRM: whether G-4 needs a product metric]

Engineering guardrails for the design's §Observability: Proposed: resize apply latency and `UpdateContainerResources` error rate. Reason: the input names that call as the apply mechanism (REQ-3 in the PRD draft). Thresholds are set in the design, not here.

| Event | Fires when | Properties | Exists today? | Serves (M-n) | Emitting owner |
|---|---|---|---|---|---|
| Proposed: `resize.requested` | A user or actor submits a CPU or memory change to a running container | [CONFIRM: properties] | [CONFIRM: exists today?] | M-1, M-3 | [CONFIRM: owner] |
| Proposed: `resize.completed` (with a restarted flag) | An in-place resize finishes, and whether the container restarted | [CONFIRM: properties] | [CONFIRM: exists today?] | M-1, M-4 | [CONFIRM: owner] |
| Proposed: `resize.not_possible` | An in-place resize cannot be applied | [CONFIRM: properties] | [CONFIRM: exists today?] | M-2 | [CONFIRM: owner] |
| Proposed: `resize.policy_set` | A container is marked resizable or not, at creation or later | [CONFIRM: properties] | [CONFIRM: exists today?] | M-3 | [CONFIRM: owner] |
| Proposed: `container.restarted` (with cause) | A container restarts, with the cause recorded | [CONFIRM: trigger] | [CONFIRM: exists today?] | M-4 | [CONFIRM: owner] |

Proposed: the event names above. Reason: no event names were supplied. The "Fires when" column for `container.restarted` needs `[CONFIRM: trigger]` before DAT can spec it.

| Review date | Decision rule | Decider |
|---|---|---|
| [CONFIRM: review date] | If M-1 has not moved ≥ [CONFIRM: target] from [CONFIRM: baseline] by the review date → hold the in-place resize feature at its current scope and revisit the flow (PRD draft Q-1). | [CONFIRM: owner] |
| [CONFIRM: review date] | If M-4 breaches [CONFIRM: threshold] → turn the in-place resize feature off. The feature flag is not supplied: [CONFIRM: flag]. | [CONFIRM: owner] |

## Handoff

To: dat/instrumentation-and-dashboard-spec (events and M-n) and pmt/draft-prd §Rollout & metrics · Carries: M-1, M-2, M-3, M-4, G-1, G-2, G-3 · Open: [CONFIRM: baseline]; [CONFIRM: target]; [CONFIRM: threshold]; [CONFIRM: review date]; [CONFIRM: owner]; [CONFIRM: source]; [CONFIRM: properties]; [CONFIRM: trigger]; [CONFIRM: exists today?]; [CONFIRM: flag]; [CONFIRM: whether G-4 needs a product metric]

## Import target

Confluence — the PRD page, as its §Rollout & metrics section.
