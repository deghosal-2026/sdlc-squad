# Epic: In-place update of Pod resources

Kit 0.1.3 · Skill pmt/slice-mvp-and-stories · Schema jira-epic-and-stories@0.1.3

| Field | Value |
|---|---|
| Epic key | [CONFIRM: assigned by Jira on import] |
| Type | Epic |
| Priority | [CONFIRM: priority] |
| Business value | A running container's CPU or memory request and limit can change without recreating the Pod, so stateful and batch workloads avoid the availability or cost hit of a restart (PRD, Problem & context). |
| Success metric | [CONFIRM: M-n from define-success-metrics]. PRD G-1 metric: [CONFIRM: metric]; baseline: [CONFIRM: baseline]. |

## Why

Input: the PRD "In-place update of Pod resources" (`field-test/01-kubernetes/run-0.1.3/pmt-draft-prd.md`) and the program roadmap (`field-test/01-kubernetes/run-0.1.3/tpm-program-roadmap-and-deps.md`). Today a container's resources cannot change without recreating the Pod, because the PodSpec's container Resources is immutable, and the PRD says a restart costs stateful or batch workloads availability or money. This epic covers in-place change without a restart (REQ-1), a per-container opt-in (REQ-2), non-Linux runtime support (REQ-3), a CRI query of current limits (REQ-4) and actor decisions when a resize fails (G-2). Documented runtime behavior (REQ-5) is a task, not a story, and is listed below.

## Stories

MVP: US-1, US-2 (Proposed: the Linux in-place change and the CRI read-back of the new values are the smallest set that lets a change be made and seen; the success metric is [CONFIRM: M-n from define-success-metrics], so this line stays a proposal until that metric exists). Later: US-3 (needs the allowed settings, PRD Q-2), US-4 (needs the runtimes in scope, [CONFIRM: runtimes]), US-5 (needs what the actor is told, PRD Q-5).

Order: US-1 first, because it carries the riskiest assumption, an in-place change with no restart, whose restart cases are still open (PRD Q-4). US-2 follows because the kubelet reads the configuration through the CRI query to see the new values, and DEP-1 is the least-defined dependency in the roadmap. US-3, US-4 and US-5 come after, each waiting on an open input named in MVP above.

| ID | Summary | Type | Priority | Size | Dependencies | Serves |
|---|---|---|---|---|---|---|
| US-1 | User changes CPU or memory of a running Linux container without a restart | Story | [CONFIRM: priority] | [CONFIRM: size] | DEP-1 | REQ-1 |
| US-2 | Kubelet reads a container's current CPU and memory limits after a change | Story | [CONFIRM: priority] | [CONFIRM: size] | DEP-1 | REQ-4 |
| US-3 | User marks which containers may be resized without a restart | Story | [CONFIRM: priority] | [CONFIRM: size] | — | REQ-2 |
| US-4 | User's resize of a Windows or other non-Linux container is applied and observable | Story | [CONFIRM: priority] | [CONFIRM: size] | DEP-2 | REQ-3 |
| US-5 | Initiating actor is told enough to decide when an in-place resize is not possible | Story | [CONFIRM: priority] | [CONFIRM: size] | DEP-3 | [CONFIRM: REQ-n for G-2 and EC-1] |

Size legend: [CONFIRM: scale legend]. No estimate scale was supplied, so no sizes are shown.

Not stories: REQ-5 (documented expected behavior of `UpdateContainerResources`) is a documentation task. Needs: a task in the `sde/technical-design-and-breakdown` breakdown, owner [CONFIRM: owner]. REQ-6 (non-functional requirements) was not supplied: [CONFIRM: non-functional requirements and their source].

### US-1 — User changes CPU or memory of a running Linux container without a restart

**Description:** A user raises, lowers or corrects the CPU or memory request or limit of a running Linux container, and the container keeps running with the new values in effect. How the change is submitted and how the user sees it applied: [CONFIRM: PRD Q-1]. Cases where a restart is still allowed: [CONFIRM: PRD Q-4].
**Acceptance criteria:**
- **AC-1** Given a running Linux container in a Pod, when the user changes its CPU or memory request or limit, then the container's start time and restart count are unchanged and the new values are in effect.
**Dependencies:** DEP-1. The PRD system flow has the kubelet read the current configuration through the CRI query and apply the update; the sequence is [CONFIRM: PRD Q-3]. The roadmap does not say which milestone DEP-1 blocks.

### US-2 — Kubelet reads a container's current CPU and memory limits after a change

