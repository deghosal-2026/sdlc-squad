# RAID — In-place update of Pod resources

Kit 0.1.3 · Skill tpm/risk-raid-and-mitigations · Schema raid-log@0.1.3

## Risks
| ID | Risk | Likelihood | Impact | Score | Early-warning signal | Mitigation | Fallback | Owner | Status | Raised | Review by |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R-1 | The runtimes in scope for REQ-3 are not named, so MS-2 and DEP-2 have no owner to commit a date | [CONFIRM: likelihood] | [CONFIRM: impact] | [CONFIRM: score] | [CONFIRM: signal] | [CONFIRM: mitigation] | [CONFIRM: fallback] | [CONFIRM: owner] | open | [CONFIRM: date] | [CONFIRM: date] |
| R-2 | PRD open questions Q-1 to Q-5 (submission and visibility, per-container setting, restart cases, actor feedback) stay unanswered, so the definitions of done for MS-3 to MS-5 stay open | [CONFIRM: likelihood] | [CONFIRM: impact] | [CONFIRM: score] | [CONFIRM: signal] | [CONFIRM: mitigation] | [CONFIRM: fallback] | [CONFIRM: owner] | open | [CONFIRM: date] | [CONFIRM: date] |
| R-3 | The PRD leaves "resolving race conditions with the scheduler" out of scope; the effect on MS-4 and MS-5 has not been assessed | [CONFIRM: likelihood] | [CONFIRM: impact] | [CONFIRM: score] | [CONFIRM: signal] | [CONFIRM: mitigation] | [CONFIRM: fallback] | [CONFIRM: owner] | open | [CONFIRM: date] | [CONFIRM: date] |

Sort order: no likelihood or impact was supplied, so no score exists and the rows are in roadmap order. Re-sort by score (descending, ties by earliest Review-by) once the [CONFIRM: likelihood] and [CONFIRM: impact] values are filled.

## Assumptions
| ID | Assumption | If wrong | Verifier | Method | By |
|---|---|---|---|---|---|
| A-1 | The actor that initiated a resize (user, VPA, StatefulSet or JobController) handles the full lifecycle of a Pod whose in-place resize failed (PRD Non-goal) | No party controls the failed Pod's lifecycle, and MS-5 has no one to decide how to proceed | [CONFIRM: owner] | [CONFIRM: method] | [CONFIRM: date] |
| A-2 | The grouping of milestones MS-1 to MS-5 is a workable phasing (the roadmap marks it as proposed; PRD phasing was not supplied) | Milestones are re-cut and the DEP-n attachments change | [CONFIRM: owner] | [CONFIRM: method] | [CONFIRM: date] |
| A-3 | The KEP-1287 text quoted in the PRD can be published under its license terms (the input says to confirm them; PRD Q-6) | The PRD and the pages derived from it cannot be published as written | [CONFIRM: owner] | [CONFIRM: method] | [CONFIRM: date] |

## Issues
| ID | Issue | Impact | Owner | Next action | By |
|---|---|---|---|---|---|
| I-1 | No owning team and no target or needed-by date was supplied for any milestone (MS-1 to MS-5) or dependency (DEP-1 to DEP-3); the input names components (kubelet, runtimes), not teams | No link can be called zero-slack from the supplied dates; every link is unknown slack, and the critical path is not traceable (roadmap) | [CONFIRM: owner] | Name the owning team for each MS-n and DEP-n and collect each team's own date | [CONFIRM: date] |

## Dependencies
| DEP-n (from the roadmap) | Depends on | Owning team | Status |
|---|---|---|---|
| DEP-1 | A CRI mechanism for the kubelet to query a container's current CPU/memory configuration (REQ-4) | [CONFIRM: team] | [CONFIRM: status] |
| DEP-2 | Runtime support for `UpdateContainerResources` on Windows and other non-Linux runtimes (REQ-3); runtimes in scope: [CONFIRM: runtimes] | [CONFIRM: team] | [CONFIRM: status] |
| DEP-3 | Actors named in the input (users, VPA, StatefulSet, JobController) decide how to proceed on a failed resize (G-2) | [CONFIRM: team] | [CONFIRM: status] |

Proposed for the roadmap: none from the supplied input; no new dependency was identified. Not verified: which MS-n each of DEP-1 to DEP-3 blocks (the roadmap lists it as [CONFIRM: which MS-n DEP-n blocks]).

## Handoff
To: tpm/program-status-review (top risks) · Carries: R-1, R-2, R-3, A-1, A-2, A-3, I-1, DEP-1, DEP-2, DEP-3 · Open: [CONFIRM: owner]; [CONFIRM: likelihood]; [CONFIRM: impact]; [CONFIRM: score]; [CONFIRM: signal]; [CONFIRM: mitigation]; [CONFIRM: fallback]; [CONFIRM: runtimes]; [CONFIRM: team]; [CONFIRM: status]; [CONFIRM: method]; [CONFIRM: date]

## Import target
Confluence — the program RAID page.
