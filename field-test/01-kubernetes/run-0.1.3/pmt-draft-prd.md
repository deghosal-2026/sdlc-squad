# PRD: In-place update of Pod resources

Kit 0.1.3 · Skill pmt/draft-prd · Schema confluence-prd-or-rfc@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: 2026-11-25 · Reviewers: [CONFIRM: names]

## Problem & context

This PRD decides which resource-change capabilities a running Pod gets without being recreated, and which stay out this phase.

Source for everything below: the pasted KEP-1287 "In-place Update of Pod Resources" text (Problem, Goals, Non-goals), retrieved 2026-11-25. No counts, ticket volumes or cost figures were supplied: any number about impact is [CONFIRM: source].

Resources allocated to a Pod's container(s) can need to change, for three stated reasons:

- "the load the Pod handles **increased**, and current resources are not sufficient"
- "the load **decreased**, and allocated resources are unused"
- "resources were simply **set improperly**"

Today, "changing resource allocation requires the Pod to be **recreated**, because the PodSpec's container `Resources` is immutable." The input says many stateless workloads withstand that disruption, while "**stateful or batch workloads** do not — a restart means lower availability or higher cost." How many workloads or users are affected: [CONFIRM: source].

The Container Runtime Interface (CRI) also has three stated gaps:

1. `UpdateContainerResources` takes a parameter describing resources to update for Linux containers, and may not work for Windows or future non-Linux runtimes.
2. There is no CRI mechanism for the kubelet to query the CPU/memory limits currently configured on a container.
3. The expected behavior of a runtime handling `UpdateContainerResources` is not well defined or documented.

## Target users

- **Operators of stateful or batch workloads.** Behavior: they need to raise, lower or correct a container's resource requests and limits while the workload runs. Workaround today: recreate the Pod, which the input says costs availability or money for these workloads. Segment size and how they work around it in practice: [CONFIRM: source].
- **Actors that manage Pods on a user's behalf.** The input names users, VPA, StatefulSet and JobController. Their current behavior when a resource change is needed: [CONFIRM: source].
- **Container runtime implementers (Windows and other non-Linux runtimes).** Behavior today: `UpdateContainerResources` may not work for them (gap 1 above). Which runtimes are in scope: [CONFIRM: runtimes].

## Goals

- **G-1** Primary: container resource requests and limits can change without necessarily restarting the container. Metric and direction: [CONFIRM: metric]; target: [CONFIRM: target].
- **G-2** Secondary: actors (users, VPA, StatefulSet, JobController) can decide how to proceed when an in-place resize is not possible. Metric: [CONFIRM: metric]; target: [CONFIRM: target].
- **G-3** Secondary: users can specify which containers can be resized without a restart. Metric: [CONFIRM: metric]; target: [CONFIRM: target].
- **G-4** CRI: `UpdateContainerResources` works for Windows and other runtimes, the kubelet can query a container's current CPU/memory configuration, and the expected runtime behavior is documented. Metric: [CONFIRM: metric]; target: [CONFIRM: target].

## Non-goals

Each item is from the pasted Non-goals. The input gives a reason only where stated; every other reason is [CONFIRM: reason].

- Controlling the full lifecycle of a Pod that failed an in-place resize. Stays out because the initiating actor handles that (stated in the input).
- Changing a Pod's QoS class. Reason: [CONFIRM: reason].
- Changing resources of non-restartable InitContainers. Reason: [CONFIRM: reason].
- Evicting lower-priority Pods to facilitate a resize. Reason: [CONFIRM: reason].
- Updating extended resources, or any resource type besides CPU and memory. Reason: [CONFIRM: reason].
- CPU/memory manager policies other than the default `None`. Reason: [CONFIRM: reason].
- Resolving race conditions with the scheduler. Reason: [CONFIRM: reason].

## User journeys

| Step | User action | System behavior | Notes |
|---|---|---|---|
| 1 | The user (or an actor such as VPA) changes the CPU or memory request or limit of a container in a running Pod, because load rose, load fell, or resources were set improperly. | The container's resources change without necessarily restarting the container (REQ-1). | How the change is submitted and how the user sees the outcome are not described in the input: Q-1. No `FL-n` cited: no UXD flow spec was supplied. |
| 2 | The user specifies which containers of a Pod may be resized without a restart. | Only those containers are resized without a restart (REQ-2). | When the user specifies this (at creation or later) is not described: Q-2. |

