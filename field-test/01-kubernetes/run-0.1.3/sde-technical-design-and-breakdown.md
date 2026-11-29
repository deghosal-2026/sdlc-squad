# Design: In-place update of Pod resources

Kit 0.1.3 · Skill sde/technical-design-and-breakdown · Schema technical-design-doc@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] · Serves: REQ-1, REQ-2, REQ-3, REQ-4, REQ-5 (US-n: [CONFIRM: US-n from pmt/slice-mvp-and-stories]); REQ-6 supplied no requirement

## Affected modules / services

No code was pasted. The input quotes two symbols and no file paths, so no row below can name a path read from code. Every path is [CONFIRM: read the code].

| Service / repo / path | Change | Risk |
|---|---|---|
| PodSpec container `Resources` (path: [CONFIRM: read the code]). Input: "the PodSpec's container `Resources` is immutable" | CPU and memory request/limit of a running container become changeable (REQ-1). How the change is submitted: [CONFIRM: read the code] | FM-1, FM-4, FM-6 |
| Per-container "may be resized without a restart" setting (field, path and allowed values: [CONFIRM: read the code]; allowed values are PRD Q-2) | New per-container setting (REQ-2) | FM-5 |
| Kubelet (path and symbols: [CONFIRM: read the code]) | Reads current container CPU/memory configuration through a CRI query and applies updates through `UpdateContainerResources` (REQ-1, REQ-4). Sequence is PRD Q-3 | FM-1, FM-3, FM-4 |
| CRI `UpdateContainerResources` (path: [CONFIRM: read the code]). Input: it "takes a parameter describing resources to update for **Linux** containers, and may not work for Windows or future non-Linux runtimes" | Work for Windows and other non-Linux runtimes (REQ-3); expected runtime behavior documented (REQ-5) | FM-2 |
| CRI query for a container's current CPU/memory limits (does not exist: input says "no CRI mechanism"; path of the CRI definition: [CONFIRM: read the code]) | New query (REQ-4) | FM-3 |
| Container runtimes in scope (names: [CONFIRM: runtimes]) | Implement the updated `UpdateContainerResources` behavior and the new query | FM-2, FM-3 |
| Documentation of expected runtime behavior (location and owner: [CONFIRM: owner]) | New written statement (REQ-5) | none identified in the input; [CONFIRM: risk] |

## Data model & API / contract changes

Before (as the input states): the PodSpec's container `Resources` is immutable, so a resource change means recreating the Pod. `UpdateContainerResources` takes a parameter describing resources to update for Linux containers. The kubelet has no CRI mechanism to query the CPU/memory limits currently configured on a container. The runtime behavior of `UpdateContainerResources` is not well defined or documented.

After (as the PRD requires; field names, message shapes and signatures are not supplied and stay open):

- PodSpec container `Resources`: CPU and memory request/limit changeable on a running Pod without by itself restarting the container (REQ-1). Field shape and validation: [CONFIRM: read the code]. Only CPU and memory: extended resources and any other resource type are PRD non-goals.
- New per-container setting for "may be resized without a restart" (REQ-2). Name, location and allowed settings: [CONFIRM: allowed settings] (PRD Q-2).
- `UpdateContainerResources`: parameter shape that is not Linux-specific, so it works for Windows and other non-Linux runtimes (REQ-3). New signature: [CONFIRM: read the code].
- New CRI query returning the CPU and memory limits currently configured on a container (REQ-4). Request and response shape: [CONFIRM: read the code].
- Documented expected runtime behavior of `UpdateContainerResources` (REQ-5).

Backwards compatibility: whether any of these is a breaking change for existing runtimes, kubelet versions or API clients is not supplied: [CONFIRM: existing clients and runtimes]. No change is called non-breaking here, and none is called breaking, until the code is read.

## Flow

The PRD names the actors and calls but not their order (PRD Q-3). The sequence below follows the PRD's system-flow sentence and is [CONFIRM: sequence]; it is not a verified order.

1. The user, or an actor such as VPA, StatefulSet or JobController, changes the CPU or memory request or limit of a container in a running Pod. Observable state: the desired value differs from the value in effect. Submission path: [CONFIRM: submission path] (PRD Q-1).
2. The kubelet reads the container's current CPU/memory configuration through the new CRI query (REQ-4).
3. The kubelet applies the update through `UpdateContainerResources` on Linux, Windows or another runtime (REQ-3).
4. Success: the container's start time and restart count are unchanged and the new values are in effect (REQ-1). The new CRI query returns the new CPU and memory values (REQ-4).
5. Not possible: the initiating actor decides how to proceed (EC-1, G-2). What it is told and how: [CONFIRM: what the actor is told] (PRD Q-5). The Pod's full lifecycle after the failure is not controlled here (PRD non-goal).
6. Where and how the user sees the outcome of steps 4 and 5: [CONFIRM: outcome visibility] (PRD Q-1).

