# RAID — In-place update of Pod resources

Kit 0.1.3 · Skill tpm/risk-raid-and-mitigations · Schema raid-log@0.1.3

## Risks
| ID | Risk | Likelihood | Impact | Score | Early-warning signal | Mitigation | Fallback | Owner | Status | Raised | Review by |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R-1 | PRD open questions Q-1 to Q-5 (submission and visibility, per-container setting, restart cases, actor feedback) stay unanswered, so the definitions of done for MS-3, MS-4 and MS-5 stay open | H | H | 9 | Any of Q-1 to Q-5 still has no owner or needed-by date when the milestone dates are requested (PRD shows all as `[CONFIRM]`) | Proposed: PMT assigns an owner and needed-by date to each of Q-1 to Q-5 before MS-3 to MS-5 dates are asked of any team | Proposed: carry MS-3 to MS-5 with their definitions of done marked open and ask no team to commit a date until answered | [CONFIRM: owner] | open | [CONFIRM: date] | [CONFIRM: date] |
| R-2 | Runtimes in scope for REQ-3 are not named, so MS-2 and DEP-2 have no owner to commit a date | H | M | 6 | PRD `[CONFIRM: runtimes]` still open when the roadmap's owning-team and date cells are chased | Proposed: PMT names the runtimes in scope, then the TPM asks each runtime's owning team for its own date | Proposed: hold MS-2 as undated and report it as an open dependency until the runtime list exists | [CONFIRM: owner] | open | [CONFIRM: date] | [CONFIRM: date] |
| R-3 | A Windows or other non-Linux runtime cannot apply `UpdateContainerResources` in place (the input says the call "may not work" for them), so REQ-3 is not met | M | H | 6 | A runtime owner's first answer on DEP-2 is "not supported" or "no date", or a resource update sent to the runtime is not applied or not observable | Proposed: ask each in-scope runtime owner to state support and a date early, before dependent milestones are sequenced | Proposed: the PRD owner decides whether to narrow REQ-3 to the runtimes that can support it; the TPM states the milestone cost once | [CONFIRM: owner] | open | [CONFIRM: date] | [CONFIRM: date] |
| R-4 | The PRD leaves "resolving race conditions with the scheduler" out of scope; the effect on MS-4 and MS-5 is not assessed | M | M | 4 | no early signal | Proposed: ask the design owner to state in the technical design whether the scheduler interaction touches MS-4 or MS-5 | Proposed: if it does, raise a PRD change request rather than absorbing it silently | [CONFIRM: owner] | open | [CONFIRM: date] | [CONFIRM: date] |
| R-5 | The expected behavior of a runtime handling `UpdateContainerResources` (REQ-5) has no named owner or home, so runtimes implement it differently and MS-1 does not close | M | M | 4 | PRD `[CONFIRM: owner]` for REQ-5 still open when MS-1 is scheduled | Proposed: name the document's owner and location before MS-1 starts | Proposed: close MS-1 on the CRI query alone and carry the documentation as an open item | [CONFIRM: owner] | open | [CONFIRM: date] | [CONFIRM: date] |
| R-6 | Users or actors expect resize of items the PRD lists as non-goals (QoS class, non-restartable InitContainers, extended resources, manager policies other than `None`, eviction), and read the shipped behavior as a defect | M | L | 2 | Questions or requests that name a non-goal item once the capability is announced | Proposed: state the non-goals in the announcement and the documentation | Proposed: route such requests to PMT as new asks, not as defects | [CONFIRM: owner] | open | [CONFIRM: date] | [CONFIRM: date] |

Ratings are Proposed: the input supplies no incidence or impact data, so each H / M / L is a judgment for the owner to accept or change. The signal on R-4 is "no early signal" and is carried to the roadmap's critical-path notes.

