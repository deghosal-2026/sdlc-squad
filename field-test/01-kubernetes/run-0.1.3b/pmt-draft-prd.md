# PRD: In-place update of Pod resources

Kit 0.1.3 · Skill pmt/draft-prd · Schema confluence-prd-or-rfc@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: 2026-11-25 ·
> Reviewers: [CONFIRM: names]

## Problem & context

This PRD decides whether and how a running Pod's container CPU and memory requests and limits can change without recreating the Pod, and what the Container Runtime Interface (CRI) must provide for that. Source of every statement below: the pasted KEP-1287 Motivation, Goals and Non-Goals text (retrieved 2026-11-25).

Resources allocated to a Pod's container(s) can need to change, per the paste:

- "the load the Pod handles **increased**, and current resources are not sufficient"
- "the load **decreased**, and allocated resources are unused"
- "resources were simply **set improperly**"

Today: "changing resource allocation requires the Pod to be **recreated**, because the PodSpec's container `Resources` is immutable. Many stateless workloads withstand that disruption; **stateful or batch workloads** do not — a restart means lower availability or higher cost."

CRI gaps named in the paste:

1. `UpdateContainerResources` "takes a parameter describing resources to update for **Linux** containers, and may not work for Windows or future non-Linux runtimes."
2. "There is **no CRI mechanism** for the kubelet to query the CPU/memory limits currently configured on a container."
3. "The expected behavior of a runtime handling `UpdateContainerResources` is not well defined or documented."

Counts (affected Pods, users, restarts, cost): not supplied. See Q-2.

## Target users

- Owners of stateful or batch workloads. Workaround today (paste): recreate the Pod, which means a restart, "lower availability or higher cost".
- Owners of stateless workloads. Workaround today: recreate the Pod; the paste says many of these withstand the disruption.
- Actors that change resources on a user's behalf: users, VPA, StatefulSet, JobController (named in the paste's secondary goal). What each does today beyond Pod recreation: not supplied. See Q-2.
- Container runtime authors, including Windows and other non-Linux runtimes. Their current behavior is described only as the three CRI gaps above.

## Goals

- **G-1** (primary) Raise the share of container resource request and limit changes applied without restarting the container. Metric proposed: share of resource changes applied with no container restart, direction up. Proposed: this metric, because the paste states the goal as "without necessarily restarting". Baseline: not supplied. Target: [CONFIRM: target]. See Q-2 and Q-5.
- **G-2** (secondary) Let actors (users, VPA, StatefulSet, JobController) decide how to proceed when in-place resize is not possible. Metric: [CONFIRM: metric and target]. See Q-5.
- **G-3** (secondary) Let users specify which containers can be resized without a restart. Metric: [CONFIRM: metric and target]. See Q-5.
- **G-4** (CRI) Make `UpdateContainerResources` work for Windows and other runtimes, give the kubelet a CRI mechanism to query a container's current CPU/memory configuration, and document the expected runtime behavior. Metric: [CONFIRM: metric and target]. See Q-5.

## Non-goals

Reasons for each non-goal other than the first are not supplied in the paste; see Q-3.

- Controlling the full lifecycle of a Pod that failed in-place resize. Stays out: the paste says the initiating actor handles that.
- Changing a Pod's QoS class. Reason: see Q-3.
- Changing resources of non-restartable InitContainers. Reason: see Q-3.
- Evicting lower-priority Pods to facilitate a resize. Reason: see Q-3.
- Updating extended resources, or any resource type besides CPU and memory. Reason: see Q-3.
- CPU/memory manager policies other than the default `None`. Reason: see Q-3.
- Resolving race conditions with the scheduler. Reason: see Q-3.

## User journeys

| Step | User action | System behavior | Notes |
|---|---|---|---|
| 1 | A user or actor (VPA, StatefulSet, JobController) decides a running container's resources are wrong: load rose, load fell, or they were set improperly | Not applicable; the trigger is outside the system | Trigger taken from the paste's Problem list |
| 2 | Requests a change to the container's CPU or memory request or limit on the running Pod | The change is applied without recreating the Pod; the container is not restarted where no restart is required | REQ-1, REQ-2. How the request is made: see Q-4 |
| 3 | Where in-place resize is not possible, the user or actor chooses how to proceed | Resize is not applied in place | EC-1, G-2. How the actor learns this: see Q-4 |

System flow: the kubelet applies the change through the container runtime's `UpdateContainerResources` and reads back current CPU/memory configuration through a CRI query (REQ-3, REQ-4). The design of this flow is SDE's; feasibility questions are in Q-6. Steps after the request is made (how the user sees progress or the result) are not described in the input; see Q-4.

