# Success metrics: In-place update of Pod resources

Kit 0.1.3 · Skill pmt/define-success-metrics · Schema confluence-prd-or-rfc@0.1.3

## Rollout & metrics

**Outcome served.** G-1: container resource requests and limits can change without necessarily restarting the container. The PRD's REQ-1 test (container start time and restart count unchanged after the change) is the observable behind the north star. G-2 is covered by M-3. G-3 and G-4 have no metric here: Q-1. No baseline, target, threshold, tracked metric or tracking plan was supplied; the PRD's own open item for the existing metric and its baseline is PRD Q-7, not asked again here.

| ID | Tier | Name | Numerator / denominator | Baseline | Target or threshold | Source | Owner |
|---|---|---|---|---|---|---|---|
| M-1 | north star | Proposed: share of resize requests that take effect without a container restart. Reason: it measures the outcome in G-1, not the feature. | Resize requests on running containers that were applied with the container's restart count unchanged / resize requests submitted for running containers | [CONFIRM: baseline] | [CONFIRM: target] | [CONFIRM: source] | [CONFIRM: owner] |
| M-2 | supporting | Proposed: Pods with at least one resize request (adoption). Reason: shows whether the capability is used at all, the first link to M-1. | Running Pods with at least one resize request in the period / running Pods in the period. Population (all Pods, or stateful and batch workloads only): Q-2 | see M-1 | see M-1 | see M-1 | see M-1 |
| M-3 | supporting | Proposed: share of resize requests that cannot be done in place. Reason: it explains the gap between volume and M-1 and measures what G-2 asks actors to handle. | Resize requests that report "not possible in place" / resize requests submitted | see M-1 | see M-1 | see M-1 | see M-1 |
| M-4 | guardrail | Proposed: share of applied resizes after which the Pod fails or is left unusable. Reason: a resize that avoids a restart must not cost availability, which is the stateful and batch cost the input names. | Pods that fail or become unavailable within the window after an applied resize / resizes applied. Window length: [CONFIRM: window] | see M-1 | [CONFIRM: threshold] | see M-1 | see M-1 |

Engineering guardrails for the design's §Observability: none supplied. Proposed: time from resize request to the new values being in effect; error rate of `UpdateContainerResources` calls. Reason: both are system numbers behind M-1 that no customer reads directly. Names only; thresholds are set in the design.

| Event | Fires when | Properties | Exists today? | Serves (M-n) | Emitting owner |
|---|---|---|---|---|---|
| Proposed name: `resize_requested` | Proposed: a change to a running container's CPU or memory request or limit is submitted. [CONFIRM: trigger] | [CONFIRM: properties] | [CONFIRM: exists today] | M-1, M-2, M-3 | [CONFIRM: owner] |
| Proposed name: `resize_applied` | Proposed: the new values are in effect for the container. See `resize_requested` for trigger. | Proposed: container restart count before and after; see `resize_requested` for the rest. | see `resize_requested` | M-1, M-4 | see `resize_requested` |
| Proposed name: `resize_not_possible` | Proposed: a resize cannot be done in place and the initiating actor is told. What the actor is told is PRD Q-5. | see `resize_applied` | see `resize_requested` | M-3 | see `resize_requested` |
| Proposed name: `pod_failed_after_resize` | Proposed: a Pod fails or becomes unavailable within the M-4 window after `resize_applied`. | see `resize_applied` | see `resize_requested` | M-4 | see `resize_requested` |

Event names are proposals for the engineer to accept or change; DAT numbers them as `EV-n`.

| Review date | Decision rule | Decider |
|---|---|---|
| [CONFIRM: date] | If M-1 has not moved by at least the target from baseline by the review date: hold widening of the rollout and revisit REQ-1 and the restart cases in PRD Q-4. | [CONFIRM: owner] |
| see above | If M-4 exceeds its threshold: turn the feature's rollout flag off. The PRD supplies no flag: [CONFIRM: phasing and flag]. | see above |

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | G-3 (which containers may resize without a restart) and G-4 (CRI behavior on Windows and other runtimes) have no metric in this block. Do you want one for either? Proposed: G-3 adoption, as the share of containers in resizing Pods with the setting specified, once PRD Q-2 settles the allowed settings; G-4, a count of runtimes passing the REQ-3 test, once PRD names the runtimes. | — | — |
| Q-2 | Which Pod population is the M-2 denominator: all running Pods, or only stateful and batch workloads? | — | — |

Owners and needed-by dates: [CONFIRM]

## Handoff

To: dat/instrumentation-and-dashboard-spec, then pmt/draft-prd §Rollout & metrics · Carries: M-1, M-2, M-3, M-4 · Open: [CONFIRM: baseline]; [CONFIRM: target]; [CONFIRM: threshold]; [CONFIRM: window]; [CONFIRM: date]; [CONFIRM: owner]; [CONFIRM: source]; [CONFIRM: trigger]; [CONFIRM: properties]; [CONFIRM: exists today]; [CONFIRM: phasing and flag]

## Import target

Confluence — the PRD page, as its §Rollout & metrics section.