## External dependencies

| DEP-n (from the program roadmap) | What this design needs | Owning team |
|---|---|---|
| DEP-1 | A CRI mechanism for the kubelet to query a container's current CPU/memory configuration (REQ-4; T-1) | [CONFIRM: team] |
| DEP-2 | Runtime support for `UpdateContainerResources` on Windows and other non-Linux runtimes (REQ-3; T-3) | [CONFIRM: team] |
| DEP-3 | Actors named in the input (users, VPA, StatefulSet, JobController) decide how to proceed on a failed resize (G-2; T-7) | [CONFIRM: team] |

The roadmap's needed-by dates, status and which milestone each blocks are [CONFIRM] there and stay so here. This design does not state a sequence between milestones.

## Failure modes & edge cases

| ID | Trigger | Behavior | Detection |
|---|---|---|---|
| FM-1 | An in-place resize is not possible for a container (EC-1) | The initiating actor decides how to proceed. The Pod's full lifecycle is not controlled here. What the actor is told: [CONFIRM: what the actor is told] | [CONFIRM: metric or event that records a resize that could not be applied] |
| FM-2 | A resource update is sent to a Windows or other non-Linux runtime and the runtime does not apply it (the input says the call "may not work" there) | [CONFIRM: behavior; tolerance: [CONFIRM: tolerance]] | Condition: the new CRI query (REQ-4) returns values different from the requested ones after the update. Alert or log that raises it: [CONFIRM: alert or log] |
| FM-3 | The CRI query returns CPU/memory limits that differ from what the runtime has applied, or the runtime does not implement the query | [CONFIRM: kubelet behavior] | [CONFIRM: metric or log that compares queried values with requested values] |
| FM-4 | The container restarts during an in-place resize although REQ-1 says the change does not by itself restart it | Cases where a restart is still allowed are PRD Q-4: [CONFIRM: restart cases] | Condition: container start time or restart count differs before and after the change. Metric or event that records it: [CONFIRM: metric or event] |
| FM-5 | A resize is submitted for a container whose setting does not allow resize without a restart (REQ-2) | [CONFIRM: behavior; allowed settings are PRD Q-2] | [CONFIRM: metric, log or event] |
| FM-6 | A change is submitted that the PRD lists as a non-goal: QoS class change, non-restartable InitContainer resources, extended or non-CPU/memory resources, or CPU/memory manager policy other than `None` | [CONFIRM: behavior; the PRD gives no reason or handling for these] | [CONFIRM: metric, log or event] |
| FM-7 | The resize is submitted while the scheduler is placing or has placed the Pod (race with the scheduler) | Out of scope: PRD non-goal "Resolving race conditions with the scheduler". Effect on this design not assessed: [CONFIRM: effect] | Not assessed: [CONFIRM: detection] |

Edge cases beyond EC-1: the PRD lists none ([CONFIRM: edge cases]). Stale-state and retry tolerances for the kubelet/runtime exchange are not supplied: [CONFIRM: tolerance].

## Observability

Engineering metric (latency, error rate, saturation): none supplied. Candidates are Q-lines, not content: [CONFIRM: engineering metric]. Its threshold: [CONFIRM: threshold]. Dashboard: [CONFIRM: link].

What must be observable for the detection paths above to exist:

- A record of each resize outcome (applied, not possible, restarted), so FM-1 and FM-4 have a detection path: [CONFIRM: metric, log or event names].
- The result of the new CRI query compared with the requested values, for FM-2 and FM-3: [CONFIRM: metric or log].
- Events emitted: the input names none. No event task is minted; analytics events are [CONFIRM: EV-n from dat/instrumentation-and-dashboard-spec].

No SLO doc was supplied: [CONFIRM: SLI-n from sre/define-slos-and-error-budgets]. Product metric and guardrail stay in the PRD ([CONFIRM: M-n from define-success-metrics]).

## Security & privacy

No threat model or privacy review was supplied ([CONFIRM: TM-n from sec/threat-model-and-security-review]; [CONFIRM: PD-n from sec/privacy-review]), and no code was read, so this section does not say "none".

- Data touched: container CPU and memory request/limit values on a running Pod; the per-container resize setting. Personal data: none seen in the input.
- Who can reach it: who may submit a resource change on a running Pod, and who may change the per-container setting: [CONFIRM: authorization].
- Exposed unauthenticated: [CONFIRM: read the code].
- Abuse case: the input names none. What stops an actor from raising a running container's resources beyond what the node or its owner allows is [CONFIRM: limit or mechanism]. Whether the PRD's non-goal on eviction of lower-priority Pods leaves a gap here: [CONFIRM: effect].

