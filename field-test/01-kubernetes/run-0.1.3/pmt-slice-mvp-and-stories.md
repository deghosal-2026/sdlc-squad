# Epic: In-place update of Pod resources

Kit 0.1.3 · Skill pmt/slice-mvp-and-stories · Schema jira-epic-and-stories@0.1.3

| Field | Value |
|---|---|
| Epic key | [CONFIRM: assigned by Jira on import] |
| Type | Epic |
| Priority | [CONFIRM: priority] |
| Business value | A running Pod's container resources can change without recreating the Pod, so stateful and batch workloads keep their availability and cost. |
| Success metric | [CONFIRM: M-n from define-success-metrics] (the PRD names none; baseline [CONFIRM: baseline]) |

## Why

Today a change to a container's resources means recreating the Pod, because the PodSpec's container `Resources` is immutable. Stateful and batch workloads cannot withstand that restart without lower availability or higher cost (PRD, Problem & context). This epic slices PRD goals G-1 to G-4 into stories. Impact numbers were not supplied: [CONFIRM: source].

## Stories

MVP: US-1, US-2 (proposed). US-2 is the only story that serves the primary goal G-1, and US-1 gives the kubelet its CRI query of current limits (REQ-4), which the PRD's system flow uses. Whether US-2 can ship without US-1 is [CONFIRM: whether US-2 waits on DEP-1]. The PRD names no success metric yet, so this line cannot be checked against the metric: [CONFIRM: M-n from define-success-metrics]. Later: US-3 (Windows and other runtimes), US-4 (per-container setting), US-5 (failed-resize decision) and US-6 (documented runtime behavior). These serve the secondary goals G-2, G-3 and G-4 or document behavior, and the PRD marks them secondary. Phasing and flag are not supplied: [CONFIRM: phasing and flag].
Order: Highest-value slice first: US-1, then US-2 (G-1, primary). Then US-3, because the PRD says `UpdateContainerResources` "may not work" on non-Linux runtimes today and the runtimes in scope are not named: [CONFIRM: runtimes]. Then US-4, US-5, US-6. The PRD does not name its scariest assumption or a risk order, so this order is proposed, not confirmed. The TPM roadmap's milestones (MS-1 to MS-5) have no confirmed sequence.

| ID | Summary | Type | Priority | Size | Dependencies | Serves |
|---|---|---|---|---|---|---|
| US-1 | The kubelet can query a container's current CPU and memory limits through CRI | Story | [CONFIRM: priority] | [CONFIRM: size] | DEP-1 | REQ-4 |
| US-2 | Change a running container's CPU or memory request or limit without restarting it | Story | [CONFIRM: priority] | [CONFIRM: size] | DEP-1 | REQ-1 |
| US-3 | A resource update works on Windows and other non-Linux runtimes | Story | [CONFIRM: priority] | [CONFIRM: size] | DEP-2 | REQ-3 |
| US-4 | Specify per container whether it may be resized without a restart | Story | [CONFIRM: priority] | [CONFIRM: size] | — | REQ-2 |
| US-5 | The initiating actor decides how to proceed when an in-place resize is not possible | Story | [CONFIRM: priority] | [CONFIRM: size] | DEP-3 | [CONFIRM: REQ-n for G-2, the PRD has none] |
| US-6 | A runtime implementer finds the documented behavior of `UpdateContainerResources` | Story | [CONFIRM: priority] | [CONFIRM: size] | — | REQ-5 |

Size legend: [CONFIRM: scale legend]. No estimate scale has been agreed, so no size is shown.

### US-1 — The kubelet can query a container's current CPU and memory limits through CRI
**Description:** The kubelet can ask the runtime, through a CRI mechanism, for the CPU and memory limits currently configured on a container. The outcome is observable by the kubelet as the consumer. Today the PRD says no such CRI mechanism exists (gap 2). How the query works is for SDE, not this story.
**Acceptance criteria:**
- **AC-1** Given a running container with CPU and memory limits configured, when the kubelet queries the container through the CRI mechanism, then the query returns the container's current CPU and memory limits.
- **AC-2** Given a container whose resources were updated, when the kubelet queries it through the CRI mechanism, then the query returns the new CPU and memory values.
**Dependencies:** DEP-1 (the CRI mechanism to query current CPU/memory configuration; owning team [CONFIRM: team]). The roadmap does not say which milestone or story waits on DEP-1: [CONFIRM: which US-n each DEP-n blocks].

### US-2 — Change a running container's CPU or memory request or limit without restarting it
**Description:** A user, or an actor such as VPA, changes the CPU or memory request or limit of a container in a running Pod, and the container keeps running with the new values. The PRD says "without necessarily restarting", so the cases where a restart is still allowed are open: [CONFIRM: cases where a restart is still allowed] (PRD Q-4). How the change is submitted and how the user sees the outcome are open (PRD Q-1): [CONFIRM: how the change is submitted and seen]. Neither is written as an AC here.
**Acceptance criteria:**
- **AC-3** Given a running container, when its CPU request or limit is changed, then the container's start time and restart count are unchanged and the new CPU value is in effect.
- **AC-4** Given a running container, when its memory request or limit is changed, then the container's start time and restart count are unchanged and the new memory value is in effect.
**Dependencies:** DEP-1, as the PRD's system flow has the kubelet read a container's configuration through the CRI query: [CONFIRM: whether US-2 waits on DEP-1]. Needs: a technical design for the kubelet, runtime and Pod status sequence (PRD Q-3), for SDE's breakdown.