**Description:** After a CPU or memory change, the kubelet (the consumer named in the PRD system flow) can read the CPU and memory limits configured on the container, and the values it reads are the new ones.
**Acceptance criteria:**
- **AC-2** Given a running container whose CPU or memory was changed, when the kubelet queries the container's configuration through CRI, then the query returns the new CPU and memory values.
**Dependencies:** DEP-1 (the CRI mechanism itself; owner and status are [CONFIRM]).

### US-3 — User marks which containers may be resized without a restart

**Description:** A user specifies, per container within a Pod, whether that container may be resized without a restart. The allowed settings and when the user sets them are open: [CONFIRM: PRD Q-2].
**Acceptance criteria:**
- **AC-3** Given a Pod with two containers, one marked as resizable without a restart and one not, when the user changes the CPU or memory request or limit of both, then the marked container's start time and restart count are unchanged and its new values are in effect, and the other container follows its stated setting: [CONFIRM: what the unmarked container does and the allowed settings, PRD Q-2].
**Dependencies:** —

### US-4 — User's resize of a Windows or other non-Linux container is applied and observable

**Description:** A resource update to a Windows or other non-Linux container is applied and observable, as it is for a Linux container. Runtimes in scope: [CONFIRM: runtimes]. The input says the update call may not work for these runtimes today.
**Acceptance criteria:**
- **AC-4** Given a Windows container on a runtime in scope, when a resource update is sent, then the update is applied and observable, as for a Linux container.
**Dependencies:** DEP-2 (runtime support for `UpdateContainerResources`; owner and status are [CONFIRM]).

### US-5 — Initiating actor is told enough to decide when an in-place resize is not possible

**Description:** When an in-place resize is not possible, the actor that initiated it (user, VPA, StatefulSet or JobController) is told enough to decide how to proceed (PRD G-2, EC-1). The Pod's lifecycle after such a failure is out of scope (PRD Non-goals). G-2 and EC-1 have no REQ-n in the PRD: [CONFIRM: not in the PRD, propose to pmt/draft-prd]. What the actor is told: [CONFIRM: PRD Q-5].
**Acceptance criteria:**
- **AC-5** [CONFIRM: Given/When/Then cannot be written until what the actor is told is defined, PRD Q-5].
**Dependencies:** DEP-3 (actors decide how to proceed on a failed resize; owning team per actor is [CONFIRM]).

## Dependencies

| ID | Depends on | Owning team | Needed by | Blocks | Status |
|---|---|---|---|---|---|
| DEP-1 | A CRI mechanism for the kubelet to query a container's current CPU and memory limits (REQ-4) | [CONFIRM: team] | [CONFIRM: needed-by date] | US-2; US-1 by the PRD system flow | [CONFIRM: status] |
| DEP-2 | Runtime support for `UpdateContainerResources` on Windows and other non-Linux runtimes (REQ-3) | [CONFIRM: team] | [CONFIRM: needed-by date] | US-4 | [CONFIRM: status] |
| DEP-3 | Actors named in the input decide how to proceed on a failed resize (G-2) | [CONFIRM: team] | [CONFIRM: needed-by date] | US-5 | [CONFIRM: status] |

Owners and needed-by dates: [CONFIRM]. The Blocks column follows the story-to-REQ mapping above; the roadmap's MS-n edges are [CONFIRM: which MS-n DEP-1 blocks], [CONFIRM: which MS-n DEP-2 blocks], [CONFIRM: which MS-n DEP-3 blocks].

## Handoff
To: sde/technical-design-and-breakdown for the DEP-n contracts and the REQ-5 documentation task, then sdm/sprint-planning-and-capacity · Carries: US-1, US-2, US-3, US-4, US-5 · AC-1, AC-2, AC-3, AC-4, AC-5 · Open: [CONFIRM: assigned by Jira on import]; [CONFIRM: priority]; [CONFIRM: M-n from define-success-metrics]; [CONFIRM: metric]; [CONFIRM: baseline]; [CONFIRM: size]; [CONFIRM: REQ-n for G-2 and EC-1]; [CONFIRM: scale legend]; [CONFIRM: owner]; [CONFIRM: non-functional requirements and their source]; [CONFIRM: PRD Q-1]; [CONFIRM: PRD Q-4]; [CONFIRM: PRD Q-3]; [CONFIRM: PRD Q-2]; [CONFIRM: runtimes]; [CONFIRM: not in the PRD, propose to pmt/draft-prd]; [CONFIRM: PRD Q-5]; [CONFIRM: team]; [CONFIRM: needed-by date]; [CONFIRM: status]; [CONFIRM: which MS-n DEP-1 blocks]; [CONFIRM: which MS-n DEP-2 blocks]; [CONFIRM: which MS-n DEP-3 blocks]

## Import target
Jira — CSV bulk import of the Stories table (the one import path chosen for this run).
