# Instrumentation and dashboard spec: In-place update of Pod resources

Kit 0.1.3 · Skill dat/instrumentation-and-dashboard-spec · Schema instrumentation-spec@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] ·
> Serves: M-1, M-2, M-3, M-4

Inputs used: the metrics block (M-1 to M-4, with its working event names), the design (FM-n, T-n, Observability) and the KEP text. Not supplied: events emitted today, the dashboard tool, warehouse tables, owners, thresholds, a privacy review (`PD-n`), the code. Every such value is `[CONFIRM]`. Every item marked `Proposed:` is for you to accept or reject. The pasted material is public KEP text with no personal data.

Source types. M-1 to M-4 measure the behavior of the kubelet, the Pod API and Pod status, not a customer action in a product. Proposed: their signals come from those components' own metrics, Pod status and Pod events, as the design names them (T-8, T-9, T-12), not from product analytics events. Each row below names its source type. The `EV-n` IDs are minted here for the measurement needs; the metrics block's working names are not agreed names.

## Events

| ID | Event name | Fires when | Properties | Exists today? | Serves (M-n) | Emitting owner |
|---|---|---|---|---|---|---|
| EV-1 | [CONFIRM: event name]. Working name `resize_requested`. Source type: Pod API / kubelet metric | A resize request is submitted on a running Pod. Proposed: counted once per request, at the API layer, before validation; whether refused or superseded requests count is [CONFIRM: denominator scope] | [CONFIRM: property name] for request ID, Pod ID, container ID | No — needs emitting. The design proposes outcome counters only (T-12) and mints no event task for the request itself. Existing code [CONFIRM: read the code] | M-1 (denominator) | [CONFIRM: owner] |
| EV-2 | [CONFIRM: event name]. Working name `resize_applied`. Source type: kubelet outcome counter, label "applied" (design Observability, T-8, T-12) | The kubelet reports a resize "applied" (design Flow step 7). Proposed: it carries the container start time and restart count before and after, so "unchanged" is checkable | [CONFIRM: property name] for request ID, container ID, start time before and after, restart count before and after, timestamp | No — needs emitting (proposed counter, T-12) | M-1 (numerator), M-4 (denominator) | [CONFIRM: owner] |
| EV-3 | [CONFIRM: event name]. Working name `resize_setting_specified`. Source type: PodSpec state, read from the Pod API | A running container has the new per-container resize setting specified (T-7). Proposed: measured as a count of containers at read time, not as an event per change | [CONFIRM: property name] for container ID, setting value | No — needs emitting. The field is new (T-7); a way to count it is [CONFIRM: source] | M-2 (numerator) | [CONFIRM: owner] |
| EV-4 | [CONFIRM: event name]. Source type: Pod API state | Running containers are counted at read time, on the same cadence as EV-3 | [CONFIRM: property name] for container ID | No — needs emitting. An existing count of running containers may serve: [CONFIRM: source] | M-2 (denominator) | [CONFIRM: owner] |
| EV-5 | [CONFIRM: event name]. Source type: Pod status field (design T-9) | An outcome and reason for a not-possible resize is written to Pod status where the initiating actor can read it. Proposed proxy for "received an outcome": the kubelet cannot see whether a user or controller read it. How "received" is observed: [CONFIRM: how an actor's receipt is measured] | [CONFIRM: property name] for request ID, outcome, reason | No — needs emitting (T-9) | M-3 (numerator) | [CONFIRM: owner] |
| EV-6 | [CONFIRM: event name]. Working name `resize_not_possible`. Source type: kubelet outcome counter, label "not possible" with reason (design FM-1, FM-3, FM-5, FM-9, FM-11; T-10, T-12) | The kubelet finds a resize not possible in place | [CONFIRM: property name] for request ID, reason | No — needs emitting (proposed counter, T-12) | M-3 (denominator) | [CONFIRM: owner] |
| EV-7 | [CONFIRM: event name]. Working name `container_restarted`. Source type: Pod status restart count or Pod event (design FM-8, T-12) | A container restarts after an applied resize, within [CONFIRM: window] of EV-2 | [CONFIRM: property name] for container ID, restart timestamp | No — needs emitting. The design proposes a Pod event for restarts caused by a resize (FM-8); an existing restart count may serve: [CONFIRM: source] | M-4 (numerator) | [CONFIRM: owner] |
| EV-8 | [CONFIRM: event name]. Source type: Pod status phase | A Pod fails within [CONFIRM: window] after an applied resize | [CONFIRM: property name] for Pod ID, failure timestamp | No — needs emitting. An existing Pod-failed signal may serve: [CONFIRM: source] | M-4 (numerator) | [CONFIRM: owner] |

Gaps and notes.

- M-1 to M-4 each have an `EV-n` behind the numerator and the denominator. Two are proxies: EV-5 for "received an outcome" (M-3) and EV-3/EV-4 as state counts for M-2.
- The design mints no event task for EV-1, EV-3, EV-4, EV-7 or EV-8 (its T-12 covers outcome counters, a restart-caused-by-resize event and a dashboard). These need tasks or an answer that an existing signal serves.
- The metrics block maps `resize_requested` to M-1 and M-3. M-3's denominator is resizes found not possible, which EV-6 serves; EV-1 is mapped to M-1 only.
- The metrics block lists `container_restarted` for M-1 as well. M-1 needs "start time and restart count unchanged", carried here by EV-2's before and after properties, not by a separate event.

## Property checks

| Event | Property | Needed for | Personal data? | Source |
|---|---|---|---|---|
| EV-1 | [CONFIRM: property name]: request ID | Joining EV-1 to its outcome (EV-2, EV-6): M-1 | [CONFIRM: PD-n from the privacy review] | [CONFIRM: source] |
| EV-1 | [CONFIRM: property name]: Pod ID, container ID | Joining and counting per container: M-1 | [CONFIRM: PD-n from the privacy review] | [CONFIRM: source] |
| EV-2 | [CONFIRM: property name]: start time before and after | "Container start time unchanged": M-1 | [CONFIRM: PD-n from the privacy review] | [CONFIRM: source] |
| EV-2 | [CONFIRM: property name]: restart count before and after | "Restart count unchanged": M-1 | [CONFIRM: PD-n from the privacy review] | [CONFIRM: source] |
| EV-2 | [CONFIRM: property name]: timestamp | Starting the window for M-4 | [CONFIRM: PD-n from the privacy review] | [CONFIRM: source] |
| EV-3 | [CONFIRM: property name]: setting value | "Setting specified": M-2 | [CONFIRM: PD-n from the privacy review] | [CONFIRM: source] |
| EV-5, EV-6 | [CONFIRM: property name]: outcome and reason | Counting not-possible resizes and outcomes shown to the actor: M-3 | [CONFIRM: PD-n from the privacy review]. The design proposes reasons from a fixed list so they do not echo hostnames or paths | [CONFIRM: source] |
| EV-7 | [CONFIRM: property name]: restart timestamp | Placing a restart inside the window: M-4 | [CONFIRM: PD-n from the privacy review] | [CONFIRM: source] |
| EV-8 | [CONFIRM: property name]: failure timestamp | Placing a Pod failure inside the window: M-4 | [CONFIRM: PD-n from the privacy review] | [CONFIRM: source] |

Dropped, not needed for any M-n: the requested CPU and memory values, the node, the runtime and the initiating actor's kind. The design's engineering counters use node and runtime labels; those go to the SRE's SLIs. The design states that no personal data is named in the input, but no privacy review was supplied, so no property is marked "No" here.

## Dashboard panels

Dashboard tool and tables: not supplied. The design's dashboard link is `[CONFIRM: link]` (T-12); it is not repeated per row.

| ID | Panel | Shows (M-n) | Definition | Query | Baseline or threshold | Owner |
|---|---|---|---|---|---|---|
| DB-1 | Resizes applied without a restart | M-1 | Resize requests on running Pods applied with the container's start time and restart count unchanged (EV-2) / resize requests submitted on running Pods (EV-1), over [CONFIRM: window] | [CONFIRM: query] | Baseline [CONFIRM: baseline]; target [CONFIRM: threshold], per M-1 | [CONFIRM: owner] |
| DB-2 | Containers with a resize setting specified | M-2 | Running containers with the setting specified (EV-3) / running containers (EV-4), at read time | [CONFIRM: query] | Baseline [CONFIRM: baseline]; target [CONFIRM: threshold], per M-2 | [CONFIRM: owner] |
| DB-3 | Not-possible resizes the actor was told about | M-3 | Not-possible resizes whose outcome reached the initiating actor (EV-5) / resize requests found not possible in place (EV-6) | [CONFIRM: query] | Baseline [CONFIRM: baseline]; target [CONFIRM: threshold], per M-3 | [CONFIRM: owner] |
| DB-4 | Restarts or failures after an applied resize | M-4 | Containers restarted (EV-7) or Pods failed (EV-8) within [CONFIRM: window] after an applied resize / applied resizes (EV-2) | [CONFIRM: query] | Baseline [CONFIRM: baseline]; threshold [CONFIRM: threshold], per M-4 (guardrail) | [CONFIRM: owner] |

## Data-quality checks

| Check | On | Rule | Threshold | Action on failure | Owner |
|---|---|---|---|---|---|
| Missing properties | EV-2 | Share of applied resizes missing start time or restart count (before or after) | [CONFIRM: threshold] | Proposed: show the missing count on DB-1 beside the ratio; the emitting owner fixes the emitter | [CONFIRM: owner] |
| Outcome without request | EV-1, EV-2, EV-6 | Outcomes (EV-2, EV-6) with no matching EV-1 by request ID. The DB-1 ratio cannot be trusted if any exist | [CONFIRM: threshold] | Proposed: mark DB-1 and DB-3 "incomplete" and ask the emitting owner to check EV-1 coverage | [CONFIRM: owner] |
| Events firing when they should not | EV-7 | Restarts counted for M-4 that are outside [CONFIRM: window] after an EV-2, or that follow a refused or superseded request | [CONFIRM: threshold] | Proposed: exclude them from DB-4 and report the count | [CONFIRM: owner] |
| Freshness of the export | EV-1 to EV-8 | Age of the latest record per event | [CONFIRM: threshold] | Proposed: mark the panel stale; the panel owner checks the export | [CONFIRM: owner] |

Engineering metrics, handed off: resize apply latency, kubelet resize error rate and `UpdateContainerResources` error rate per runtime (metrics block), plus the design's mismatch counter, start-up reconciliation counter, oldest-in-progress gauge and API refusal counter, go to the SRE's `SLI-n` and the design's §Observability. No panels or thresholds for them here.

## Handoff

To: sde/technical-design-and-breakdown for event tasks (EV-1, EV-3, EV-4, EV-7, EV-8 have none), then pmt/define-success-metrics for the proxies in EV-3, EV-4 and EV-5 and the M-1 denominator scope · Carries: EV-1, EV-2, EV-3, EV-4, EV-5, EV-6, EV-7, EV-8, DB-1, DB-2, DB-3, DB-4 · Open: [CONFIRM: event name]; [CONFIRM: property name]; [CONFIRM: read the code]; [CONFIRM: source]; [CONFIRM: PD-n from the privacy review]; [CONFIRM: window]; [CONFIRM: denominator scope]; [CONFIRM: how an actor's receipt is measured]; [CONFIRM: query]; [CONFIRM: baseline]; [CONFIRM: threshold]; [CONFIRM: link]; [CONFIRM: owner]; [CONFIRM: name]; [CONFIRM: date]

## Import target

Confluence — the analytics spec page for this initiative.
Also: the Events table pastes into the team's tracking plan, by hand.