## Assumptions
| ID | Assumption | If wrong | Verifier | Method | By |
|---|---|---|---|---|---|
| A-1 | The grouping of work into MS-1 to MS-5 holds, although the PRD's phasing was not supplied (the roadmap marks the grouping as proposed) | Milestones are re-cut and every dependent date is re-asked | [CONFIRM: owner] | Proposed: PMT confirms or replaces the grouping against the PRD phasing | [CONFIRM: date] |
| A-2 | The initiating actor (user, VPA, StatefulSet or JobController) handles the full lifecycle of a Pod whose in-place resize failed, as the PRD non-goal states | No one owns the failed Pod, and MS-5's definition of done changes | [CONFIRM: owner] | Proposed: ask the owner of each named actor to confirm in writing | [CONFIRM: date] |
| A-3 | Teams exist that can own DEP-1, DEP-2 and DEP-3; the input names components (kubelet, runtimes, actors), not teams | The dependencies stay ownerless and cannot be dated | [CONFIRM: owner] | Proposed: map each component to an owning team with the user | [CONFIRM: date] |
| A-4 | Leaving scheduler race conditions out of scope does not block MS-4 or MS-5 (not assessed; see R-4) | MS-4 or MS-5 cannot meet its definition of done as written | [CONFIRM: owner] | Proposed: design review of the scheduler interaction | [CONFIRM: date] |
| A-5 | The license terms for the pasted KEP text allow publication (PRD Q-6 is open) | The PRD and any page built from it cannot be published as written | [CONFIRM: owner] | Check the source license terms and record the result against PRD Q-6 | [CONFIRM: date] |

## Issues
| ID | Issue | Impact | Owner | Next action | By |
|---|---|---|---|---|---|
| I-1 | There is no CRI mechanism for the kubelet to query the CPU/memory limits currently configured on a container (stated in the input) | The kubelet cannot read a container's configured limits through the CRI (stated in the input) | [CONFIRM: owner] | Proposed: name the owning team and a date on DEP-1 | [CONFIRM: date] |
| I-2 | `UpdateContainerResources` takes a parameter describing resources for Linux containers (stated in the input) | May not work for Windows or future non-Linux runtimes (stated in the input) | [CONFIRM: owner] | Proposed: name the owning team and a date on DEP-2 once the runtimes are named | [CONFIRM: date] |
| I-3 | The expected behavior of a runtime handling `UpdateContainerResources` is not well defined or documented (stated in the input) | [CONFIRM: impact] | [CONFIRM: owner] | Proposed: name a documentation owner (see R-5) | [CONFIRM: date] |

Issues beyond these three: not supplied.

## Dependencies
| DEP-n (from the roadmap) | Depends on | Owning team | Status |
|---|---|---|---|
| DEP-1 | A CRI mechanism for the kubelet to query a container's current CPU/memory configuration (REQ-4) | [CONFIRM: team] | [CONFIRM: status] |
| DEP-2 | Runtime support for `UpdateContainerResources` on Windows and other non-Linux runtimes (REQ-3) | [CONFIRM: team] | [CONFIRM: status] |
| DEP-3 | Actors named in the input (users, VPA, StatefulSet, JobController) decide how to proceed on a failed resize (G-2) | [CONFIRM: team] | [CONFIRM: status] |

Proposed for the roadmap: one dependency per in-scope runtime owner on `UpdateContainerResources` support, once PRD `[CONFIRM: runtimes]` is answered; and a dependency on the owner of the runtime-behavior documentation (REQ-5). Both unnumbered; `program-roadmap-and-deps` mints their DEP-n. R-4 (no early signal) is carried to the roadmap's critical-path notes.

## Handoff
To: tpm/program-status-review (top risks) · Carries: R-1, R-2, R-3, R-4, R-5, R-6, A-1, A-2, A-3, A-4, A-5, I-1, I-2, I-3, DEP-1, DEP-2, DEP-3 · Open: [CONFIRM: owner] (blocking: every risk, assumption and issue); [CONFIRM: date] (raised, review-by and by-dates); [CONFIRM: team]; [CONFIRM: status]; [CONFIRM: impact]; PRD `[CONFIRM: runtimes]`

## Import target
Confluence — the program RAID page.