## Requirements

### Functional

- **REQ-1** Changing a running container's CPU or memory request or limit does not require recreating the Pod. Observer test: after the change, the Pod is the same Pod and the container has not been restarted, in the cases where no restart is required (what counts as required: see Q-5).
- **REQ-2** A user can specify which containers of a Pod can be resized without a restart. Observer test: for a Pod with two containers, a user can mark one as resizable without restart and the other not; how this is expressed is SDE's (see Q-6).
- **REQ-3** `UpdateContainerResources` works for Windows containers and other non-Linux runtimes, not only Linux containers. Observer test: the same resize request succeeds on a Windows container. Which runtimes are in scope: see Q-7.
- **REQ-4** The kubelet can query, through a CRI mechanism, the CPU and memory limits currently configured on a container. Observer test: after a resize, the queried values equal the requested values.
- **REQ-5** The expected behavior of a runtime handling `UpdateContainerResources` is documented. Observer test: a runtime author can find the documented behavior and check a runtime against it.

### Non-functional

Performance, privacy, cost and compliance requirements: not supplied. See Q-8. No requirement is written here until the source is named.

## Edge cases

| ID | Trigger | Expected behavior |
|---|---|---|
| EC-1 | In-place resize is not possible for a container | The Pod is not recreated by this feature; the actor (user, VPA, StatefulSet, JobController) decides how to proceed, and the initiating actor handles the Pod's lifecycle after a failed resize (non-goal 1). How the actor learns the resize was not possible: [CONFIRM: how the actor learns resize was not possible]. See Q-4 |

Other edge cases: none identified yet beyond EC-1; see Q-9.

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | The input carries "[CONFIRM: confirm license terms before publishing.]". Are the KEP's license terms confirmed for publishing text quoted here? | — | — |
| Q-2 | Who hurts, how often, and what do they do today instead? How many Pods, users or restarts are affected, and what is the baseline for G-1? What do VPA, StatefulSet and JobController do today when resources must change? | — | — |
| Q-3 | Why does each non-goal after the first stay out this phase (QoS class change, non-restartable InitContainers, eviction, extended resources, non-`None` CPU/memory manager policies, scheduler races)? | — | — |
| Q-4 | What does the user or actor see when a resize is requested, in progress, applied, or not possible? The input does not describe these steps. | — | — |
| Q-5 | What would "worked" measure, and who checks it? What are the targets for G-1 to G-4? When is a restart acceptable given "without necessarily restarting"? | — | — |
| Q-6 | Feasibility (for SDE, not answered here): can a per-container "resizable without restart" setting be offered, and can the kubelet apply and read back a resize through CRI? | — | — |
| Q-7 | Which runtimes beyond Windows are in scope for REQ-3 ("future non-Linux runtimes" is not a list)? | — | — |
| Q-8 | Are there performance, privacy, cost or compliance requirements, and what is their source? | — | — |
| Q-9 | Are there further edge cases (for example, a resize requested while another is in progress)? Listed only as a question; none is asserted. | — | — |

Owners and needed-by dates: [CONFIRM]

## Rollout & metrics

Phasing: not supplied. Proposed: ship behind a feature flag, off by default, so the change is reversible without a release. Reason: the paste gives no rollout method, and a flag keeps the decision with the user. Milestones: [CONFIRM: MS-n from the program roadmap]; no dates are asserted here.

Product metric: [CONFIRM: M-n from define-success-metrics]. Candidate for that skill, carried from G-1: share of resource changes applied without a container restart. Baseline: [CONFIRM: baseline].

Product guardrail that must not degrade. Proposed: availability of stateful and batch workloads during a resize, because the paste names lower availability as the cost of restarting. Definition and threshold: [CONFIRM: target]. The engineering metric (latency, error rate, saturation) belongs in the design's Observability section, not here.

## Handoff

To: pmt/define-success-metrics, then tpm/program-roadmap-and-deps and pmt/slice-mvp-and-stories · Carries: G-1, G-2, G-3, G-4, REQ-1, REQ-2, REQ-3, REQ-4, REQ-5, EC-1 · Open: Owners and needed-by dates: [CONFIRM] (blocking); [CONFIRM: name]; [CONFIRM: names]; [CONFIRM: target]; [CONFIRM: metric and target]; [CONFIRM: baseline]; [CONFIRM: how the actor learns resize was not possible]; [CONFIRM: M-n from define-success-metrics]; [CONFIRM: MS-n from the program roadmap]; [CONFIRM: confirm license terms before publishing.]

## Import target
Confluence — the PRD page for this initiative.
