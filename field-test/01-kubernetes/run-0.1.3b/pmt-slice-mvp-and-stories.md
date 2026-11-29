# Epic: In-place update of Pod resources

Kit 0.1.3 · Skill pmt/slice-mvp-and-stories · Schema jira-epic-and-stories@0.1.3

| Field | Value |
|---|---|
| Epic key | [CONFIRM: assigned by Jira on import] |
| Type | Epic |
| Priority | [CONFIRM: priority] |
| Business value | Operators of stateful or batch workloads can change a running container's CPU or memory without recreating the Pod, and runtime implementers get a defined CRI contract for it. |
| Success metric | [CONFIRM: M-n from define-success-metrics] |

## Why

Changing resource allocation today requires the Pod to be recreated, because the PodSpec's container `Resources` is immutable. The PRD's source says stateful or batch workloads do not withstand that restart (lower availability or higher cost). The PRD also lists three CRI gaps: `UpdateContainerResources` may not work for Windows or other non-Linux runtimes, the kubelet cannot query a container's current CPU/memory limits, and the expected runtime behavior is not documented. No impact numbers were supplied: [CONFIRM: source].

## Stories

MVP: Proposed: US-3 and US-1 — the smallest set that delivers the PRD's primary goal G-1 (a running container's resources change without a restart), with the CRI query the PRD's system flow uses. The PRD's success metric is not supplied, so whether this set moves it is [CONFIRM: M-n from define-success-metrics]. Later: US-2 (G-3), US-4 (G-4, Windows and non-Linux), US-6 (G-2, failed resize), US-5 (G-4, documentation). Reason: each is a separate goal or consumer, and its definition of done is open on a PRD question (Q-2, Q-5), a runtimes decision, or a documentation owner.
Order: Proposed: US-3 first because US-1 reads current values through its query (PRD system flow); US-1 next as the primary goal and the story most exposed to the open restart cases (PRD Q-4); then US-2, US-4, US-6, US-5. This is a story order only; the milestone sequence is not asserted: [CONFIRM: sequence of MS-1 to MS-5].

| ID | Summary | Type | Priority | Size | Dependencies | Serves |
|---|---|---|---|---|---|---|
| US-1 | Resize a running container's CPU or memory without restarting it | Story | [CONFIRM: priority] | [CONFIRM: size] | [CONFIRM: whether DEP-1 blocks US-1] | REQ-1 |
| US-2 | Mark which containers of a Pod may be resized without a restart | Story | [CONFIRM: priority] | [CONFIRM: size] | — | REQ-2 |
| US-3 | Kubelet queries a container's current CPU and memory limits through CRI | Story | [CONFIRM: priority] | [CONFIRM: size] | DEP-1 | REQ-4 |
| US-4 | Apply resource updates on Windows and other non-Linux runtimes | Story | [CONFIRM: priority] | [CONFIRM: size] | DEP-2 | REQ-3 |
| US-5 | Runtime implementers can read the expected behavior of UpdateContainerResources | Story | [CONFIRM: priority] | [CONFIRM: size] | — | REQ-5 |
| US-6 | Initiating actor can decide how to proceed when an in-place resize is not possible | Story | [CONFIRM: priority] | [CONFIRM: size] | DEP-3 | [CONFIRM: REQ-n — only EC-1 and G-2 in the PRD; propose to pmt/draft-prd] |

Size legend: [CONFIRM: scale legend]. No estimate scale has been agreed, so no size is shown.

### US-1 — Resize a running container's CPU or memory without restarting it
**Description:** An operator, or an actor such as VPA, changes the CPU or memory request or limit of a container in a running Pod, and the container keeps running with the new values. Needs US-3 (the current-value query) per the PRD system flow. How the change is submitted and how the outcome is seen is not described in the PRD: [CONFIRM: how a change is submitted and seen — PRD Q-1]. The cases where a restart is still allowed ("without necessarily restarting") are open: [CONFIRM: restart cases — PRD Q-4]. The PRD names no feature flag, so no flag-off criterion is written: [CONFIRM: phasing and flag].
**Acceptance criteria:**
- **AC-1** Given a running container in a Pod, when its CPU or memory request or limit is changed, then the container's start time and restart count are unchanged and the new values are in effect.
**Dependencies:** [CONFIRM: whether DEP-1 blocks US-1]

### US-2 — Mark which containers of a Pod may be resized without a restart
**Description:** A user specifies, per container, whether that container may be resized without a restart. When the user specifies it (at creation or later) and the allowed settings are not supplied: [CONFIRM: allowed settings and timing — PRD Q-2].
**Acceptance criteria:**
- **AC-2** Given a Pod with two containers, one marked resizable without a restart, when a resize is requested for the marked container, then it takes the resize without a restart.
- **AC-3** Given the same Pod, when a resize is requested for the other container, then it follows its stated setting [CONFIRM: allowed settings — PRD Q-2].
**Dependencies:** none named in the roadmap.

