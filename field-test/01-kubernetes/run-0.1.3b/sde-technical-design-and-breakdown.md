# Design: In-place update of Pod resources

Kit 0.1.3 · Skill sde/technical-design-and-breakdown · Schema technical-design-doc@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] · Serves: REQ-1, REQ-2, REQ-3, REQ-4, REQ-5, US-1, US-2, US-3, US-4, US-5, US-6

Requirement pinned: a running Pod's container CPU and memory requests and limits can change "without necessarily restarting the container" (PRD G-1, REQ-1), with the CRI gaps closed (REQ-3, REQ-4, REQ-5), a per-container setting (REQ-2) and a way for the initiating actor to decide on a failed resize (G-2, EC-1). The PRD, roadmap and stories are the only inputs. No repository code, API schema or CRI definition was supplied, only the quoted input text, so every claim about existing code is `[CONFIRM: read the code]` and every design choice below is labelled `Proposed:` for you to accept or reject. PRD REQ-6 (non-functional) was supplied empty.

## Affected modules / services

| Service / repo / path | Change | Risk |
|---|---|---|
| Kubelet container-resource handling: path and symbol [CONFIRM: read the code]. Input names the kubelet as the caller of `UpdateContainerResources` and of the CPU/memory query | Proposed: the kubelet reads a container's current CPU/memory limits through the new CRI query, applies a resize through `UpdateContainerResources`, re-reads to confirm, and records the outcome | FM-1, FM-2, FM-4, FM-5, FM-9, FM-10 |
| CRI definition of `UpdateContainerResources`: path and symbol [CONFIRM: read the code]. Input: it "takes a parameter describing resources to update for **Linux** containers" | Proposed: change the request so it is not Linux-specific; document the expected runtime behavior | FM-3 |
| CRI definition, new CPU/memory query: path [CONFIRM: read the code]. Input: "no CRI mechanism for the kubelet to query the CPU/memory limits currently configured on a container" | Proposed: add one query returning the container's current CPU and memory configuration | FM-4, FM-11 |
| Windows and other non-Linux runtimes' handling of `UpdateContainerResources`: runtimes [CONFIRM: runtimes], paths [CONFIRM: read the code] | Proposed: apply the update and answer the new query; owned outside this design (DEP-2) | FM-3 |
| PodSpec container `Resources` validation: path and symbol [CONFIRM: read the code]. Input: "the PodSpec's container `Resources` is immutable" | Proposed: allow CPU and memory request/limit changes on a running Pod's container; keep every other change refused | FM-6, FM-7 |
| PodSpec per-container resize setting (new field): path [CONFIRM: read the code] | Proposed: new per-container setting naming whether that container may be resized without a restart (REQ-2) | FM-8 |
| Pod status (resize outcome reporting): path and symbol [CONFIRM: read the code] | Proposed: report, per resize, applied / in progress / not possible plus a reason, so the initiating actor can decide (EC-1) | FM-5, FM-9, FM-10 |
| CRI runtime-behavior documentation: location [CONFIRM: owner] | Proposed: write the expected runtime behavior of `UpdateContainerResources` and the query (REQ-5) | FM-3 |

## Data model & API / contract changes

No schema, API definition or CRI text was supplied. The shapes below are all `Proposed:` and carry no existing-code claim.

**CRI `UpdateContainerResources` (before):** per the input, the request carries a parameter that describes resources "for **Linux** containers"; behavior of a runtime handling it is "not well defined or documented".
**After, Proposed:** the request carries CPU and memory values in a form a Windows or other runtime can read. Reason: gap 1 and REQ-3. Field names and wire format: [CONFIRM: read the code]. Whether this breaks existing runtimes is [CONFIRM: existing clients]. Until the contract is read it is named a possibly breaking change.

**CRI query (new):** Proposed: input = container ID; output = the CPU and memory limits currently configured (REQ-4, AC-1, AC-2). Whether requests are returned too is open (Q-3).

**PodSpec container `Resources` (before):** immutable (quoted input).
**After, Proposed:** CPU and memory request/limit may change on a running container; no other resource type and no non-restartable InitContainer (PRD Non-goals). Any other change stays refused as today.

**PodSpec per-container resize setting (new, Proposed):** one setting per container with allowed values [CONFIRM: allowed settings, PRD Q-2]. Existing Pods without it: behavior [CONFIRM: default when unset].

