# Design: In-place update of Pod resources

Kit 0.1.3 · Skill sde/technical-design-and-breakdown · Schema technical-design-doc@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] · Serves: REQ-1, REQ-2, REQ-3, REQ-4, REQ-5 / US-1, US-2, US-3, US-4, US-5, US-6

## Affected modules / services
| Service / repo / path | Change | Risk |
|---|---|---|
| PodSpec container `Resources` (path and symbol: [CONFIRM: read the code]). Read from the input: "the PodSpec's container `Resources` is immutable" | Proposed: allow CPU and memory request/limit changes on a running Pod's container; every other resource type stays unchanged (PRD non-goal) | A change accepted but not applied, or applied with a restart (FM-3, FM-4) |
| Per-container resize setting on the container definition (path and symbol: [CONFIRM: read the code]) | Proposed: a new per-container setting saying whether that container may be resized without a restart (REQ-2) | Unmarked container behaves differently from the user's expectation (FM-5) |
| kubelet resize handling (path and symbol: [CONFIRM: read the code]). Input says the kubelet calls `UpdateContainerResources` and cannot query current limits | Proposed: detect a changed resource value, call the runtime, then read back the applied CPU/memory configuration through the new CRI query | Partial or lost update if the kubelet restarts mid-resize (FM-6); update rejected by the runtime (FM-1) |
| CRI `UpdateContainerResources` (path and symbol: [CONFIRM: read the code]). Read from the input: it "takes a parameter describing resources to update for **Linux** containers, and may not work for Windows or future non-Linux runtimes" | Proposed: make the parameter and behavior runtime-neutral so Windows and other runtimes apply the update (REQ-3) | Runtime in scope that cannot apply the update (FM-1); version skew between kubelet and runtime (FM-8) |
| CRI query for a container's current CPU/memory configuration (new; no existing path. Input: "no CRI mechanism" exists) | Proposed: add a query the kubelet calls to read the limits configured on a container (REQ-4) | Runtime that does not implement the query (FM-8); reported values differ from requested (FM-2) |
| Pod status reporting (path and symbol: [CONFIRM: read the code]) | Proposed: report whether the requested resources are applied, so a user or actor can see the outcome (PRD Q-1) | Actor sees no outcome for an infeasible resize (FM-4) |
| Runtime behavior documentation for `UpdateContainerResources` (location: [CONFIRM: owner], PRD REQ-5) | Proposed: a written statement of the expected runtime behavior, kept beside the CRI definition | Runtimes diverge without a stated contract |

