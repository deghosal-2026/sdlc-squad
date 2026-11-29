# Decision: In-place resize of a running container's CPU and memory

Kit 0.1.3 · Skill sde/record-decision · Schema decision-record@0.1.3

> Status: Proposed · Date: [CONFIRM: date] · Owner: [CONFIRM: name] · Deciders: [CONFIRM: names]

## Context

- **Recreating the Pod for any CPU or memory change.** Today a change needs the Pod recreated, because the PodSpec container `Resources` is immutable. Source: input, Problem. Serves G-1 and REQ-1 (design, "Requirement pinned").
- **Stateful and batch workloads cannot take that restart.** A restart means lower availability or higher cost. Source: input, Problem.
- **Three CRI gaps.** `UpdateContainerResources` takes a parameter for Linux containers only; there is no CRI mechanism to query a container's current CPU and memory limits; the expected runtime behavior is not well defined or documented. Source: input, Problem, gaps 1 to 3. Serves REQ-3, REQ-4 and REQ-5 (design, "Requirement pinned").
- **The initiating actor decides on a failed resize; the kubelet only reports it.** Source: input, Goals (secondary); design, Flow step 4 and EC-1.
- **Non-goals bound the choice.** No QoS class change, no eviction of other Pods to make room, no extended resources or other types than CPU and memory, no non-restartable InitContainers, no resolution of scheduler races. Source: input, Non-goals.
- **Why a decision is needed now:** [CONFIRM: why now and needed-by date]. The input does not say.
- **Evidence limit.** The design was written from the quoted input text only. No repository code, API schema or CRI definition was supplied, so this record makes no claim about existing code. Input is public KEP-1287 text; [CONFIRM: confirm license terms before publishing.]

## Decision

Proposed: resize a running container's CPU and memory requests and limits in place, by applying them through the kubelet's `UpdateContainerResources` call after making that call not Linux-specific, rather than recreating the Pod or always restarting the container. Pending: the user decides, because every choice in the design is labelled Proposed and the design is Draft.

## Consequences

**Easier**

- A CPU or memory change on a running, restartable container needs no Pod recreation (G-1, REQ-1; design T-8, AC-3, AC-4).
- A resize that cannot be done in place is reported in Pod status with a reason, so the initiating actor can decide (G-2, EC-1; design T-9).
- Linux and non-Linux runtimes share one update call. Proposed: this avoids two code paths in the kubelet (design, Alternatives considered).

**Harder**

- Changing the `UpdateContainerResources` request may break existing clients: [CONFIRM: existing clients] (design T-4).
- Each runtime in scope must apply the update and answer the new query (DEP-2; design T-5).
- During version skew, a runtime without the new query reports "not possible" with reason `runtime lacks query` (FM-11; design T-15).
- A kubelet that stops mid-resize must reconcile at start-up (FM-2; design T-11).
- A resize that stays in progress needs a tolerance, [CONFIRM: tolerance], and an alert threshold, [CONFIRM: threshold] (FM-9).

**Follow-ups**

- Whether the CRI query returns requests as well as limits: [CONFIRM: whether the CRI query returns requests as well as limits (design Q-3)].
- The resize path is gated by a feature flag: [CONFIRM: flag platform and flag name]; owner [CONFIRM: owner]; removal date [CONFIRM: removal date] (design T-1, T-14).
- Rollback turns the flag off. Applied resource values and stored per-container settings are not undone, and consumers that cached old values are [CONFIRM: consumers] (design, Rollback).
- Design sub-tasks T-1 to T-15 and failure modes FM-1 to FM-11 follow from this record.

## Alternatives considered

| Option | Why not |
|---|---|
| Keep recreating the Pod on every resource change | It is the problem: stateful or batch workloads cannot withstand the restart (input, Problem). |
| Always restart the container on resize | Keeps the restart cost for the same workloads. Kept only as a fallback where PRD Q-4 allows a restart (design, Alternatives considered). |
| Add a second, separate CRI call for non-Linux runtimes instead of changing `UpdateContainerResources` | Proposed reason: fix the existing call (input gap 1, REQ-3) and avoid two code paths in the kubelet (design, Alternatives considered). |
| Let the kubelet decide silently what to do after a failed resize | The initiating actor decides and the kubelet only reports (G-2, design, Alternatives considered). |

## Handoff

To: sde/generate-test-ideas-and-cases (derives the test matrix from design T-1 to T-15) · Carries: G-1, G-2, EC-1, REQ-1, REQ-3, REQ-4, REQ-5, T-3, T-4, T-5, T-8, FM-1, FM-2, FM-3, FM-4, FM-5, FM-6, FM-7, FM-8, FM-9, FM-10, FM-11, DEP-2 · Open: [CONFIRM: names]; [CONFIRM: existing clients]; [CONFIRM: whether the CRI query returns requests as well as limits (design Q-3)]; [CONFIRM: why now and needed-by date]; [CONFIRM: date]; [CONFIRM: name]; [CONFIRM: tolerance]; [CONFIRM: threshold]; [CONFIRM: flag platform and flag name]; [CONFIRM: owner]; [CONFIRM: removal date]; [CONFIRM: consumers]; [CONFIRM: confirm license terms before publishing.]

## Import target

Confluence — the decision log.