**Pod status (new, Proposed):** per-resize outcome and reason, readable by the actor that initiated the resize. Exact fields [CONFIRM: what the actor sees, PRD Q-5].

## Flow

Proposed (answers PRD Q-3; accept or reject):

1. A user or actor (VPA, StatefulSet, JobController) changes a CPU or memory request or limit on a running container. Observable: the Pod's desired resources differ from its configured resources.
2. The API layer checks the change: CPU/memory only, restartable container only, QoS class unchanged. Observable: accepted, or refused with a reason (FM-6, FM-7).
3. The kubelet sees the desired change and reads the container's current limits through the CRI query. Observable: the Pod's resize outcome shows "in progress".
4. The kubelet checks the per-container setting and the node's room. If the resize cannot be done in place, it reports "not possible" with a reason and stops (FM-5, FM-8). Observable: the actor reads the reason from Pod status (EC-1).
5. The kubelet calls `UpdateContainerResources` on the runtime. Observable: the call succeeds or errors (FM-1, FM-3).
6. The kubelet reads the container's limits again through the CRI query and compares them with the desired values. Observable: match, or mismatch (FM-4).
7. On a match, the kubelet reports "applied". The container's start time and restart count are unchanged (AC-3, AC-4).

## External dependencies

| DEP-n (from the program roadmap) | What this design needs | Owning team |
|---|---|---|
| DEP-1 | The CRI mechanism to query a container's current CPU/memory configuration (T-2, T-3). Roadmap does not say which MS-n it blocks | [CONFIRM: team] |
| DEP-2 | Windows and other non-Linux runtimes apply `UpdateContainerResources` and answer the query (T-4, T-5) | [CONFIRM: team] |
| DEP-3 | The actors (users, VPA, StatefulSet, JobController) read the outcome and decide (T-9) | [CONFIRM: team] |
| [CONFIRM: DEP-n from the program roadmap] | PodSpec validation and Pod status changes (T-6, T-7, T-9) need review by whoever owns the Pod API; the roadmap lists no such dependency | [CONFIRM: team] |

## Failure modes & edge cases

Tolerances (how long a resize may stay "in progress", retry windows) are not supplied: [CONFIRM: tolerance]. Detection entries below are `Proposed:`; none exists today as far as this input says.

| ID | Trigger | Behavior | Detection |
|---|---|---|---|
| FM-1 | The runtime's `UpdateContainerResources` call returns an error | Container keeps its previous values; outcome reported "not possible" with the runtime's reason; the container is not restarted by the kubelet on this path | Proposed: counter of resize outcomes labelled by outcome and reason; kubelet log line with container ID and reason |
| FM-2 | The kubelet stops after calling the runtime and before recording the outcome | Proposed: on start the kubelet reads the container's limits through the CRI query and reconciles with desired values | Proposed: counter of start-up reconciliations that found a difference; kubelet log line |
| FM-3 | The runtime does not support the update (the input says the call "may not work" for Windows or non-Linux runtimes) | Reported "not possible" with reason "runtime unsupported"; no restart | Proposed: same outcome counter, reason label `runtime unsupported`, per runtime |
| FM-4 | After the update, the CRI query returns values that differ from the desired ones | Proposed: outcome "not applied, mismatch"; the desired values are kept so the next attempt retries within [CONFIRM: tolerance] | Proposed: mismatch counter labelled by runtime; kubelet log line with both value sets |
| FM-5 | The node cannot hold the increased resources (EC-1). Scheduler races are a PRD non-goal and are not resolved here | Reported "not possible" with reason; the actor decides what to do. No eviction of other Pods (PRD Non-goals) | Proposed: outcome counter, reason label `insufficient node resources`; Pod status text |
| FM-6 | The change would alter the Pod's QoS class (PRD non-goal) | Proposed: refused with a reason; whether refusal is the expected behavior is Q-2 | Proposed: refused-request counter labelled by reason at the API layer; the refusal text returned to the caller |
| FM-7 | The change targets an extended resource, another resource type, or a non-restartable InitContainer (PRD non-goals) | Proposed: refused with a reason (Q-2) | Proposed: refused-request counter, same label set |
| FM-8 | The container's per-container setting does not allow an in-place resize but a resize request arrives | Behavior depends on the allowed settings: [CONFIRM: allowed settings, PRD Q-2] and on the cases where a restart is allowed [CONFIRM: cases where a restart is still allowed] | Proposed: a Pod event whenever a resize leads to a container restart, plus the outcome counter |
| FM-9 | A resize stays "in progress" past [CONFIRM: tolerance] (stale status) | Proposed: reported "not possible" with reason `timed out`; actor decides | Proposed: gauge of the age of the oldest in-progress resize; alert threshold [CONFIRM: threshold] |
| FM-10 | A second change arrives for a container whose resize is in progress | Proposed: the latest desired values win and the earlier request is reported as superseded. PRD is silent: Q-4 | Proposed: counter of superseded resizes; log line |
| FM-11 | Version skew during rollout: a kubelet with the new flow meets a runtime without the new CRI query | Proposed: reported "not possible" with reason `runtime lacks query`, never a silent success | Proposed: outcome counter, reason label `runtime lacks query` |