### US-3 — Kubelet queries a container's current CPU and memory limits through CRI
**Description:** The kubelet can ask the runtime, through a CRI mechanism, for the CPU and memory limits currently configured on a container. The consumer is the kubelet. Which milestone and team own it is not supplied by the roadmap: [CONFIRM: team].
**Acceptance criteria:**
- **AC-4** Given a container whose CPU or memory limit was just updated, when the kubelet queries the container's current configuration through CRI, then the query returns the new CPU and memory values.
**Dependencies:** DEP-1 — a CRI mechanism for the kubelet to query a container's current CPU/memory configuration; owning team [CONFIRM: team].

### US-4 — Apply resource updates on Windows and other non-Linux runtimes
**Description:** A resource update sent through `UpdateContainerResources` is applied on Windows and other non-Linux runtimes, as it is for a Linux container. Which runtimes are in scope: [CONFIRM: runtimes].
**Acceptance criteria:**
- **AC-5** Given a container on a Windows runtime [CONFIRM: runtimes], when a resource update is sent, then the update is applied and observable, as it is for a Linux container.
**Dependencies:** DEP-2 — runtime support for `UpdateContainerResources` on Windows and other non-Linux runtimes; owning team [CONFIRM: team].

### US-5 — Runtime implementers can read the expected behavior of UpdateContainerResources
**Description:** The expected behavior of a runtime handling `UpdateContainerResources` is written down for runtime implementers. Where it lives and who owns it: [CONFIRM: owner].
**Acceptance criteria:**
- **AC-6** Given a runtime implementer, when they look for the expected behavior of `UpdateContainerResources`, then they find a written statement of it [CONFIRM: where it lives and its owner].
**Dependencies:** none named in the roadmap.

### US-6 — Initiating actor can decide how to proceed when an in-place resize is not possible
**Description:** When an in-place resize is not possible for a container, the actor that initiated it (user, VPA, StatefulSet or JobController) decides how to proceed. The Pod's full lifecycle after the failure is a PRD non-goal and is not controlled here. This story serves PRD G-2 and EC-1, but the PRD states no `REQ-n` for it: [CONFIRM: not in the PRD — propose to pmt/draft-prd]. Its AC is limited to EC-1's stated behavior.
**Acceptance criteria:**
- **AC-7** Given an in-place resize that is not possible for a container, when the initiating actor learns of it, then the actor can decide how to proceed; what it sees is [CONFIRM: what the initiating actor is told — PRD Q-5].
**Dependencies:** DEP-3 — actors named in the input decide how to proceed on a failed resize; owning team [CONFIRM: team].

## Dependencies

Referenced from the TPM program roadmap; no `DEP-n` is minted here. The roadmap does not say which milestone each one blocks; the story links below follow the REQ each DEP names and are proposed.

| ID | Depends on | Owning team | Needed by | Blocks | Status |
|---|---|---|---|---|---|
| DEP-1 | A CRI mechanism for the kubelet to query a container's current CPU/memory configuration (REQ-4) | [CONFIRM: team] | [CONFIRM: needed-by date] | US-3; other stories [CONFIRM: which MS-n DEP-1 blocks] | [CONFIRM: status] |
| DEP-2 | Runtime support for `UpdateContainerResources` on Windows and other non-Linux runtimes (REQ-3) | [CONFIRM: team] | [CONFIRM: needed-by date] | US-4; other stories [CONFIRM: which MS-n DEP-2 blocks] | [CONFIRM: status] |
| DEP-3 | Actors named in the input (users, VPA, StatefulSet, JobController) decide how to proceed on a failed resize (G-2) | [CONFIRM: team] | [CONFIRM: needed-by date] | US-6; other stories [CONFIRM: which MS-n DEP-3 blocks] | [CONFIRM: status] |

## Handoff
To: sdm/sprint-planning-and-capacity, with sde/technical-design-and-breakdown for the stories' contracts · Carries: US-1, US-2, US-3, US-4, US-5, US-6, AC-1, AC-2, AC-3, AC-4, AC-5, AC-6, AC-7 · Open: [CONFIRM: M-n from define-success-metrics]; [CONFIRM: REQ-n — only EC-1 and G-2 in the PRD; propose to pmt/draft-prd]; [CONFIRM: scale legend]; [CONFIRM: size]; [CONFIRM: priority]; [CONFIRM: team]; [CONFIRM: needed-by date]; [CONFIRM: status]; [CONFIRM: which MS-n DEP-1 blocks]; [CONFIRM: which MS-n DEP-2 blocks]; [CONFIRM: which MS-n DEP-3 blocks]; [CONFIRM: whether DEP-1 blocks US-1]; [CONFIRM: sequence of MS-1 to MS-5]; [CONFIRM: runtimes]; [CONFIRM: how a change is submitted and seen — PRD Q-1]; [CONFIRM: allowed settings and timing — PRD Q-2]; [CONFIRM: allowed settings — PRD Q-2]; [CONFIRM: restart cases — PRD Q-4]; [CONFIRM: what the initiating actor is told — PRD Q-5]; [CONFIRM: where it lives and its owner]; [CONFIRM: owner]; [CONFIRM: phasing and flag]; [CONFIRM: source]; [CONFIRM: not in the PRD — propose to pmt/draft-prd]; [CONFIRM: assigned by Jira on import]

## Import target
Jira — CSV bulk import of the Stories table.