### US-3 — A resource update works on Windows and other non-Linux runtimes
**Description:** A resource update sent through `UpdateContainerResources` to a Windows or other non-Linux runtime is applied and observable, as it is for a Linux container. Which runtimes are in scope: [CONFIRM: runtimes].
**Acceptance criteria:**
- **AC-5** Given a Windows container runtime, when a resource update is sent through `UpdateContainerResources`, then the update is applied and observable, as it is for a Linux container.
- **AC-6** Given each other runtime in scope ([CONFIRM: runtimes]), when a resource update is sent through `UpdateContainerResources`, then the update is applied and observable, as it is for a Linux container.
**Dependencies:** DEP-2 (runtime support for `UpdateContainerResources` on Windows and other non-Linux runtimes; owning team [CONFIRM: team]).

### US-4 — Specify per container whether it may be resized without a restart
**Description:** A user specifies, for each container in a Pod, whether that container may be resized without a restart. When the user specifies this (at creation or later) and the allowed settings are not supplied (PRD Q-2): [CONFIRM: allowed settings and when they are specified]. This story does not choose them.
**Acceptance criteria:**
- **AC-7** Given a Pod with two containers, one marked resizable without a restart, when a resource change is made to the marked container, then it takes the change without a restart.
- **AC-8** Given the same Pod, when a resource change is made to the other container, then that container follows its own stated setting: [CONFIRM: what the unmarked container does, since the allowed settings are not supplied].
**Dependencies:** none stated.

### US-5 — The initiating actor decides how to proceed when an in-place resize is not possible
**Description:** When an in-place resize is not possible for a container, the actor that initiated it (user, VPA, StatefulSet or JobController) can decide how to proceed. The PRD states this as goal G-2 and edge case EC-1 but has no `REQ-n` for it, so this story serves no confirmed requirement: [CONFIRM: not in the PRD as a REQ-n, propose to pmt/draft-prd]. The Pod's full lifecycle after the failure is a PRD non-goal and is not controlled here.
**Acceptance criteria:**
- **AC-9** Given a container for which an in-place resize is not possible, when an actor initiates the resize, then the actor [CONFIRM: what the actor sees, PRD Q-5] and so can decide how to proceed.
**Dependencies:** DEP-3 (the actors named in the input decide how to proceed on a failed resize; owning team [CONFIRM: team]).

### US-6 — A runtime implementer finds the documented behavior of `UpdateContainerResources`
**Description:** The expected behavior of a runtime handling `UpdateContainerResources` is written down where a runtime implementer can find it. The PRD says where it lives and who owns it are open: [CONFIRM: owner].
**Acceptance criteria:**
- **AC-10** Given a runtime implementer, when they look for the expected behavior of a runtime handling `UpdateContainerResources`, then they find a written statement of that behavior.
**Dependencies:** none stated.

PRD REQ-6 (non-functional requirements) has no story: the PRD supplied none, [CONFIRM: non-functional requirements and their source].

## Dependencies

Referenced from the TPM's program roadmap. No new dependency IDs are minted here.

| ID | Depends on | Owning team | Needed by | Blocks | Status |
|---|---|---|---|---|---|
| DEP-1 | A CRI mechanism for the kubelet to query a container's current CPU/memory configuration (REQ-4) | [CONFIRM: team] | [CONFIRM: needed-by date] | [CONFIRM: which US-n DEP-1 blocks] | [CONFIRM: status] |
| DEP-2 | Runtime support for `UpdateContainerResources` on Windows and other non-Linux runtimes (REQ-3) | [CONFIRM: team] | [CONFIRM: needed-by date] | [CONFIRM: which US-n DEP-2 blocks] | [CONFIRM: status] |
| DEP-3 | Actors named in the input (users, VPA, StatefulSet, JobController) decide how to proceed on a failed resize (G-2) | [CONFIRM: team] | [CONFIRM: needed-by date] | [CONFIRM: which US-n DEP-3 blocks] | [CONFIRM: status] |

## Handoff
To: sdm/sprint-planning-and-capacity, with sde/technical-design-and-breakdown for the DEP-n contracts and PRD Q-3 · Carries: US-1, US-2, US-3, US-4, US-5, US-6, AC-1, AC-2, AC-3, AC-4, AC-5, AC-6, AC-7, AC-8, AC-9, AC-10 · Open: [CONFIRM: M-n from define-success-metrics]; [CONFIRM: scale legend]; [CONFIRM: size]; [CONFIRM: priority]; [CONFIRM: assigned by Jira on import]; [CONFIRM: not in the PRD as a REQ-n, propose to pmt/draft-prd]; [CONFIRM: REQ-n for G-2, the PRD has none]; [CONFIRM: runtimes]; [CONFIRM: allowed settings and when they are specified]; [CONFIRM: what the unmarked container does, since the allowed settings are not supplied]; [CONFIRM: cases where a restart is still allowed]; [CONFIRM: how the change is submitted and seen]; [CONFIRM: what the actor sees, PRD Q-5]; [CONFIRM: whether US-2 waits on DEP-1]; [CONFIRM: which US-n each DEP-n blocks]; [CONFIRM: which US-n DEP-1 blocks]; [CONFIRM: which US-n DEP-2 blocks]; [CONFIRM: which US-n DEP-3 blocks]; [CONFIRM: team]; [CONFIRM: needed-by date]; [CONFIRM: status]; [CONFIRM: owner]; [CONFIRM: phasing and flag]; [CONFIRM: non-functional requirements and their source]; [CONFIRM: source]; [CONFIRM: baseline]

## Import target
Jira — per-ticket paste of each story block (the Stories table is not imported as CSV). Epic record pasted first as its own ticket.