## Observability

Proposed engineering metrics (the product metric is the PRD's, [CONFIRM: M-n from define-success-metrics]):

- Counter of resize outcomes labelled outcome (applied, not possible, superseded) and reason; the query that shows it: sum by outcome and reason, per node and per runtime. Dashboard: [CONFIRM: link].
- Counter of post-update mismatches (FM-4) and start-up reconciliations (FM-2).
- Gauge of the age of the oldest in-progress resize (FM-9); alert threshold [CONFIRM: threshold].
- Counter of API-layer refusals by reason (FM-6, FM-7).
- A Pod event when a resize leads to a container restart (FM-8), so the "without restart" goal can be read directly: restarts caused by resize / resizes applied. Guardrail threshold [CONFIRM: threshold].

SLO doc not supplied: each metric above has no `SLI-n` yet, [CONFIRM: SLI-n from the SRE's SLO doc]. The input names no event emitted, so no event task is minted; Pod events above are proposals (T-12).

## Security & privacy

- Data touched: container CPU/memory request and limit values, the per-container setting, and resize outcome text in Pod status. No personal data is named in the input.
- Who can reach it: whoever may change a running Pod's resources. Proposed: the same authorization as editing a Pod today; the actual model is [CONFIRM: authorization model].
- Exposed unauthenticated: this design proposes no unauthenticated surface, and the input names none.
- Abuse cases: raising resources to starve other Pods on the node (the PRD excludes eviction as a facilitation, so a resize can only be refused, FM-5); lowering resources to throttle or kill a workload. Threat IDs: [CONFIRM: TM-n from the SEC threat model]. Limits on how large a single resize may be: [CONFIRM: constraints].
- Pod status reasons must not echo runtime internals such as hostnames or paths. Proposed: reason strings come from a fixed list. Redaction of pasted material: none was supplied beyond public KEP text.

## Rollback

The inputs name no undo mechanics (flag platform, migration reversibility, deploy revert): [CONFIRM: undo mechanics]. Proposed ordered steps, none stated as decided:

1. Turn the resize path off with its feature flag, [CONFIRM: flag platform and flag name]. New resize requests are refused as today. Both flag states are verified before rollout (T-14).
2. Resizes already "in progress" are reported "not possible" with reason `feature off` so actors stop waiting (FM-9).
3. Containers keep the resource values already applied; setting them back is a normal resize by the actor, or Pod recreation as today.
4. Revert the deployed change only if step 1 is not enough: [CONFIRM: undo mechanics].

Does not undo (Proposed, to confirm): resource values already applied to running containers; per-container settings already written to Pods (reading is flag-gated, the stored values stay); any consumer that cached the old values: [CONFIRM: consumers].

Flag owner and removal date: [CONFIRM: owner], [CONFIRM: date].

## Alternatives considered

| Option | Why not |
|---|---|
| Keep recreating the Pod on every resource change | It is the problem: "stateful or batch workloads" cannot withstand it (PRD Problem & context) |
| Always restart the container on resize instead of resizing in place | Keeps the restart cost for the same workloads. Kept only as a fallback where PRD Q-4 allows a restart |
| Add a second, separate CRI call for non-Linux runtimes instead of changing `UpdateContainerResources` | Proposed: fix the existing call (PRD gap 1 and REQ-3 name it) and avoid two code paths in the kubelet. Worth a decision record if the user disagrees |
| Let the kubelet decide silently what to do after a failed resize | PRD G-2 and the non-goal: the initiating actor decides; the kubelet only reports |

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | For PMT (`pmt/draft-prd`): G-2 and EC-1 have no `REQ-n`; T-9 serves no confirmed requirement. Should one be added? (US-5 carries the same gap) | — | — |
| Q-2 | For PMT: when a resize would change QoS class, or touches an extended resource or a non-restartable InitContainer (all non-goals), is refusal the expected behavior, or is it undefined? (FM-6, FM-7) | — | — |
| Q-3 | May the CRI query return requests as well as limits? The PRD (REQ-4) says only "CPU and memory limits" | — | — |
| Q-4 | When a second resize arrives during one in progress, should the later one win (Proposed in FM-10)? | — | — |
| Q-5 | Please paste the PodSpec validation, kubelet resize code, CRI definition of `UpdateContainerResources` and the runtime code in scope, so the `[CONFIRM: read the code]` cells can be filled. Remove customer data, credentials and internal hostnames first | — | — |
| Q-6 | Which engineering guardrails and thresholds apply (resize latency, restart rate, refusal rate)? None were supplied | — | — |

Owners and needed-by dates: [CONFIRM]. PRD Q-1, Q-2, Q-4 and Q-5 remain open upstream and are cited, not re-asked here; PRD Q-3 is answered by the Proposed Flow above for the user to accept.

## Sub-tasks (Jira-ready)

| ID | Task | Scope | DoD | Depends on | Serves | Owner |
|---|---|---|---|---|---|---|
| T-1 | Add the feature flag that gates the resize path | [CONFIRM: read the code]; flag platform [CONFIRM: flag platform and flag name] | With the flag off, a CPU change on a running container is refused as today; with it on, the same change is accepted. A reviewer other than the author checks both. The flag entry holds an owner and a removal date | — | REQ-1 | [CONFIRM: owner] |
| T-2 | Define the CRI query for a container's current CPU and memory limits | CRI definition; path [CONFIRM: read the code] | A reviewer calls the query on a running container with limits set and sees those limits (AC-1) | — | REQ-4, US-1 | [CONFIRM: owner] |
| T-3 | Kubelet reads current limits through the query and re-reads after an update | Kubelet container-resource handling; path [CONFIRM: read the code] | After an update through `UpdateContainerResources`, the query returns the new CPU and memory values (AC-2) | T-2 | REQ-4, US-1 | [CONFIRM: owner] |
| T-4 | Make `UpdateContainerResources` not Linux-specific in the CRI definition | CRI definition; path [CONFIRM: read the code] | The request can carry CPU and memory values readable by a non-Linux runtime; the change is marked breaking or not breaking, with the reason, in the CRI change description [CONFIRM: existing clients] | — | REQ-3, US-3 | [CONFIRM: owner] |
| T-5 | Conformance check for each runtime in scope | Runtimes [CONFIRM: runtimes] (work owned via DEP-2) | For Windows and each other runtime in scope, a resource update sent through `UpdateContainerResources` is applied and the query shows the new values, as for a Linux container (AC-5, AC-6) | T-4, T-3 | REQ-3, US-3 | [CONFIRM: owner] |
| T-6 | Allow CPU/memory request and limit changes on a running container in PodSpec validation | PodSpec validation; path [CONFIRM: read the code] | A CPU change and a memory change on a running container are accepted; a change to any other field, an extended resource or a non-restartable InitContainer is refused with a stated reason (FM-6, FM-7) | T-1 | REQ-1, US-2 | [CONFIRM: owner] |
| T-7 | Add the per-container resize setting | PodSpec; path [CONFIRM: read the code] | Of two containers in one Pod, the one marked resizable takes a change without a restart and the other follows its stated setting (AC-7, AC-8) once the allowed settings are answered | T-6 | REQ-2, US-4 | [CONFIRM: owner] |
| T-8 | Kubelet resize flow: apply without restarting the container | Kubelet; path [CONFIRM: read the code] | After a CPU or memory change, the container's start time and restart count are unchanged and the new value is in effect (AC-3, AC-4) | T-1, T-3, T-6 | REQ-1, US-2 | [CONFIRM: owner] |
| T-9 | Report the resize outcome and reason in Pod status | Pod status; path [CONFIRM: read the code] | For a container whose resize is not possible, the initiating actor can read the reason from Pod status (AC-9, wording [CONFIRM: what the actor sees, PRD Q-5]) | T-8 | [CONFIRM: REQ-n for G-2, the PRD has none], US-5 | [CONFIRM: owner] |
| T-10 | Failure paths for refused and not-possible resizes (FM-1, FM-3, FM-5, FM-6, FM-7, FM-8) | Kubelet, API validation | For each listed failure, a reviewer triggers it and finds the container unchanged, the reason in Pod status and the matching outcome counter incremented | T-8, T-9 | REQ-1, US-5 | [CONFIRM: owner] |
| T-11 | Reconcile in-progress resizes when the kubelet starts (FM-2) and handle a superseding resize (FM-10) | Kubelet; path [CONFIRM: read the code] | A reviewer stops the kubelet mid-resize, restarts it, and the Pod ends at the desired values or "not possible"; the start-up reconciliation counter shows it | T-8 | REQ-1, US-2 | [CONFIRM: owner] |
| T-12 | Observability: outcome counter, mismatch counter, oldest-in-progress gauge, refusal counter, restart-caused-by-resize Pod event, one dashboard and the stuck-resize alert | Kubelet, API layer; dashboard [CONFIRM: link] | Each metric appears on the dashboard with a non-zero sample after a triggered resize; the alert fires on a forced stuck resize, threshold [CONFIRM: threshold] | T-8, T-9 | REQ-1, US-2 | [CONFIRM: owner] |
| T-13 | Write the expected runtime behavior of `UpdateContainerResources` and the query | Documentation location [CONFIRM: owner] | A runtime implementer who was not involved finds the written statement of the expected behavior (AC-10) | T-2, T-4 | REQ-5, US-6 | [CONFIRM: owner] |
| T-14 | Rehearse rollback: verify both flag states before rollout | Environment [CONFIRM: environment] | A person other than the author runs Rollback steps 1 and 2 and records that a resize is refused with the flag off and works with it back on | T-1, T-8, T-9 | REQ-1 | [CONFIRM: owner] |
| T-15 | Version-skew handling between kubelet and runtime (FM-11) | Kubelet, runtimes; path [CONFIRM: read the code] | Against a runtime without the new query, a resize is reported "not possible" with reason `runtime lacks query` and the outcome counter shows it | T-3, T-9 | REQ-4, REQ-1 | [CONFIRM: owner] |

PRD REQ-6 has no task: no non-functional requirement was supplied, [CONFIRM: non-functional requirements and their source]. Sizes are not shown; the estimate scale was not supplied.

## Handoff
To: sde/generate-test-ideas-and-cases, sec/threat-model-and-security-review, and sdm/sprint-planning-and-capacity for sizes · Carries: FM-1, FM-2, FM-3, FM-4, FM-5, FM-6, FM-7, FM-8, FM-9, FM-10, FM-11, T-1, T-2, T-3, T-4, T-5, T-6, T-7, T-8, T-9, T-10, T-11, T-12, T-13, T-14, T-15, Q-1, Q-2, Q-3, Q-4, Q-5, Q-6 · Open: [CONFIRM: name]; [CONFIRM: date]; [CONFIRM: owner]; [CONFIRM: team]; [CONFIRM: read the code]; [CONFIRM: runtimes]; [CONFIRM: existing clients]; [CONFIRM: allowed settings, PRD Q-2]; [CONFIRM: default when unset]; [CONFIRM: what the actor sees, PRD Q-5]; [CONFIRM: DEP-n from the program roadmap]; [CONFIRM: tolerance]; [CONFIRM: cases where a restart is still allowed]; [CONFIRM: M-n from define-success-metrics]; [CONFIRM: link]; [CONFIRM: threshold]; [CONFIRM: SLI-n from the SRE's SLO doc]; [CONFIRM: authorization model]; [CONFIRM: TM-n from the SEC threat model]; [CONFIRM: constraints]; [CONFIRM: undo mechanics]; [CONFIRM: flag platform and flag name]; [CONFIRM: consumers]; [CONFIRM: environment]; [CONFIRM: REQ-n for G-2, the PRD has none]; [CONFIRM: non-functional requirements and their source]; [CONFIRM]

## Import target

Confluence — the RFC / tech design page.
Also: the Sub-tasks table imports as Jira sub-tasks; link the page from the GitHub tracking issue.
