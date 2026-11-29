# Program plan — In-place update of Pod resources

Kit 0.1.3 · Skill tpm/program-roadmap-and-deps · Schema program-roadmap@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date]

Basis: the accepted PRD "In-place update of Pod resources" (REQ-1..REQ-6, G-1..G-4, EC-1) and the pasted KEP-1287 input. The input names components and actors (the kubelet, container runtimes including Windows and other non-Linux runtimes, VPA, StatefulSet, JobController, the scheduler) but names no owning team, no dates, no durations and no person. Every team cell is therefore `[CONFIRM: team]`, and every date is a team's own date or `[CONFIRM]`. Named components are cited in the Depends on and Notes cells only; this plan does not say which team owns them. The PRD gives no phasing ("Phasing and feature flag: not supplied"), so the milestone split below is a proposal. The PRD's Q-n questions are cited by ID, not re-asked.

## Milestones

Proposed: milestones are cut by PRD requirement group, because the PRD supplies no phasing. Reason: each group has a distinct observable done-state in the PRD's own tests. The reader accepts, reorders or rejects the split. No team is asked to commit a date by this table.

| ID | Milestone | Target | Owning team | Definition of done | Source |
|---|---|---|---|---|---|
| MS-1 | CRI contract: `UpdateContainerResources` works for Windows and other non-Linux runtimes; a CRI query returns a container's current CPU/memory limits; runtime behavior documented | [CONFIRM: date from team] | [CONFIRM: team] | REQ-3: a resource update sent to a Windows runtime is applied and observable, as for a Linux container. REQ-4: after an update, the query returns the new CPU and memory values. REQ-5: a runtime implementer can find a written statement of the expected behavior. In-scope runtimes: [CONFIRM: runtimes] | PRD REQ-3, REQ-4, REQ-5; input CRI gaps 1-3 |
| MS-2 | Resize without restart: changing a running container's CPU or memory request or limit does not by itself restart the container | [CONFIRM: date from team] | [CONFIRM: team] | REQ-1: after the change, an observer sees the container's start time and restart count unchanged and the new values in effect. Cases where a restart is still allowed: see PRD Q-4 | PRD REQ-1, G-1 |
| MS-3 | Per-container resize setting: a user specifies which containers may be resized without a restart | [CONFIRM: date from team] | [CONFIRM: team] | REQ-2: of two containers in one Pod, the one marked resizable takes a resize without a restart, and the other follows its stated setting. Allowed settings: see PRD Q-2 | PRD REQ-2, G-3 |
| MS-4 | Failed-resize handling by the initiating actor: when an in-place resize is not possible, the actor (user, VPA, StatefulSet or JobController) can decide how to proceed | [CONFIRM: date from team] | [CONFIRM: team] | EC-1: the initiating actor decides how to proceed; the Pod's full lifecycle after the failure is not controlled here (PRD Non-goals). What the actor is told: see PRD Q-5 | PRD G-2, EC-1 |
| MS-5 | Launch | [CONFIRM: date from team] | [CONFIRM: team] | [CONFIRM: definition of done; the PRD gives no phasing, flag or launch criteria] | PRD Rollout & metrics ("Phasing and feature flag: not supplied") |

## Dependencies

A `DEP-n` is work owned by a team other than the one delivering the milestone. The delivering team of each milestone is not supplied, so each row's owning team is `[CONFIRM: team]` and each row is checked against that gap.

| ID | Depends on | Owning team | Needed by | Blocks | Status | Slack | Notes |
|---|---|---|---|---|---|---|---|
| DEP-1 | Container runtimes for Windows and other non-Linux runtimes accept resource updates through `UpdateContainerResources` and answer the CRI limits query | [CONFIRM: team] | [CONFIRM: date from team] | MS-1 | [CONFIRM: status] | [CONFIRM: slack] | Input names runtime implementers only as affected parties. Which runtimes are in scope: [CONFIRM: runtimes] (PRD REQ-3). Whether this is a DEP or part of MS-1's own work depends on who delivers MS-1: [CONFIRM: team] |
| DEP-2 | The kubelet's use of the CRI limits query and of `UpdateContainerResources` to apply a resize | [CONFIRM: team] | [CONFIRM: date from team] | MS-2 | [CONFIRM: status] | [CONFIRM: slack] | The kubelet is named in the input only as the caller of the CRI. The sequence between kubelet, runtime and Pod status: see PRD Q-3 |
| DEP-3 | Initiating actors (VPA, StatefulSet, JobController) handle a resize that is not possible | [CONFIRM: team] | [CONFIRM: date from team] | MS-4 | [CONFIRM: status] | [CONFIRM: slack] | The input names these actors and says "the initiating actor handles" a failed resize. Whether each actor's owning team has agreed to anything is not supplied; one row stands for all three until the teams are known: [CONFIRM: team] |
| DEP-4 | Documentation of expected runtime behavior for `UpdateContainerResources` | [CONFIRM: team] | [CONFIRM: date from team] | MS-1 | [CONFIRM: status] | [CONFIRM: slack] | Where it lives and its owner: PRD REQ-5 `[CONFIRM: owner]` |

