# Program plan — In-place update of Pod resources

Kit 0.1.3 · Skill tpm/program-roadmap-and-deps · Schema program-roadmap@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date]

## Milestones
| ID | Milestone | Target | Owning team | Definition of done | Source |
|---|---|---|---|---|---|
| MS-1 | CRI query for current CPU/memory limits, and documented runtime behavior | [CONFIRM: date from owning team] | [CONFIRM: team] | The kubelet can query, through a CRI mechanism, the CPU and memory limits currently configured on a container; the expected behavior of a runtime handling `UpdateContainerResources` is written down | PRD G-4, REQ-4, REQ-5; grouping is proposed, PRD phasing not supplied [CONFIRM: phasing and flag] |
| MS-2 | `UpdateContainerResources` works for Windows and other non-Linux runtimes | [CONFIRM: date from owning team] | [CONFIRM: team] | A resource update sent to a Windows runtime is applied and observable, as for a Linux container; runtimes in scope: [CONFIRM: runtimes] | PRD G-4, REQ-3; grouping is proposed, PRD phasing not supplied |
| MS-3 | Per-container setting for resize without restart | [CONFIRM: date from owning team] | [CONFIRM: team] | Of two containers in one Pod, the one marked resizable takes a resize without a restart; allowed settings are open (PRD Q-2) | PRD G-3, REQ-2; grouping is proposed, PRD phasing not supplied |
| MS-4 | In-place resize without restarting the container | [CONFIRM: date from owning team] | [CONFIRM: team] | After a CPU or memory request/limit change, start time and restart count are unchanged and the new values are in effect; cases where a restart is still allowed are open (PRD Q-4) | PRD G-1, REQ-1; grouping is proposed, PRD phasing not supplied |
| MS-5 | Initiating actor can decide how to proceed when an in-place resize is not possible | [CONFIRM: date from owning team] | [CONFIRM: team] | The actor that initiated the resize (user, VPA, StatefulSet or JobController) is told enough to decide; what it is told is open (PRD Q-5) | PRD G-2, EC-1; grouping is proposed, PRD phasing not supplied |

## Dependencies
| ID | Depends on | Owning team | Needed by | Blocks | Status | Slack | Notes |
|---|---|---|---|---|---|---|---|
| DEP-1 | A CRI mechanism for the kubelet to query a container's current CPU/memory configuration (REQ-4) | [CONFIRM: team] | [CONFIRM: needed-by date] | [CONFIRM: which MS-n DEP-1 blocks] | [CONFIRM: status] | [CONFIRM: slack] | The PRD system flow has the kubelet read configuration through this query and apply updates through `UpdateContainerResources`; the input does not state which milestone waits on it. The input names components (kubelet, runtimes), not teams |
| DEP-2 | Runtime support for `UpdateContainerResources` on Windows and other non-Linux runtimes (REQ-3) | [CONFIRM: team] | [CONFIRM: needed-by date] | [CONFIRM: which MS-n DEP-2 blocks] | [CONFIRM: status] | [CONFIRM: slack] | Which runtimes are in scope: [CONFIRM: runtimes]. Input says the call "may not work" for them today |
| DEP-3 | Actors named in the input (users, VPA, StatefulSet, JobController) decide how to proceed on a failed resize (G-2) | [CONFIRM: team] | [CONFIRM: needed-by date] | [CONFIRM: which MS-n DEP-3 blocks] | [CONFIRM: status] | [CONFIRM: slack] | The input says the initiating actor handles the failed Pod's lifecycle (Non-goal); which team owns each actor is not supplied |

## Critical path
Not traceable yet. The input supplies no "after" or "blocks" edge between milestones and no team dates, so no chain is asserted: sequence of MS-1 to MS-5 [CONFIRM: sequence of MS-1 to MS-5].

- Every link is **unknown slack**: no target date and no ready date was supplied for any milestone or dependency (MS-1 to MS-5, DEP-1 to DEP-3). No link can be called zero-slack from the supplied dates.
- Open edges that decide the path: where DEP-1, DEP-2 and DEP-3 attach ([CONFIRM: which MS-n DEP-1 blocks], [CONFIRM: which MS-n DEP-2 blocks], [CONFIRM: which MS-n DEP-3 blocks]).
- Once edges and dates exist, the chain and its blocked end point are named here. Until then, nothing is stated as blocked by anything.

## Program risks
| ID | Risk | Likelihood | Impact | Owner | Early-warning signal | Mitigation | Fallback |
|---|---|---|---|---|---|---|---|
| [CONFIRM: R-n once the RAID log exists] | Runtimes in scope for REQ-3 are not named, so MS-2 and DEP-2 have no owner to commit a date | [CONFIRM: likelihood] | [CONFIRM: impact] | [CONFIRM: owner] | [CONFIRM: signal] | [CONFIRM: mitigation] | [CONFIRM: fallback] |
| [CONFIRM: R-n once the RAID log exists] | PRD open questions Q-1 to Q-5 (submission and visibility, per-container setting, restart cases, actor feedback) stay unanswered, so definitions of done for MS-3 to MS-5 stay open | [CONFIRM: likelihood] | [CONFIRM: impact] | [CONFIRM: owner] | [CONFIRM: signal] | [CONFIRM: mitigation] | [CONFIRM: fallback] |
| [CONFIRM: R-n once the RAID log exists] | The PRD leaves "resolving race conditions with the scheduler" out of scope; effect on MS-4 and MS-5 not assessed | [CONFIRM: likelihood] | [CONFIRM: impact] | [CONFIRM: owner] | [CONFIRM: signal] | [CONFIRM: mitigation] | [CONFIRM: fallback] |

## Handoff
To: sde/technical-design-and-breakdown for the DEP-n contracts, then sdm/sprint-planning-and-capacity · Carries: MS-1, MS-2, MS-3, MS-4, MS-5, DEP-1, DEP-2, DEP-3 · Open: [CONFIRM: team]; [CONFIRM: date from owning team]; [CONFIRM: phasing and flag]; [CONFIRM: runtimes]; [CONFIRM: sequence of MS-1 to MS-5]; [CONFIRM: which MS-n DEP-1 blocks]; [CONFIRM: which MS-n DEP-2 blocks]; [CONFIRM: which MS-n DEP-3 blocks]; [CONFIRM: needed-by date]; [CONFIRM: status]; [CONFIRM: slack]; [CONFIRM: R-n once the RAID log exists]; [CONFIRM: likelihood]; [CONFIRM: impact]; [CONFIRM: owner]; [CONFIRM: signal]; [CONFIRM: mitigation]; [CONFIRM: fallback]; [CONFIRM: name]; [CONFIRM: date]

## Import target
Confluence — the program page.
Also: each Dependencies row becomes a Jira issue link on the epics, by hand.
