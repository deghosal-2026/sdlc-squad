# Decision: Change a running container's CPU and memory in place, not by recreating the Pod

Kit 0.1.3 · Skill sde/record-decision · Schema decision-record@0.1.3

> Status: Proposed · Date: [CONFIRM: date] · Owner: [CONFIRM: name] · Deciders: [CONFIRM: names]

## Context

- Resources allocated to a Pod's containers can need to change: load increased, load decreased, or resources were set improperly (input, KEP-1287 Problem).
- Today a change needs the Pod recreated, because the PodSpec's container `Resources` is immutable (input, Problem). Stateless workloads withstand that; "stateful or batch workloads" do not, so a restart means lower availability or higher cost (input, Problem).
- The primary goal is to change container CPU and memory requests and limits "without necessarily restarting the container" (design, PRD G-1, REQ-1). The initiating actor, not the kubelet, decides what happens when an in-place resize is not possible (design, PRD G-2, EC-1). Users can choose which containers may be resized without a restart (design, REQ-2).
- The CRI has three gaps (input, Problem): `UpdateContainerResources` is described for Linux containers only, there is no CRI query for a container's current CPU/memory limits, and runtime behavior is not defined (design, REQ-3, REQ-4, REQ-5).
- The design is a Draft and every choice in it is labelled `Proposed:`. No repository code, API schema or CRI definition was supplied, so claims about existing code are `[CONFIRM: read the code]`.

## Decision

pending: the user decides. Proposed: the kubelet applies a CPU or memory change to a running container through `UpdateContainerResources` without restarting it, and reports the outcome in Pod status for the initiating actor, instead of recreating the Pod.

## Consequences

- Easier: stateful and batch workloads can change CPU and memory without a Pod recreate (input, Problem; design, REQ-1).
- Easier: the initiating actor reads the outcome and reason from Pod status and decides on a failed resize (design, EC-1).
- Harder: the CRI contract changes. The request must carry CPU and memory values a Windows or other runtime can read, and a new CRI query is added. Whether this breaks existing runtimes is `[CONFIRM: existing clients]` (design, §Data model & API / contract changes).
- Harder: Windows and other non-Linux runtimes must apply the update and answer the new query. That work is owned outside the design (design, DEP-2).
- Harder: a container whose per-container setting does not allow an in-place resize behaves per the allowed settings and `[CONFIRM: cases where a restart is still allowed]` (design, FM-8).
- Follow-up: the design's Rollback is Proposed and its undo mechanics are `[CONFIRM: undo mechanics]` (design, §Rollback; T-1, T-14).
- Follow-up: the design's tasks that carry this decision are T-1, T-6 and T-8. Their code paths are `[CONFIRM: read the code]`.

## Alternatives considered

| Option | Why not |
|---|---|
| Keep recreating the Pod on every resource change | It is the problem: "stateful or batch workloads" cannot withstand it (PRD Problem & context) |
| Always restart the container on resize instead of resizing in place | Keeps the restart cost for the same workloads. Kept only as a fallback where PRD Q-4 allows a restart |
| Let the kubelet decide silently what to do after a failed resize | PRD G-2 and the non-goal: the initiating actor decides; the kubelet only reports |

## Handoff
To: sde/technical-design-and-breakdown (the design acts on the choice once the user decides) · Carries: G-1, G-2, REQ-1, REQ-2, EC-1, FM-8, T-1, T-6, T-8 · Open: [CONFIRM: date]; [CONFIRM: name]; [CONFIRM: names]; [CONFIRM: read the code]; [CONFIRM: existing clients]; [CONFIRM: cases where a restart is still allowed]; [CONFIRM: undo mechanics]

## Import target

Confluence — the decision log.