Not a dependency by input: races with the scheduler, eviction of lower-priority Pods, extended resources and non-default CPU/memory manager policies are PRD Non-goals, so no row exists for them.

## Critical path

Proposed chain: MS-1 → MS-2 → MS-3 → MS-5, with MS-4 → MS-5 in parallel. Reason: the kubelet cannot apply or confirm a resize (MS-2) without the CRI update and query contract (MS-1), and a launch needs the milestones it ships. This ordering is a proposal. The input supplies no "after" statement and no `blocks` edge between milestones, so every edge below is unconfirmed.

| Link | Slack | Flag |
|---|---|---|
| MS-1 → MS-2 | [CONFIRM: slack] | unknown slack. Edge: [CONFIRM: edge MS-1 → MS-2]. No dates supplied for either milestone |
| MS-2 → MS-3 | [CONFIRM: slack] | unknown slack. Edge: [CONFIRM: edge MS-2 → MS-3]. No dates supplied |
| MS-2 → MS-4 | [CONFIRM: slack] | unknown slack. Edge: [CONFIRM: edge MS-2 → MS-4]. No dates supplied |
| MS-3 → MS-5 | [CONFIRM: slack] | unknown slack. Edge: [CONFIRM: edge MS-3 → MS-5]. No dates supplied |
| MS-4 → MS-5 | [CONFIRM: slack] | unknown slack. Edge: [CONFIRM: edge MS-4 → MS-5]. No dates supplied |
| DEP-1 → MS-1, DEP-4 → MS-1 | [CONFIRM: slack] | unknown slack: DEP needed-by and MS-1 target are both `[CONFIRM]` |
| DEP-2 → MS-2 | [CONFIRM: slack] | unknown slack: both dates `[CONFIRM]` |
| DEP-3 → MS-4 | [CONFIRM: slack] | unknown slack: both dates `[CONFIRM]` |

No link can be called zero-slack: not one date was supplied. Every link above is unknown slack, and that is itself the finding. The first milestone on the path is MS-1, which blocks everything after it. The chain's length cannot be computed until each owning team gives its own date or duration.

## Program risks

No RAID log was supplied, so the ID cells are `[CONFIRM: R-n once the RAID log exists]` and likelihood, impact, owner and fallback are `[CONFIRM]` per field. The risk text and signals below are proposals for the RAID log to accept or reject, drawn from the input's stated gaps.

| ID | Risk | Likelihood | Impact | Owner | Early-warning signal | Mitigation | Fallback |
|---|---|---|---|---|---|---|---|
| [CONFIRM: R-n once the RAID log exists] | Proposed: non-Linux runtimes (input gap 1: `UpdateContainerResources` "may not work for Windows or future non-Linux runtimes") do not deliver MS-1 in step with Linux, holding up MS-1 and everything after it | [CONFIRM: likelihood] | [CONFIRM: impact] | [CONFIRM: owner] | Proposed: no owner or date for DEP-1 by the time MS-1's date is set | [CONFIRM: mitigation] | [CONFIRM: fallback] |
| [CONFIRM: R-n once the RAID log exists] | Proposed: no owning team is named for any milestone or dependency, so no date can be asked of anyone and the path stays unknown-slack | [CONFIRM: likelihood] | [CONFIRM: impact] | [CONFIRM: owner] | Proposed: every date cell still `[CONFIRM]` at the next plan review | [CONFIRM: mitigation] | [CONFIRM: fallback] |
| [CONFIRM: R-n once the RAID log exists] | Proposed: the PRD's open questions Q-2, Q-3, Q-4 and Q-5 (settings, sequence, restart cases, failure signal) stay open and block the definitions of done of MS-2, MS-3 and MS-4 | [CONFIRM: likelihood] | [CONFIRM: impact] | [CONFIRM: owner] | Proposed: PRD Q-n owner and needed-by cells still `[CONFIRM]` | [CONFIRM: mitigation] | [CONFIRM: fallback] |

## Handoff

To: sdm/sprint-planning-and-capacity once the owning teams and their dates are known; tpm/risk-raid-and-mitigations for the `R-n` IDs; sde/technical-design-and-breakdown for the DEP-1, DEP-2 and DEP-3 contracts · Carries: MS-1, MS-2, MS-3, MS-4, MS-5, DEP-1, DEP-2, DEP-3, DEP-4 · Open: [CONFIRM: name]; [CONFIRM: date]; [CONFIRM: team]; [CONFIRM: date from team]; [CONFIRM: definition of done; the PRD gives no phasing, flag or launch criteria]; [CONFIRM: runtimes]; [CONFIRM: owner]; [CONFIRM: status]; [CONFIRM: slack]; [CONFIRM: edge MS-1 → MS-2]; [CONFIRM: edge MS-2 → MS-3]; [CONFIRM: edge MS-2 → MS-4]; [CONFIRM: edge MS-3 → MS-5]; [CONFIRM: edge MS-4 → MS-5]; [CONFIRM: R-n once the RAID log exists]; [CONFIRM: likelihood]; [CONFIRM: impact]; [CONFIRM: mitigation]; [CONFIRM: fallback]

## Import target

Confluence — the program page.
Also: each Dependencies row becomes a Jira issue link on the epics, by hand.
