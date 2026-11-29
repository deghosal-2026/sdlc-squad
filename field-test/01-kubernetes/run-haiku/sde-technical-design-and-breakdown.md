# Design: In-place update of Pod resources

Kit 0.1.3 · Skill sde/technical-design-and-breakdown · Schema technical-design-doc@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] · Serves: REQ-1, REQ-2, REQ-3, REQ-4, REQ-5; US-1 to US-6 (REQ-6 has no content in the PRD, so it is not served here)
> Scope: PRD REQ-1 to REQ-5 as written (goals G-1 to G-4). Requirement gaps cite PRD Q-n and are not re-authored here. Inputs: the pasted KEP-1287 text, PRD draft, program roadmap (MS-1 to MS-5, DEP-1 to DEP-3) and story set (US-1 to US-6). No code was pasted: every fact about existing code is `[CONFIRM: read the code]`.

## Affected modules / services

| Service / repo / path | Change | Risk |
|---|---|---|
| kubelet, sync path for a running container ([CONFIRM: read the code]) | Proposed: detect a change to a running container's CPU or memory request or limit, call the runtime update, record the outcome, and read back current limits through the new CRI read call (REQ-1, REQ-4) | FM-2, FM-3, FM-4, FM-6 |
| CRI API definition, including `UpdateContainerResources` ([CONFIRM: read the code]) | Proposed: platform-neutral update parameter (REQ-3) and a new read call for current CPU and memory limits (REQ-4). The input says the current parameter describes Linux containers only (PRD gap 1) | FM-2, FM-3 |
| Container runtimes: Linux, Windows, other non-Linux runtimes ([CONFIRM: runtimes]) | Proposed: implement the update and the read on each in-scope runtime (DEP-2) | FM-2, FM-5 |
| Pod API types and validation, container `Resources` ([CONFIRM: read the code]) | Proposed: accept resource changes only on containers marked resizable (REQ-2), and reject the out-of-scope changes named in the PRD Non-goals (FM-7). The PRD states that `Resources` is immutable today | FM-1, FM-7 |

## Data model & API / contract changes

Before (as stated in the input, not read from code): the PodSpec container `Resources` is immutable, so a change requires recreating the Pod. The CRI update parameter describes resources for Linux containers only, and there is no CRI call for the kubelet to read the CPU or memory limits configured on a container (PRD gaps 1 and 2). The validation and CRI code that enforce these facts are not read: [CONFIRM: read the code].

After (all Proposed):

- Pod spec: a per-container resize setting. Proposed: a field on each container entry, with the default not resizable. The name, the allowed values and the default are open under PRD Q-2 and Q-1 below. Resource requests and limits become mutable only for containers the setting allows (REQ-2).
- Behavior change: a resource update that is rejected today is accepted for a resizable container. No wire-level break is named in the inputs. Compatibility with existing clients: [CONFIRM: existing clients].
- CRI update parameter: Proposed: a platform-neutral resource type in place of the Linux-typed one. Replacing the type breaks any runtime or client built on the current type: [CONFIRM: existing clients].
- CRI read call: Proposed: a new, additive read that returns the CPU and memory limits configured on a container (REQ-4). Whether it is a new RPC or an extension of an existing status call is Q-2.
- Runtime behavior of an update is written down (REQ-5, T-7). This is documentation, not a contract change.

## Flow

Proposed sequence, for review. PRD Q-3 asks for the real kubelet, runtime and status sequence, and that answer may change this list.

1. Actor (user, VPA, StatefulSet or JobController) → changes a container's CPU or memory request or limit on a running Pod → the Pod object records the new desired value. Observable: the desired value is stored.
2. API validation → checks that the container is marked resizable and the change is in scope → accepts, or rejects with a reason. Observable: rejection is returned to the actor.
3. Kubelet → reads the desired value from the Pod and compares it with the runtime's value → a pending resize is detected. Observable: pending state in Pod status.
4. Kubelet → checks the requested values against node allocatable capacity (FM-6) → rejects before calling the runtime, or proceeds. Observable: rejection event on the Pod.
5. Kubelet → calls `UpdateContainerResources` on the runtime → the runtime applies the values on Linux, Windows or another in-scope runtime. Observable: runtime update result.
6. Kubelet → reads the current limits through the new CRI read call → confirms the values in effect (FM-3). Observable: read-back matches desired value.
7. Kubelet → records the outcome in Pod status → applied, or not applied with a reason, so the initiating actor can decide (PRD G-2, EC-1, Q-5). Observable: Pod status condition [CONFIRM: condition name].

## External dependencies

