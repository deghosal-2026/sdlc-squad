# Decision: Change a running Pod's resources in place instead of recreating it

Kit 0.1.3 · Skill sde/record-decision · Schema decision-record@0.1.3

> Status: Proposed · Date: [CONFIRM: date] · Owner: [CONFIRM: name] · Deciders: [CONFIRM: names]

## Context
- The problem (input, KEP-1287 Motivation): a Pod's container resources can need to change because the load increased, the load decreased, or the resources were set improperly. Today a change requires recreating the Pod, because the PodSpec's container `Resources` is immutable.
- The cost of recreation (input): "Many stateless workloads withstand that disruption; stateful or batch workloads do not — a restart means lower availability or higher cost."
- The goal that forces the decision (input, Goals): "allow container resource requests & limits to change without necessarily restarting the container" (primary). In the design this is REQ-1; the design also cites REQ-2 to REQ-5 for the per-container setting, the CRI changes and the runtime documentation.
- Constraints from the Container Runtime Interface (input): `UpdateContainerResources` takes a parameter describing resources for Linux containers and may not work for Windows or future non-Linux runtimes; the kubelet has no CRI mechanism to query the CPU/memory limits currently configured on a container; the expected runtime behavior is not well defined or documented.
- Scope limits from the input's Non-goals: no QoS class change, no non-restartable InitContainer resources, no extended resources or types other than CPU and memory, no CPU/memory manager policies other than the default `None`, no eviction of lower-priority Pods, no resolving scheduler race conditions, and no control of the full lifecycle of a Pod whose in-place resize failed (the initiating actor handles that).
- Source of the design: `sde-technical-design-and-breakdown.md` (Draft). No code was pasted, so how the change would be built is [CONFIRM: read the code].
- What forced a decision now: not supplied in the input: [CONFIRM: what forced the decision now].
- The pasted KEP text is public; [CONFIRM: redact before sharing] any customer data, credentials or internal hostnames that any later paste carries.

## Decision
Change the CPU and memory requests and limits of a running Pod's container in place, without by itself restarting the container (REQ-1), instead of recreating the Pod. Whether a restart is still allowed in some cases is open: [CONFIRM: restart cases].

## Consequences
- Easier: stateful and batch workloads can change their resources without the restart that the input says costs availability or money (input, Problem). Actors (users, VPA, StatefulSet, JobController) can decide how to proceed when an in-place resize is not possible (input, Goals).
- Harder: the change needs a new CRI query for a container's current CPU/memory limits (REQ-4, T-1, DEP-1) and `UpdateContainerResources` that works beyond Linux (REQ-3, T-3, DEP-2). Teams owning DEP-1, DEP-2 and DEP-3: [CONFIRM: team].
- Harder: the design adds failure modes that recreation did not have: a resize that is not possible (FM-1), a runtime that does not apply the update (FM-2), queried values that differ from applied ones (FM-3), and a restart during resize (FM-4). Detection for each is [CONFIRM: metric or event that records a resize that could not be applied].
- Follow-up: the kubelet/runtime/status sequence and how a change is submitted are [CONFIRM: sequence] and [CONFIRM: submission path].
- Follow-up: what the initiating actor is told when a resize is not possible: [CONFIRM: what the actor is told].
- Follow-up: whether the changes break existing runtimes, kubelet versions or API clients: [CONFIRM: existing clients and runtimes].
- Follow-up: rollback. The design asserts no undo steps; its Rollback is [CONFIRM: flag name, and the step that turns it off], and the effect on containers already resized is [CONFIRM: effect on already-resized containers].
- Follow-up: who may submit a resource change on a running Pod, and what stops it exceeding what the node or its owner allows: [CONFIRM: authorization]; [CONFIRM: limit or mechanism].

## Alternatives considered
| Option | Why not |
|---|---|
| Recreate the Pod to change its resources (today's behavior) | The input says stateful or batch workloads cannot withstand the restart: "a restart means lower availability or higher cost". |
| Other options (a different CRI shape, a different place for the per-container setting) | The input names none: [CONFIRM: other options considered]. |

## Handoff
To: sde/technical-design-and-breakdown (the design this decision belongs to; the user ratifies) · Carries: REQ-1, REQ-3, REQ-4, FM-1, FM-2, FM-3, FM-4, T-1, T-3, T-6 · Open: [CONFIRM: date]; [CONFIRM: name]; [CONFIRM: names]; [CONFIRM: what forced the decision now]; [CONFIRM: redact before sharing]; [CONFIRM: read the code]; [CONFIRM: restart cases]; [CONFIRM: team]; [CONFIRM: metric or event that records a resize that could not be applied]; [CONFIRM: sequence]; [CONFIRM: submission path]; [CONFIRM: what the actor is told]; [CONFIRM: existing clients and runtimes]; [CONFIRM: flag name, and the step that turns it off]; [CONFIRM: effect on already-resized containers]; [CONFIRM: authorization]; [CONFIRM: limit or mechanism]; [CONFIRM: other options considered]

## Import target
Confluence — the decision log.