## Rollback

The input names no undo mechanics: no flag platform, no migration, no deploy revert (PRD phasing and flag: [CONFIRM: phasing and flag]). So no step is asserted. Ordered steps, to be filled from the user's facts:

1. [CONFIRM: flag name, and the step that turns it off]
2. [CONFIRM: next undo step, in order]
3. [CONFIRM: further undo steps]

Both flag states (on and off) are verified before rollout: [CONFIRM: flag name].

What rollback does not undo: [CONFIRM: data, state and consumers affected]. Resource values already changed on running Pods, and what the new CRI query reports for them after rollback, are not stated by the input and are [CONFIRM: effect on already-resized containers].

## Alternatives considered

| Option | Why not |
|---|---|
| Recreate the Pod to change its resources (today's behavior) | The input says stateful or batch workloads cannot withstand the restart: "a restart means lower availability or higher cost". |
| Other options (a different CRI shape, a different place for the per-container setting) | The input names none: [CONFIRM: other options considered]. |

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | The pasted KEP text is public, but please confirm it carries no customer data, credentials or internal hostnames before it is shared, and remove any from code, logs and schemas you paste next (`docs/EXPORTS.md` §Redaction). | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | Which repositories, files and symbols implement the PodSpec container `Resources` validation, the kubelet resource handling and the CRI `UpdateContainerResources` call? Paste them; every Affected modules row stays [CONFIRM: read the code] until then. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | What are the existing CRI definitions and API shapes (request, response, field names) this change touches, and are the changes breaking for existing runtimes and clients? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | What undo mechanics exist (flag platform, deploy revert), and what are the phasing and flag name, owner and removal date? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | Which runtimes are in scope for REQ-3? (PRD: [CONFIRM: runtimes]) | [CONFIRM: owner] | [CONFIRM: date] |
| Q-6 | PRD questions this design cannot settle and that change the tasks: how a change is submitted and its outcome shown (PRD Q-1); allowed per-container settings (PRD Q-2); the kubelet/runtime/status sequence (PRD Q-3); the cases where a restart is still allowed (PRD Q-4); what the actor is told when a resize is not possible (PRD Q-5). Requirements stay PMT's; this is a request for the answers. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-7 | What is the engineering metric and its threshold, and which CPU/memory manager policy and runtime constraints (performance, compliance, cost) apply? PRD REQ-6 supplied none. | [CONFIRM: owner] | [CONFIRM: date] |

## Sub-tasks (Jira-ready)

Task order below is by ID, not a proposed sequence; "Depends on" lists only dependencies that follow from the design's own contents. Sizes are SDM's, not stated here.

| ID | Task | Scope | DoD | Depends on | Serves | Owner |
|---|---|---|---|---|---|---|
| T-1 | Add the CRI query that returns the CPU and memory limits currently configured on a container | CRI definition and runtime implementations: [CONFIRM: read the code]; DEP-1 | A reviewer other than the author runs an update, then the query, and the query returns the new CPU and memory values | DEP-1 | REQ-4; US-n: [CONFIRM: US-n] | [CONFIRM: owner] |
| T-2 | Write the expected behavior of a runtime handling `UpdateContainerResources` | Location: [CONFIRM: owner]; documentation only | A runtime implementer who is not the author can find a written statement of that behavior at a named location | T-1 (the statement covers the query) | REQ-5; US-n: [CONFIRM: US-n] | [CONFIRM: owner] |
| T-3 | Make `UpdateContainerResources` apply resource updates for Windows and other non-Linux runtimes | CRI `UpdateContainerResources` and the runtimes in scope: [CONFIRM: runtimes]; DEP-2 | A resource update sent to a Windows runtime is applied and observable through the T-1 query, as for a Linux container | T-1; DEP-2 | REQ-3; US-n: [CONFIRM: US-n] | [CONFIRM: owner] |
| T-4 | Allow CPU and memory request/limit changes on a running Pod's container in the PodSpec `Resources` contract, with validation that rejects anything outside CPU and memory | PodSpec container `Resources` and its validation: [CONFIRM: read the code] | A reviewer submits a CPU or memory change to a running Pod and it is accepted; a change to any other resource type is handled as stated in T-9 | — | REQ-1; US-n: [CONFIRM: US-n] | [CONFIRM: owner] |
| T-5 | Add the per-container "may be resized without a restart" setting | PodSpec container fields: [CONFIRM: read the code]; allowed settings [CONFIRM: allowed settings] | Of two containers in one Pod, the one marked resizable takes a resize without a restart, and the other follows its stated setting; checked by a reviewer through the T-1 query and the restart count | T-4 | REQ-2; US-n: [CONFIRM: US-n] | [CONFIRM: owner] |
| T-6 | Kubelet applies a requested resize through `UpdateContainerResources` without by itself restarting the container | Kubelet resource handling: [CONFIRM: read the code] | After a CPU or memory change, a reviewer sees the container's start time and restart count unchanged and the new values in effect (T-1 query) | T-1; T-3; T-4 | REQ-1, REQ-4; US-n: [CONFIRM: US-n] | [CONFIRM: owner] |
| T-7 | When a resize is not possible, give the initiating actor what it needs to decide how to proceed | Kubelet and Pod status or events: [CONFIRM: read the code]; DEP-3 | Given a resize that cannot be applied, the initiating actor (user, VPA, StatefulSet or JobController) receives the signal defined in PRD Q-5 ([CONFIRM: what the actor is told]); verified by someone other than the author | T-6; DEP-3 | EC-1, G-2; US-n: [CONFIRM: US-n] | [CONFIRM: owner] |
| T-8 | Add detection for FM-1 to FM-4: resize outcome record, query-versus-requested comparison, restart-during-resize condition | Kubelet metrics, logs or events: [CONFIRM: metric, log or event names] | Each of FM-1, FM-2, FM-3 and FM-4 has a named metric, log or event and an alert or query that a reviewer can run and see fire on a staged failure; thresholds [CONFIRM: threshold] | T-6; T-7 | REQ-1, REQ-3, REQ-4; US-n: [CONFIRM: US-n] | [CONFIRM: owner] |
| T-9 | Define and implement the handling of changes the PRD lists as non-goals (QoS class, non-restartable InitContainers, extended resources, manager policies other than `None`) | PodSpec validation: [CONFIRM: read the code] | Each listed non-goal change, when submitted, produces the behavior stated in FM-6 ([CONFIRM: behavior]); checked by someone other than the author | T-4 | REQ-1; US-n: [CONFIRM: US-n] | [CONFIRM: owner] |
| T-10 | Put the change behind a flag with both states verified, and record the flag's owner and removal date | Flag platform and flag name: [CONFIRM: flag name]; phasing: [CONFIRM: phasing and flag] | A reviewer runs the feature with the flag on and off and sees the Rollback steps work; the flag has an owner and a removal date in Jira | T-4; T-6 | REQ-1; US-n: [CONFIRM: US-n] | [CONFIRM: owner] |

## Handoff

To: sde/generate-test-ideas-and-cases, then sec/threat-model-and-security-review, sre/define-slos-and-error-budgets, and sdm/sprint-planning-and-capacity for sizes · Carries: FM-1, FM-2, FM-3, FM-4, FM-5, FM-6, FM-7, T-1, T-2, T-3, T-4, T-5, T-6, T-7, T-8, T-9, T-10 · Open: [CONFIRM: read the code]; [CONFIRM: runtimes]; [CONFIRM: team]; [CONFIRM: phasing and flag]; [CONFIRM: flag name]; [CONFIRM: US-n]; [CONFIRM: US-n from pmt/slice-mvp-and-stories]; [CONFIRM: what the actor is told]; [CONFIRM: allowed settings]; [CONFIRM: restart cases]; [CONFIRM: sequence]; [CONFIRM: submission path]; [CONFIRM: outcome visibility]; [CONFIRM: existing clients and runtimes]; [CONFIRM: engineering metric]; [CONFIRM: threshold]; [CONFIRM: tolerance]; [CONFIRM: link]; [CONFIRM: metric or event that records a resize that could not be applied]; [CONFIRM: alert or log]; [CONFIRM: metric or log that compares queried values with requested values]; [CONFIRM: metric or event]; [CONFIRM: metric, log or event]; [CONFIRM: metric, log or event names]; [CONFIRM: behavior]; [CONFIRM: kubelet behavior]; [CONFIRM: effect]; [CONFIRM: detection]; [CONFIRM: edge cases]; [CONFIRM: EV-n from dat/instrumentation-and-dashboard-spec]; [CONFIRM: SLI-n from sre/define-slos-and-error-budgets]; [CONFIRM: M-n from define-success-metrics]; [CONFIRM: TM-n from sec/threat-model-and-security-review]; [CONFIRM: PD-n from sec/privacy-review]; [CONFIRM: authorization]; [CONFIRM: limit or mechanism]; [CONFIRM: other options considered]; [CONFIRM: risk]; [CONFIRM: data, state and consumers affected]; [CONFIRM: effect on already-resized containers]; [CONFIRM: flag name, and the step that turns it off]; [CONFIRM: next undo step, in order]; [CONFIRM: further undo steps]; [CONFIRM: owner]; [CONFIRM: name]; [CONFIRM: date]

## Import target

Confluence — the RFC / tech design page.
Also: the Sub-tasks table imports as Jira sub-tasks; link the page from the GitHub tracking issue.
