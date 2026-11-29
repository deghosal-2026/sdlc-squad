# PRD: In-place update of Pod resources

Kit 0.1.3 · Skill pmt/draft-prd · Schema confluence-prd-or-rfc@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] · Reviewers: [CONFIRM: names]

## Problem & context

This PRD decides whether a running container's CPU and memory can change in place, without a restart, and how the requesting actor proceeds when it cannot.

Resources allocated to a Pod's container can need to change for three reasons: load rose and current resources are not enough; load fell and allocated resources sit unused; or resources were set improperly [source: input §Problem].

Today the Pod must be recreated for any change, because the container `Resources` in the PodSpec is immutable [source: input §Problem].

Stateful and batch workloads do not withstand that disruption: a restart means lower availability or higher cost. Many stateless workloads do withstand it [source: input §Problem].

How often recreations happen and what they cost in the user's environment: [CONFIRM: source]. The input carries no counts.

The input also names three CRI gaps: `UpdateContainerResources` takes parameters only for Linux containers; there is no CRI call for the kubelet to read a container's current CPU and memory limits; and the expected runtime behavior of `UpdateContainerResources` is not well defined or documented [source: input §Problem]. These are platform scope, not user requirements; see Q-2.

Source of this section: "input" means field-test/01-kubernetes/input.md (KEP-1287 Motivation, Goals and Non-Goals, retrieved 2026-11-25 from the public kubernetes/enhancements README). The design and test plan are not part of the input.

## Target users

- **Stateful and batch workloads**: a restart costs availability or money, so they need a change without a restart [source: input §Problem].
- **Stateless workloads**: many withstand a restart [source: input §Problem].
- **Actors that change allocation**: users, the Vertical Pod Autoscaler (VPA), StatefulSet, and JobController [source: input §Goals].

Current workaround: recreate the Pod to apply a new allocation [source: input §Problem]. What users do today, in their own words: [CONFIRM: source].

## Goals

- **G-1** Container CPU and memory requests and limits change without necessarily restarting the container. Metric and target: metric see Q-5; target [CONFIRM: target]. Direction: fewer container restarts caused by resource changes [source: input §Goals].
- **G-2** When an in-place change is not possible, the actor (user, VPA, StatefulSet or JobController) can decide how to proceed [source: input §Goals]. Metric and target: see Q-5. Direction: the decision rests with the actor.
- **G-3** Users can name which containers may be resized without a restart [source: input §Goals]. Metric and target: see Q-5. Direction: containers opted in by name.

## Non-goals

- Controlling the full lifecycle of a Pod whose in-place resize failed; the initiating actor handles that (see Q-6).
- Changing a Pod's QoS class (see Q-6).
- Changing resources of non-restartable init containers (see Q-6).
- Evicting lower-priority Pods to make room for a resize (see Q-6).
- Updating extended resources, or any resource type other than CPU and memory (see Q-6).
- CPU and memory manager policies other than the default `None` (see Q-6).
- Resolving race conditions with the scheduler (see Q-6).

## User journeys

| Step | User action | System behavior | Notes |
|---|---|---|---|
| 1 | A user or VPA decides a running Pod's container needs more or less CPU or memory | Not supplied, see Q-3 | G-1; REQ-1 |
| 2 | A user names which containers may be resized without a restart | Not supplied, see Q-4 | G-3; REQ-3 |
| 3 | A user or controller (StatefulSet, JobController) requests a change that cannot be applied in place | Not supplied, see Q-3 | G-2; REQ-2 |

## Requirements

### Functional

- **REQ-1** A change to a running container's CPU or memory requests and limits is applied to that container. When it is applied in place, the container's restart count is unchanged. Observer: after a successful in-place change, the Pod keeps its name and the container's restart count does not increase.
- **REQ-2** When an in-place change is not possible, the requesting actor receives an outcome it can act on and decides how to proceed. Observer: the actor can tell that the change was not applied in place. The form of that outcome: see Q-3.
- **REQ-3** A user can name the containers that may be resized without a restart. Observer: a named container is resized in place when the change is possible. What applies to unnamed containers: see Q-4.

### Non-functional

- [CONFIRM: non-functional requirements]

## Edge cases

| ID | Trigger | Expected behavior |
|---|---|---|
| EC-1 | A resize is requested for a non-restartable init container | Proposed: not applied in place; the requesting actor gets the REQ-2 outcome. Reason: changing non-restartable init containers is a non-goal. |
| EC-2 | An in-place increase does not fit on the node | Proposed: not applied in place; no lower-priority Pod is evicted, and the actor gets the REQ-2 outcome. Reason: evicting Pods is a non-goal. |
| EC-3 | A resize would change the Pod's QoS class | Proposed: not applied in place; the actor gets the REQ-2 outcome. Reason: a QoS class change is a non-goal. |
| EC-4 | A resize is requested for an extended resource or a resource type other than CPU and memory | Proposed: not applied; the actor gets the REQ-2 outcome. Reason: these are non-goals. |
| EC-5 | An in-place resize fails | The initiating actor handles the Pod's lifecycle; this PRD does not define it [source: input §Non-Goals]. |
| EC-6 | A resize collides with a scheduler decision | Proposed: not resolved by this feature. Reason: scheduler race conditions are a non-goal. |

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Confirm the license terms of the source text before publishing (the input carries this note). | — | — |
| Q-2 | Is the CRI work (Windows and other runtimes for `UpdateContainerResources`, a CRI query for current CPU and memory limits, documented runtime behavior) a goal of this PRD or scope for the design? | — | — |
| Q-3 | When an in-place change is not possible, what outcome does the requesting actor receive, and what happens to the Pod? | — | — |
| Q-4 | How does a user name the containers that may be resized without a restart, and what applies to containers not named? | — | — |
| Q-5 | Which metric and target measure G-1 to G-3, and who checks them? | — | — |
| Q-6 | Why does each non-goal stay out of this phase? | — | — |
| Q-7 | Which workload types (stateful, batch, stateless) are in the first phase? | — | — |

Owners and needed-by dates: [CONFIRM]

## Rollout & metrics

- **Phasing:** [CONFIRM: phasing]. Proposed: a first phase limited to containers named under REQ-3, with the REQ-2 outcome as the fallback. Reason: it confines the in-place path to containers the user chose.
- **Flag:** [CONFIRM: flag].
- **Product metric:** the metric for G-1 (see Q-5), linked as [CONFIRM: M-n from define-success-metrics]; baseline [CONFIRM: baseline].
- **Guardrail:** [CONFIRM: guardrail].
- **Milestones:** [CONFIRM: MS-n from the program roadmap]. No release date is asserted here.
- **Engineering metric:** not in this PRD; it belongs in the design (sde/technical-design-and-breakdown).

## Handoff

To: tpm/program-roadmap-and-deps (milestones) · sde/technical-design-and-breakdown (feasibility; CRI scope per Q-2) · Carries: REQ-1, REQ-2, REQ-3 · G-1, G-2, G-3 · EC-1 to EC-6 · M-n [CONFIRM: M-n from define-success-metrics] · Open: [CONFIRM: name]; [CONFIRM: names]; [CONFIRM: target]; [CONFIRM: source]; [CONFIRM: non-functional requirements]; [CONFIRM: M-n from define-success-metrics]; [CONFIRM: MS-n from the program roadmap]; [CONFIRM: baseline]; [CONFIRM: guardrail]; [CONFIRM: phasing]; [CONFIRM: flag]; [CONFIRM: date]; Owners and needed-by dates: [CONFIRM]

## Import target

Confluence — the PRD page for this initiative.