No code was supplied beyond the quotes above. Every path and symbol is `[CONFIRM: read the code]` until the SDE pastes the files; nothing here describes a file this session has not seen. Requirement served, restated: REQ-1 to REQ-5 (the PRD's functional requirements) through US-1 to US-6; REQ-6 (non-functional) was not supplied, see Q-5.

## Data model & API / contract changes
Everything below is Proposed unless it quotes the input.

Before (from the input): container `Resources` in the PodSpec is immutable, so a resource change means recreating the Pod. `UpdateContainerResources` takes a Linux-shaped resource parameter. No CRI query exists for current CPU/memory limits.

After:

- Proposed: PodSpec container `Resources` becomes mutable for CPU and memory requests and limits on a running Pod. All other resource types, including extended resources, stay immutable (PRD non-goal). Reason: the PRD limits scope to CPU and memory.
- Proposed: a per-container resize setting on each container (REQ-2, US-4). Allowed values and when it is set (creation or later): [CONFIRM: allowed settings and when they are specified], see PRD Q-2. Default for an unmarked container is open, see PRD Q-2.
- Proposed: a Pod-visible record of the applied resources next to the requested ones, so that a user or actor can tell "requested" from "applied" (PRD Q-1). Shape: [CONFIRM: read the code].
- Proposed: `UpdateContainerResources` carries a runtime-neutral resource description, so a Windows or other non-Linux runtime can apply it (REQ-3). Runtimes in scope: [CONFIRM: runtimes].
- Proposed: a new CRI query, returning the CPU and memory configuration currently set on a container (REQ-4). Method name and message shape: [CONFIRM: read the code].
- Proposed: a "resize not possible" outcome, surfaced to the initiating actor (EC-1, G-2). What the actor sees: see PRD Q-5.

Compatibility. Proposed: the CRI query is additive, so runtimes that lack it are handled in the kubelet as "unsupported" (FM-8). Whether the PodSpec mutability change is breaking for existing clients and controllers that assume immutability: [CONFIRM: existing clients]. The change to the `UpdateContainerResources` parameter is breaking for runtimes if the Linux-shaped field is removed or reinterpreted; Proposed: keep the existing field and add the neutral one beside it, until the runtime owners confirm: [CONFIRM: runtimes].

## Flow
1. Proposed: a user or actor (VPA, StatefulSet or JobController as named in the input) changes the CPU or memory request or limit of a container in a running Pod. Observable state: the requested value differs from the applied value.
2. Proposed: the change is validated. If it is not a CPU or memory change, or would change the Pod's QoS class, the Pod's init containers, or needs another Pod evicted (all PRD non-goals), it is treated as "resize not possible" (step 6). Observable state: an infeasible outcome is recorded.
3. Proposed: the kubelet reads the container's current configuration through the new CRI query (REQ-4). Observable state: the kubelet holds the runtime's actual values.
4. Proposed: for a container whose setting allows resize without a restart (REQ-2), the kubelet calls `UpdateContainerResources` on the runtime. Observable state: the runtime applies the new values; start time and restart count are unchanged (REQ-1).
5. Proposed: the kubelet reads the configuration back through the CRI query and records the applied values on the Pod. Observable state: requested equals applied, or the mismatch is recorded (FM-2).
6. Proposed: when the resize is not possible, the Pod keeps running with its old values and the initiating actor is told, so it can decide (EC-1, G-2). The Pod's full lifecycle afterwards is not controlled here (PRD non-goal).

The kubelet, runtime and Pod status sequence is the PRD's Q-3 (an engineering feasibility question); the sequence above is a Proposed answer for the reviewer to accept or reject. Cases where a resize may still restart the container: [CONFIRM: cases where a restart is still allowed], see PRD Q-4.

## External dependencies
| DEP-n (from the program roadmap) | What this design needs | Owning team |
|---|---|---|
| DEP-1 | A CRI mechanism for the kubelet to query a container's current CPU/memory configuration (T-2, T-5) | [CONFIRM: team] |
| DEP-2 | Runtime support for `UpdateContainerResources` on Windows and other non-Linux runtimes (T-4) | [CONFIRM: team] |
| DEP-3 | Actors named in the input (users, VPA, StatefulSet, JobController) decide how to proceed on a failed resize (T-7) | [CONFIRM: team] |
| [CONFIRM: DEP-n from the program roadmap] | The owner of the PodSpec / API change (mutable container `Resources`, per-container setting); the roadmap lists no row for it (T-5, T-6) | [CONFIRM: team] |

## Failure modes & edge cases
Every Behavior cell is Proposed unless the input states it. Tolerances: [CONFIRM: tolerance].

| ID | Trigger | Behavior | Detection |
|---|---|---|---|
| FM-1 | The runtime rejects or cannot apply `UpdateContainerResources` (for example a non-Linux runtime, where the input says the call "may not work") | Proposed: the container keeps its old values and the outcome is "resize not possible" for the actor (EC-1) | Proposed: kubelet logs the runtime error and increments an update-failure counter by runtime and reason; alert threshold [CONFIRM: threshold] |
| FM-2 | After the update, the CRI query returns values different from the requested ones | Proposed: applied values are recorded as they are, and the mismatch is visible on the Pod | Proposed: a requested-versus-applied mismatch counter; threshold [CONFIRM: threshold] |
| FM-3 | The container restarts during or because of a resize, contrary to REQ-1 | Proposed: the restart is recorded against the resize that preceded it; whether it is allowed in some cases is [CONFIRM: cases where a restart is still allowed] | Proposed: a counter of container restarts within a window after a resize [CONFIRM: tolerance]; start time and restart count are the observable fields named in REQ-1 |
| FM-4 | A resize is not possible and the initiating actor is not told (EC-1) | Proposed: the infeasible outcome is always recorded on the Pod, never dropped | Proposed: a counter of infeasible resizes, compared with the number of actor-visible outcomes; threshold [CONFIRM: threshold] |
| FM-5 | A container with no or a different resize setting receives a resize (REQ-2) | Proposed: the container follows its own stated setting; the unmarked default is open (PRD Q-2) | Proposed: a log line and a counter naming the setting that applied, by container |
| FM-6 | The kubelet restarts between the runtime update and the read-back | Proposed: on restart the kubelet re-reads current values through the CRI query and reconciles with the requested ones | Proposed: a counter of reconciliations after a kubelet start; threshold [CONFIRM: threshold] |
| FM-7 | A resize request would change the Pod's QoS class, change a non-restartable init container, need eviction of another Pod, or change a non-CPU/memory resource (PRD non-goals) | Proposed: treated as "resize not possible" (FM-4 path); nothing is evicted or reshaped | Proposed: infeasible-resize counter labelled with the reason |
| FM-8 | The runtime does not implement the new CRI query (version skew) | Proposed: the kubelet marks the query "unsupported" and treats resize as not possible for that runtime | Proposed: a log line and a counter of unsupported-query responses by runtime |
| FM-9 | The node cannot satisfy an increase (race with the scheduler, a PRD non-goal) | Proposed: the same "resize not possible" outcome; no attempt to resolve the race | Proposed: infeasible-resize counter labelled with the reason |

## Observability
Engineering metrics (the product metric lives in the PRD; none was named: [CONFIRM: M-n from define-success-metrics] is not minted here). All are Proposed, since no existing metric or dashboard was supplied:

- Resize requests, applied, and infeasible, labelled by reason (FM-4, FM-7, FM-9).
- Runtime update failures by runtime and reason (FM-1).
- Requested-versus-applied mismatches (FM-2).
- Container restarts within a window after a resize (FM-3).
- Unsupported-query responses by runtime (FM-8).
- Resize latency, from the request to the applied values recorded on the Pod; threshold [CONFIRM: threshold].
- Reconciliations after a kubelet start (FM-6).

Each guardrail threshold is `[CONFIRM: threshold]`. No SLO doc was supplied, so no `SLI-n` is cited. Dashboard and alert definitions: [CONFIRM: link]. "We'll notice" is not detection: every counter above is paired with an alert or a dashboard panel (T-9). The input names no emitted analytics event, so no event task exists.

## Security & privacy
No threat model was supplied, so no `TM-n` is cited.

- Data touched: container resource requests and limits. The input shows no personal data.
- Who can reach it: Proposed: only those already allowed to update a Pod, but who may change resources on a running Pod is a new permission question: [CONFIRM: authorization rules].
- Exposed unauthenticated: not supplied: [CONFIRM: authorization rules]. Nothing in the proposal adds an unauthenticated surface.
- Abuse case, Proposed: a user raises a container's limits repeatedly to take node capacity from other Pods. The PRD excludes eviction of other Pods, so the node must refuse the increase (FM-9). The cap or quota that applies: [CONFIRM: constraints].

## Rollback
The inputs name no undo mechanics (flag platform, reversible migration, deploy revert). Each step below is Proposed, in order; mechanics: [CONFIRM: rollback mechanics].

1. Proposed: turn the gate for in-place resize off ([CONFIRM: flag platform and name]), so new resize requests are refused and the PodSpec resources return to immutable behavior.
2. Proposed: the kubelet stops calling the new CRI query and `UpdateContainerResources` for resize; the additive CRI query stays defined and unused.
3. Proposed: verify both gate states before any rollout (T-10): off means the old immutable behavior, on means the resize path.

What rollback does not undo, Proposed: resource values already applied to running containers stay in effect until they are changed again or the Pod is recreated; any actor's reaction to an earlier infeasible outcome; the per-container setting values already written to Pods, which stay on existing Pods. Whether a revert of the PR is also needed: [CONFIRM: rollback mechanics].

## Alternatives considered
| Option | Why not |
|---|---|
| Keep recreating the Pod on every resource change (status quo) | The input says stateful or batch workloads cannot withstand it without lower availability or higher cost (the problem the PRD states) |
| Restart the container in place on every resize | Does not meet REQ-1 for containers that may resize "without necessarily restarting"; kept only for the cases PRD Q-4 allows |
| One setting per Pod instead of per container | G-3 asks to specify which containers can be resized without a restart; Proposed reason: a Pod-wide setting cannot do that |
| Skip the read-back and trust the `UpdateContainerResources` return | The input says the expected runtime behavior is not well defined, and REQ-4 asks for a query; Proposed reason: without a read-back, a mismatch (FM-2) cannot be detected |
| Evict a lower-priority Pod to make room for an increase | PRD non-goal |

A choice worth its own decision record, Proposed: the PodSpec mutability change versus a new sub-resource for resize requests ([CONFIRM: read the code] to compare). Not decided here.

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | May the SDE paste the kubelet, CRI, PodSpec and Pod status code, so every `[CONFIRM: read the code]` row becomes a quoted path and symbol? | — | — |
| Q-2 | What are the existing CRI and PodSpec contracts (schemas, message shapes) and which clients and controllers assume immutable container `Resources`? | — | — |
| Q-3 | What undo mechanics exist: a flag platform, reversible changes, deploy revert? Which flag, owner and removal date? | — | — |
| Q-4 | Which runtimes are in scope for REQ-3, and which team owns each of DEP-1, DEP-2, DEP-3 and the PodSpec change? | — | — |
| Q-5 | Which constraints apply (performance, compliance, cost) and which authorization rules govern resizing a running Pod? PRD REQ-6 supplied none. | — | — |
| Q-6 | US-5 serves goal G-2 and EC-1 but the PRD has no REQ-n for it. Should PMT add one? Flag for `pmt/draft-prd`; this design cites US-5 and EC-1 only. | — | — |

Owners and needed-by dates: [CONFIRM]

Questions already open upstream are not re-asked here: PRD Q-1 (how a change is submitted and seen), PRD Q-2 (the per-container setting), PRD Q-3 (the kubelet, runtime and status sequence, answered above as a Proposed flow), PRD Q-4 (cases where a restart is allowed), PRD Q-5 (what the actor sees). PRD Q-6 (license terms for the KEP text) is not a design question and stays with PMT. Redaction: the input is public project text with no personal data; any code or logs pasted later should have customer data, credentials and internal hostnames removed first.

## Sub-tasks (Jira-ready)
Sizes are not given: no estimate scale was supplied, and an estimate is the SDM's arithmetic on this scope.

| ID | Task | Scope | DoD | Depends on | Serves | Owner |
|---|---|---|---|---|---|---|
| T-1 | Read the code and replace every `[CONFIRM: read the code]` in this design with a quoted path and symbol | kubelet resize handling, CRI `UpdateContainerResources`, PodSpec container `Resources`, Pod status (paths [CONFIRM: read the code]) | A reviewer other than the author opens the design and finds a path and symbol quoted for each Affected modules row | — | REQ-1, REQ-2, REQ-3, REQ-4, REQ-5 | [CONFIRM: owner] |
| T-2 | Add the CRI query for a container's current CPU/memory configuration | CRI definition and kubelet client (paths [CONFIRM: read the code]) | For a running container with limits set, a reviewer calls the query and sees the configured CPU and memory limits; after an update it shows the new values (US-1 AC-1, AC-2) | T-1 | US-1, REQ-4 | [CONFIRM: owner] |
| T-3 | Write the expected runtime behavior of `UpdateContainerResources` | CRI documentation (location [CONFIRM: owner]) | A runtime implementer outside the author's team finds a written statement of the behavior (US-6 AC-10) | T-1 | US-6, REQ-5 | [CONFIRM: owner] |
| T-4 | Make `UpdateContainerResources` apply on Windows and the other runtimes in scope | CRI definition; each runtime in scope ([CONFIRM: runtimes]) | For each runtime in scope, a reviewer sends an update and sees it applied and observable, as for a Linux container (US-3 AC-5, AC-6) | T-1, T-3 | US-3, REQ-3 | [CONFIRM: owner] |
| T-5 | Implement in-place resize of CPU and memory on a running container, with the read-back | kubelet resize handling; PodSpec container `Resources` mutability; Pod status | A reviewer changes CPU, then memory, on a running container and sees start time and restart count unchanged and the new values in effect (US-2 AC-3, AC-4) | T-1, T-2, T-8 | US-2, REQ-1 | [CONFIRM: owner] |
| T-6 | Add the per-container resize setting | container definition (paths [CONFIRM: read the code]) | Of two containers in one Pod, a reviewer sees the marked one take a resize without a restart and the other follow its stated setting (US-4 AC-7, AC-8) | T-1, T-5 | US-4, REQ-2 | [CONFIRM: owner] |
| T-7 | Surface "resize not possible" to the initiating actor | Pod status and kubelet (paths [CONFIRM: read the code]) | For a container whose resize is not possible, a reviewer sees the outcome recorded on the Pod and readable by the actor that initiated it (US-5 AC-9; content per PRD Q-5) | T-1, T-5 | US-5, EC-1, [CONFIRM: REQ-n for G-2, the PRD has none] | [CONFIRM: owner] |
| T-8 | Add the gate for the resize path, with owner and removal date | gate definition ([CONFIRM: flag platform and name]) | A reviewer toggles the gate and sees the resize path active when on and refused when off; owner and removal date are written beside it ([CONFIRM: removal date]) | T-1 | US-2, REQ-1 | [CONFIRM: owner] |
| T-9 | Add the metrics and alerts listed in Observability, one per FM-n | kubelet metrics, dashboard and alert config ([CONFIRM: link]) | For each of FM-1 to FM-9, a reviewer triggers the condition in a test environment and sees the paired counter move and the alert or panel show it | T-5, T-7 | US-2, US-5, REQ-1 | [CONFIRM: owner] |
| T-10 | Rehearse rollback with the gate in both states | gate (T-8); the Rollback steps above | A reviewer other than the author runs Rollback steps 1 to 3 and confirms the old immutable behavior with the gate off and the resize path with it on | T-5, T-8 | US-2, REQ-1 | [CONFIRM: owner] |

## Handoff
To: sde/generate-test-ideas-and-cases, then sdm/sprint-planning-and-capacity for sizes (sec/threat-model-and-security-review for the Security & privacy section) · Carries: FM-1, FM-2, FM-3, FM-4, FM-5, FM-6, FM-7, FM-8, FM-9, T-1, T-2, T-3, T-4, T-5, T-6, T-7, T-8, T-9, T-10 · Open: [CONFIRM: read the code]; [CONFIRM: runtimes]; [CONFIRM: team]; [CONFIRM: DEP-n from the program roadmap]; [CONFIRM: allowed settings and when they are specified]; [CONFIRM: cases where a restart is still allowed]; [CONFIRM: existing clients]; [CONFIRM: rollback mechanics]; [CONFIRM: flag platform and name]; [CONFIRM: removal date]; [CONFIRM: authorization rules]; [CONFIRM: constraints]; [CONFIRM: tolerance]; [CONFIRM: threshold]; [CONFIRM: link]; [CONFIRM: M-n from define-success-metrics]; [CONFIRM: REQ-n for G-2, the PRD has none]; [CONFIRM: owner]; [CONFIRM: name]; [CONFIRM: date]

## Import target
Confluence — the RFC / tech design page.
Also: the Sub-tasks table imports as Jira sub-tasks; link the page from the GitHub tracking issue.