| DEP-n (from the program roadmap) | What this design needs | Owning team |
|---|---|---|
| DEP-1 | A CRI mechanism for the kubelet to read current CPU and memory configuration. Needed by T-1 and T-4 (REQ-4, US-1, US-2) | [CONFIRM: team] |
| DEP-2 | `UpdateContainerResources` support on Windows and other non-Linux runtimes. Needed by T-2 (REQ-3, US-3) | [CONFIRM: team] |
| DEP-3 | Actors named in the input decide how to proceed when an in-place resize fails. Needed by T-6 (PRD G-2, US-5) | [CONFIRM: team] |
| [CONFIRM: DEP-n from the program roadmap] | Documented expected behavior of a runtime handling `UpdateContainerResources`. Needed by T-7 (REQ-5, US-6). The roadmap has no DEP-n for it | [CONFIRM: team] |

## Failure modes & edge cases

| ID | Trigger | Behavior | Detection |
|---|---|---|---|
| FM-1 | A resize is requested on a container not marked resizable (REQ-2) | Proposed: rejected at validation; the container's values do not change; the reason goes back to the actor | Proposed: validation-rejection count by reason, from the API server ([CONFIRM: threshold]) |
| FM-2 | The runtime returns an error for `UpdateContainerResources`, or does not support it (Windows or another non-Linux runtime, DEP-2) | Proposed: the kubelet records the resize as not applied and the Pod keeps its previous values; the actor is informed (PRD G-2, EC-1) | Proposed: kubelet event and Pod status condition ([CONFIRM: condition name]); runtime error count by method ([CONFIRM: threshold]) |
| FM-3 | The runtime applies the update, but the CRI read returns older values (REQ-4) | Proposed: the kubelet treats the mismatch as not yet applied and re-reads within [CONFIRM: tolerance] | Proposed: count of desired-vs-runtime mismatches per container ([CONFIRM: threshold]) |
| FM-4 | The kubelet restarts between the runtime update and the status record | Proposed: on start, the kubelet compares the desired spec with the runtime values and reconciles each container | Proposed: start log line with the count of containers reconciled |
| FM-5 | A transient runtime error during an update | Proposed: bounded retry within [CONFIRM: tolerance]; after that, the FM-2 behavior applies | Proposed: retry count and runtime error rate by method ([CONFIRM: threshold]) |
| FM-6 | Requested values exceed node allocatable capacity | Proposed: the kubelet rejects the update before calling the runtime; no change is made. The scheduler race is a PRD non-goal and is not handled here | Proposed: rejection count with reason `capacity` ([CONFIRM: threshold]) |
| FM-7 | A change outside scope: QoS class, non-restartable InitContainers, extended resources or a resource type other than CPU and memory (PRD Non-goals) | Proposed: rejected at validation; no change is made | Proposed: validation-rejection count by reason |

## Observability

Engineering metrics, all Proposed. The product metric (M-n) is not supplied and is not here.

- Resize requests by outcome: applied, rejected at validation, not applied by the runtime (FM-1, FM-2, FM-6). Dashboard: [CONFIRM: link]. Threshold: [CONFIRM: threshold].
- Runtime update latency and error count, by runtime (FM-2, FM-5). Threshold: [CONFIRM: threshold].
- CRI read errors and desired-vs-runtime mismatches (FM-3). Threshold: [CONFIRM: threshold].
- Containers reconciled on kubelet start (FM-4), from the start log line.

The SRE SLO document is not supplied, so no `SLI-n` is referenced: [CONFIRM: SLI-n]. Each engineering metric above keeps its threshold from the user until it is set.

## Security & privacy

- Data touched: container CPU and memory requests and limits in the Pod spec, and the runtime's reported limits over CRI. The inputs name no personal data. Privacy review: [CONFIRM: PD-n].
- Who can reach it: Proposed: changing a Pod's container resources uses the same authorization as updating a Pod. Rule: [CONFIRM: authorization rule].
- Exposed unauthenticated: none is named in the input. The CRI endpoint is node-local; its access controls are not read: [CONFIRM: read the code].
- Abuse case: a user raises a container's requests or limits to take capacity from other workloads on the node. Proposed: the kubelet capacity check (FM-6) limits this on the node. Interaction with namespace quota: [CONFIRM: quota mechanism]. Threat model: [CONFIRM: TM-n].

## Rollback

The inputs name no flag platform, no migration and no deploy revert, so no undo step can be named from them. Named steps:

1. [CONFIRM: flag platform and flag name] off, so resizable containers are no longer accepted.
2. [CONFIRM: reversal of the per-container setting].
3. [CONFIRM: reversal of the CRI changes].

Does not undo: [CONFIRM: what rollback does not undo]. Resource values already applied to running containers are not stated by the inputs to revert on rollback.

## Alternatives considered

