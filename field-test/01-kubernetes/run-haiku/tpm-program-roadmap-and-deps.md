# Program plan — In-place update of Pod resources

Kit 0.1.3 · Skill tpm/program-roadmap-and-deps · Schema program-roadmap@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date]

## Milestones
| ID | Milestone | Target | Owning team | Definition of done | Source |
|---|---|---|---|---|---|
| MS-1 | CRI support: `UpdateContainerResources` works for Windows and other non-Linux runtimes; the kubelet can query a container's current CPU and memory configuration through CRI; the expected runtime behavior is documented (G-4) | [CONFIRM: date from team] | [CONFIRM: team] | A resource update sent to a Windows runtime is applied and observable; after an update, the CRI query returns the new CPU and memory values; the runtime behavior is written down (REQ-3, REQ-4, REQ-5) | PRD REQ-3, REQ-4, REQ-5, G-4. Proposed: grouped by the three CRI gaps in the input, because the PRD gives no phasing ([CONFIRM: phasing and flag]). |
| MS-2 | Linux in-place resize: a running container's CPU and memory request or limit change without a restart by default (G-1) | [CONFIRM: date from team] | [CONFIRM: team] | After a change, the container's start time and restart count are unchanged and the new values are in effect (REQ-1 test). Restart cases still open: Q-4 | PRD REQ-1, G-1. Proposed: placed after MS-1 because the kubelet reads configuration through the CRI query (PRD System flow). Sequence not stated by the input: Q-3. |
| MS-3 | Per-container opt-in for restart-free resize, and actor decision when in-place resize is not possible (G-2, G-3) | [CONFIRM: date from team] | [CONFIRM: team] | Of two containers in one Pod, the one marked resizable takes a resize without a restart; the actor that initiated a failed resize decides how to proceed (REQ-2, EC-1). Allowed settings: Q-2. What the actor sees: Q-5 | PRD REQ-2, EC-1, G-2, G-3. Proposed: last, because it builds on MS-2. |

## Dependencies
| ID | Depends on | Owning team | Needed by | Blocks | Status | Slack | Notes |
|---|---|---|---|---|---|---|---|
| DEP-1 | Kubelet reads a container's current CPU and memory configuration through the new CRI query (REQ-4) | [CONFIRM: team] | [CONFIRM: needed-by date] | MS-2 | [CONFIRM: status] | [CONFIRM: slack] | Proposed: the kubelet side of MS-2 needs the CRI query from MS-1. The PRD names the flow (PRD System flow) but not the owner or the order. Cross-team: the CRI work and the kubelet work may be owned by different teams ([CONFIRM: team]). |
| DEP-2 | Runtime implementers make `UpdateContainerResources` work for Windows and other non-Linux runtimes, with documented behavior (REQ-3, REQ-5) | [CONFIRM: team] | [CONFIRM: needed-by date] | MS-1 | [CONFIRM: status] | [CONFIRM: slack] | Which runtimes are in scope: [CONFIRM: runtimes]. Documentation owner: [CONFIRM: owner]. The input names the runtime gap but no owner. |
| DEP-3 | Actors that manage Pods (VPA, StatefulSet, JobController) decide how to proceed when an in-place resize is not possible (G-2, EC-1) | [CONFIRM: team] | [CONFIRM: needed-by date] | MS-3 | [CONFIRM: status] | [CONFIRM: slack] | The input names these actors but not their owning teams. Each may be a separate dependency ([CONFIRM: team per actor]). Actor-side behavior today: [CONFIRM: source]. |

Owning teams: the input text names no owning team. It names components and actors (kubelet, container runtime, CRI, VPA, StatefulSet, JobController). It also cites a source URL with a `sig-node` path segment. That segment is not stated as an owner in the input, so no owner is written from it: [CONFIRM: confirm whether sig-node owns this work]. Every owner cell stays `[CONFIRM: team]`.

## Critical path
No dependency edge is stated in the input or the PRD. The proposed chain is MS-1 → MS-2 → MS-3, with DEP-2 feeding MS-1 and DEP-1 feeding MS-2 (Proposed, from the PRD's System flow and REQ-4). Edges that need confirmation: [CONFIRM: edge MS-1 → MS-2] and [CONFIRM: edge MS-2 → MS-3].

Every link on this chain is **unknown slack**. No target or ready date was supplied for any milestone or dependency, so no slack can be computed. Zero-slack cannot be called either. Blocks: MS-1 blocks MS-2 (Proposed); MS-2 blocks MS-3 (Proposed). MS-1 is the gate for the Windows and non-Linux goal (G-4) and MS-2 is the gate for the primary goal (G-1). Both depend on the open sequencing question Q-3 in the PRD.

## Program risks
| ID | Risk | Likelihood | Impact | Owner | Early-warning signal | Mitigation | Fallback |
|---|---|---|---|---|---|---|---|
| [CONFIRM: R-n once the RAID log exists] | Restart cases are undefined, so a resize may still restart a stateful or batch workload, which is the problem the PRD sets out to remove (PRD Q-4, REQ-1) | [CONFIRM: likelihood] | [CONFIRM: impact] | [CONFIRM: owner] | Proposed: a test on a Windows or other non-Linux runtime, or on a Linux container, shows a restart on an in-place change | Proposed: settle the restart cases (Q-4) before MS-2 is scheduled | Proposed: restrict MS-2 to containers that are marked resizable (MS-3 scope) |
| [CONFIRM: R-n once the RAID log exists] | Runtime behavior for `UpdateContainerResources` is undefined and undocumented, so MS-1 has no written target (input gap 3, REQ-5) | [CONFIRM: likelihood] | [CONFIRM: impact] | [CONFIRM: owner] | Proposed: runtime implementers cannot find a written behavior statement at the start of MS-1 | Proposed: write the behavior statement as the first MS-1 deliverable | [CONFIRM: fallback] |
| [CONFIRM: R-n once the RAID log exists] | The owning team of each milestone and dependency is not named, so no date can be committed (this plan) | [CONFIRM: likelihood] | [CONFIRM: impact] | [CONFIRM: owner] | Proposed: no team is named at the first program review | Proposed: name owners for MS-1, MS-2, MS-3 and DEP-1 to DEP-3 | [CONFIRM: fallback] |

## Handoff
To: sde/technical-design-and-breakdown for the DEP-n contracts (the CRI query and the `UpdateContainerResources` behavior), or sdm/sprint-planning-and-capacity once dates exist · Carries: MS-1, MS-2, MS-3, DEP-1, DEP-2, DEP-3 · Open: [CONFIRM: team] (owning team for MS-1 to MS-3 and DEP-1 to DEP-3; the input names none); [CONFIRM: name]; [CONFIRM: date from team] (MS-1 to MS-3); [CONFIRM: needed-by date] (DEP-1 to DEP-3); [CONFIRM: status]; [CONFIRM: slack]; [CONFIRM: edge MS-1 → MS-2]; [CONFIRM: edge MS-2 → MS-3]; [CONFIRM: phasing and flag]; [CONFIRM: runtimes]; [CONFIRM: owner]; [CONFIRM: R-n once the RAID log exists]; [CONFIRM: likelihood]; [CONFIRM: impact]; [CONFIRM: fallback]; [CONFIRM: date]; [CONFIRM: source]; [CONFIRM: confirm whether sig-node owns this work]. Clarifying questions not yet answered, in order of need: (1) Which teams must move before MS-1, and who owns each move by name? (2) What ready date or duration has each team given for its move? (3) Which known dependencies have no owner or no date yet?

## Import target
Confluence — the program page.
Also: each Dependencies row becomes a Jira issue link on the epics, by hand.