System flow: the kubelet reads a container's current CPU/memory configuration through a CRI query and applies resource updates through `UpdateContainerResources` on Linux, Windows and other runtimes (REQ-3, REQ-4). The input does not describe the sequence between the kubelet, the runtime and the Pod status: Q-3.

## Requirements

### Functional

- **REQ-1** Changing a running container's CPU or memory request or limit does not by itself restart the container. Test: after the change, an observer sees the container's start time and restart count unchanged and the new values in effect. Restart is described in the input as "without necessarily restarting", so the cases where a restart is still allowed are Q-4.
- **REQ-2** A user can specify, per container, whether that container may be resized without a restart. Test: of two containers in one Pod, the one marked resizable takes a resize without a restart, and the other follows its stated setting. The allowed settings are not supplied: Q-2.
- **REQ-3** `UpdateContainerResources` works for Windows containers and other non-Linux runtimes. Test: a resource update sent to a Windows runtime is applied and observable, as it is for a Linux container. Which runtimes are in scope: [CONFIRM: runtimes].
- **REQ-4** The kubelet can query, through a CRI mechanism, the CPU and memory limits currently configured on a container. Test: after an update, the query returns the new CPU and memory values.
- **REQ-5** The expected behavior of a runtime handling `UpdateContainerResources` is documented. Test: a runtime implementer can find a written statement of that behavior. Where it lives and its owner: [CONFIRM: owner].

### Non-functional

- **REQ-6** Performance, privacy, cost and compliance requirements: none were supplied in the input. [CONFIRM: non-functional requirements and their source]

## Edge cases

| ID | Trigger | Expected behavior |
|---|---|---|
| EC-1 | An in-place resize is not possible for a container. | The actor that initiated the resize (user, VPA, StatefulSet or JobController) decides how to proceed (G-2). The Pod's full lifecycle after the failure is not controlled here (see Non-goals). What the actor is told, and how, is not described: Q-5. |

Other edge cases: only EC-1 is implied by the input. Further ones: [CONFIRM: edge cases].

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | How does a user or actor submit a resource change on a running Pod, and how do they see whether it was applied? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | When and how does a user specify which containers can be resized without a restart, and what are the allowed settings? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | What is the sequence between the kubelet, the runtime and the reported Pod status during a resize? This is a feasibility question for engineering, not a requirement. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | In which cases may a resize still restart the container ("without necessarily restarting")? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | When a resize is not possible, what does the initiating actor see, so that it can decide? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-6 | The input says to confirm license terms before publishing the KEP text. Have they been confirmed? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-7 | Which existing metric measures the primary goal, and what is its baseline? Candidate requirements beyond the pasted Goals (for example, for extended resources) are listed here, not added to the PRD. | [CONFIRM: owner] | [CONFIRM: date] |

## Rollout & metrics

- Phasing and feature flag: not supplied. [CONFIRM: phasing and flag]
- Product metric this ships against: [CONFIRM: M-n from define-success-metrics]. Baseline: [CONFIRM: baseline].
- Product guardrail that must not degrade: [CONFIRM: guardrail from define-success-metrics].
- Milestones: [CONFIRM: MS-n from the program roadmap]. No dates are asserted here.
- Known constraints (dates, compliance, cost): not supplied. [CONFIRM: constraints]
- The engineering metric belongs in the technical design, not in this PRD.

## Handoff

To: pmt/define-success-metrics, then tpm/program-roadmap-and-deps and pmt/slice-mvp-and-stories · Carries: G-1, G-2, G-3, G-4, REQ-1, REQ-2, REQ-3, REQ-4, REQ-5, REQ-6, EC-1 · Open: [CONFIRM: name]; [CONFIRM: names]; [CONFIRM: source]; [CONFIRM: metric]; [CONFIRM: target]; [CONFIRM: M-n from define-success-metrics]; [CONFIRM: baseline]; [CONFIRM: guardrail from define-success-metrics]; [CONFIRM: MS-n from the program roadmap]; [CONFIRM: phasing and flag]; [CONFIRM: constraints]; [CONFIRM: runtimes]; [CONFIRM: non-functional requirements and their source]; [CONFIRM: reason]; [CONFIRM: edge cases]; [CONFIRM: owner]; [CONFIRM: date]

## Import target

Confluence — the PRD page for this initiative.