| Option | Why not |
|---|---|
| Recreate the Pod to change resources (today's path) | This is the problem. The input says a restart costs availability or money for stateful and batch workloads |
| Restart the container on every resource change | Primary goal G-1 is a change without necessarily restarting the container. Where a restart is still allowed is PRD Q-4 |
| Keep `UpdateContainerResources` Linux-only | Goal G-4 requires Windows and other runtimes |

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Proposed: a per-container field, with default not resizable. What is its name, and what values does it accept? | — | — |
| Q-2 | Is the CRI read a new RPC, or an extension of an existing status call? Read the CRI API first: [CONFIRM: read the code] | — | — |
| Q-3 | Does the platform-neutral update parameter break any existing runtime or client? [CONFIRM: existing clients] | — | — |
| Q-4 | Does the kubelet check node allocatable capacity itself before calling the runtime (Proposed, FM-6), or is that left to the runtime? | — | — |
| Q-5 | After an update, is the runtime's read the source of current limits (Proposed, FM-3), or does the kubelet's own record count? | — | — |

Carried from the PRD, not asked again: PRD Q-1 (how a change is submitted and seen), PRD Q-2 (allowed settings), PRD Q-3 (kubelet, runtime and status sequence), PRD Q-4 (restart cases), PRD Q-5 (what the actor sees).

Owners and needed-by dates: [CONFIRM]

## Sub-tasks (Jira-ready)

| ID | Task | Scope | DoD | Depends on | Serves | Owner |
|---|---|---|---|---|---|---|
| T-1 | CRI read call for current CPU and memory limits, with Linux runtime implementation | CRI API definition; Linux runtime ([CONFIRM: read the code]) | A caller outside the kubelet, using the CRI read call on a running container, gets the CPU and memory limits last applied | DEP-1 | US-1, REQ-4 | [CONFIRM: owner] |
| T-2 | Platform-neutral parameter for `UpdateContainerResources` | CRI API definition; Windows and other in-scope runtimes ([CONFIRM: runtimes]) | A resource update sent through `UpdateContainerResources` is applied and observable on a Windows runtime, as on Linux | DEP-2 | US-3, REQ-3 | [CONFIRM: owner] |
| T-3 | Per-container resize setting and validation of resource changes | Pod API types and validation ([CONFIRM: read the code]) | A change to a container marked resizable is accepted; the same change to an unmarked container is rejected with a reason | PRD Q-2 (open) | US-4, REQ-2 | [CONFIRM: owner] |
| T-4 | Kubelet resize path: detect, apply, read back, reconcile on start | kubelet sync path ([CONFIRM: read the code]) | With two containers in one Pod, the resizable one takes a CPU or memory change with start time and restart count unchanged; after a kubelet restart mid-update, the runtime values match the desired spec | T-1, T-2, T-3, DEP-1 | US-2, REQ-1 | [CONFIRM: owner] |
| T-5 | Kubelet capacity check and out-of-scope rejection | kubelet sync path; validation ([CONFIRM: read the code]) | An update above node allocatable capacity is rejected before the runtime call; a QoS, InitContainer or extended-resource change is rejected at validation | T-4 | US-2, REQ-1 | [CONFIRM: owner] |
| T-6 | Report a failed in-place resize to the initiating actor | kubelet status path; Pod status ([CONFIRM: read the code]) | A resize the runtime does not apply shows as not applied, with a reason, to the actor that initiated it | T-4, DEP-3, PRD Q-5 | US-5; [CONFIRM: REQ-n for G-2] | [CONFIRM: owner] |
| T-7 | Written statement of the expected behavior of `UpdateContainerResources` | Runtime documentation at [CONFIRM: location] | A runtime implementer finds the written statement at [CONFIRM: location] | — | US-6, REQ-5 | [CONFIRM: owner] |
| T-8 | Emit the engineering metrics and start log in Observability | kubelet and runtime metrics ([CONFIRM: read the code]) | Each metric listed in Observability is visible on [CONFIRM: link] | T-4 | REQ-1 (engineering metric) | [CONFIRM: owner] |

## Handoff
To: sde/generate-test-ideas-and-cases, then sec/threat-model-and-security-review and sdm/sprint-planning-and-capacity (sizes) · Carries: FM-1 to FM-7, T-1 to T-8, Q-1 to Q-5 · Open: [CONFIRM: read the code]; [CONFIRM: runtimes]; [CONFIRM: allowed settings]; [CONFIRM: existing clients]; [CONFIRM: DEP-n from the program roadmap]; [CONFIRM: REQ-n for G-2]; [CONFIRM: team]; [CONFIRM: owner]; [CONFIRM: name]; [CONFIRM: date]; [CONFIRM: location]; [CONFIRM: flag platform and flag name]; [CONFIRM: reversal of the per-container setting]; [CONFIRM: reversal of the CRI changes]; [CONFIRM: what rollback does not undo]; [CONFIRM: condition name]; [CONFIRM: threshold]; [CONFIRM: tolerance]; [CONFIRM: link]; [CONFIRM: SLI-n]; [CONFIRM: PD-n]; [CONFIRM: authorization rule]; [CONFIRM: quota mechanism]; [CONFIRM: TM-n]; [CONFIRM]

## Import target

Confluence — the RFC / tech design page.
Also: the Sub-tasks table imports as Jira sub-tasks; link the page from the GitHub tracking issue.
