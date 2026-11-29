# RAID — In-place update of Pod resources

Kit 0.1.3 · Skill tpm/risk-raid-and-mitigations · Schema raid-log@0.1.3

## Risks

Proposed: the H / M / L ratings, early-warning signals, mitigations and fallbacks below are proposals for the owner to accept or reject. The input gives no ratings. Review-by dates are not supplied, so the ties at score 6 stay in ID order.

| ID | Risk | Likelihood | Impact | Score | Early-warning signal | Mitigation | Fallback | Owner | Status | Raised | Review by |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R-2 | PRD open questions Q-1 to Q-5 stay unanswered (submission and visibility, per-container setting, restart cases, actor feedback), so the definitions of done for MS-3, MS-4 and MS-5 stay open | M | H | 6 | Q-1 to Q-5 have no named answer owner at the first PRD review after the roadmap is issued | Proposed: name an owner and an answer date for each of Q-1 to Q-5 before MS-3 to MS-5 are dated | Proposed: ship MS-3 with the per-container yes/no setting only, and record the rest as open for the user to decide | [CONFIRM: owner] | open | [CONFIRM: date] | [CONFIRM: date] |
| R-4 | Restart cases (PRD Q-4) are broad, so stateful and batch workloads still restart and keep the availability or cost loss the input describes | M | H | 6 | Resize requests on stateful or batch test workloads end in a container restart | Proposed: define the restart cases with the operators of stateful and batch workloads before MS-4 is dated | Proposed: route the failed cases to the actor decision path (EC-1, MS-5) | [CONFIRM: owner] | open | [CONFIRM: date] | [CONFIRM: date] |
| R-6 | The CRI query for current CPU and memory limits (DEP-1, MS-1) has no owning team, so the kubelet cannot read the configuration a resize depends on | M | H | 6 | No team is named against DEP-1 or MS-1 at the first roadmap review | Proposed: name the owning team for DEP-1 and MS-1 | Proposed: the kubelet records the values it last sent to the runtime; the design must confirm this stays accurate after a runtime-side change | [CONFIRM: owner] | open | [CONFIRM: date] | [CONFIRM: date] |
| R-7 | Milestone dates are set without a sequence or edges, so a zero-slack link goes unseen and MS-4 slips silently | M | H | 6 | A dependency's owning team commits a date later than the MS-n it blocks | Proposed: record the after / blocks edges for MS-1 to MS-5 and DEP-1 to DEP-3 before any date is taken | Proposed: re-sequence the milestones with the user and call out any zero-slack link | [CONFIRM: owner] | open | [CONFIRM: date] | [CONFIRM: date] |
| R-8 | The PodSpec container `Resources` field is immutable today, which is why a restart is needed. The change that makes it mutable for REQ-1 and REQ-2 has no owner in the roadmap, so those requirements have no delivery path | M | H | 6 | No API-server or PodSpec owner is named in the roadmap at the MS-4 planning review | Proposed: add a DEP-n for the PodSpec change (see the Proposed for the roadmap line) | Proposed: none beyond the owner decision; the user decides whether REQ-1 is in this phase | [CONFIRM: owner] | open | [CONFIRM: date] | [CONFIRM: date] |
| R-1 | Windows and other non-Linux runtimes are not committed by any owner, so MS-2 slips past the date the program needs | M | M | 4 | No runtime is named for REQ-3 at the first roadmap review | Proposed: the user names the runtimes in scope (see I-4) | Proposed: narrow MS-2 to the runtimes named, recorded as a user decision | [CONFIRM: owner] | open | [CONFIRM: date] | [CONFIRM: date] |
| R-5 | Actors (VPA, StatefulSet, JobController) cannot act on a failed resize because what they are told is undefined (PRD Q-5), so MS-5 slips | M | M | 4 | Actor owners cannot name the signal they will read at the MS-5 planning review | Proposed: ask the owner of each actor to answer Q-5 | Proposed: ship MS-4 alone and keep the failure visible to the user only; the user decides | [CONFIRM: owner] | open | [CONFIRM: date] | [CONFIRM: date] |
| R-3 | Scheduler race conditions are out of scope and their effect on MS-4 and MS-5 is not assessed, so a resize collides with a scheduling decision | L | M | 2 | A resize test collides with a scheduling decision | Proposed: ask engineering for a short assessment before MS-4 is dated | Proposed: treat the affected cases under EC-1 (the initiating actor decides) | [CONFIRM: owner] | open | [CONFIRM: date] | [CONFIRM: date] |

Mapping to the roadmap's program risks: roadmap risk 1 is R-1 (runtimes), roadmap risk 2 is R-2 (PRD Q-1 to Q-5), roadmap risk 3 is R-3 (scheduler). R-4 to R-8 are new to this log.

Status is set to `open` on every row because this log is new and the input records no mitigation in flight.

## Assumptions

| ID | Assumption | If wrong | Verifier | Method | By |
|---|---|---|---|---|---|
| A-1 | The seven Non-goals in the PRD are the complete scope exclusions for this phase | MS-1 to MS-5 and their dates change if an excluded item is in scope | [CONFIRM: owner] | User confirms the Non-goals list against the pasted KEP-1287 text | [CONFIRM: date] |
| A-2 | The kubelet reads the current CPU and memory limits through the new CRI query, as the PRD system flow describes | MS-1 and DEP-1 change scope, and MS-4 loses its read path | [CONFIRM: owner] | The technical design is checked against the PRD system flow | [CONFIRM: date] |
| A-3 | The milestone grouping MS-1 to MS-5 matches the intended phasing | The milestone list and the dependency attachments change | [CONFIRM: owner] | User confirms the phasing; the PRD's phasing is not supplied | [CONFIRM: date] |

## Issues

| ID | Issue | Impact | Owner | Next action | By |
|---|---|---|---|---|---|
| I-1 | No owner, date, team or status is supplied for MS-1 to MS-5 or DEP-1 to DEP-3 | [CONFIRM: impact] | [CONFIRM: owner] | User supplies owning teams, dates and status | [CONFIRM: date] |
| I-2 | PRD open questions Q-1 to Q-7 are unanswered | [CONFIRM: impact] | [CONFIRM: owner] | Named owners answer Q-1 to Q-7 | [CONFIRM: date] |
| I-3 | License terms for the pasted KEP-1287 text are not confirmed; the input says to confirm them before publishing (PRD Q-6) | [CONFIRM: impact] | [CONFIRM: owner] | Confirm license terms before any PRD or roadmap that quotes the text is published | [CONFIRM: date] |
| I-4 | No runtime is named as in scope for REQ-3 | [CONFIRM: impact] | [CONFIRM: owner] | User names the runtimes in scope | [CONFIRM: date] |
| I-5 | The milestone sequence and the after / blocks edges are not supplied, so the critical path cannot be traced | [CONFIRM: impact] | [CONFIRM: owner] | User supplies the edges and the sequence | [CONFIRM: date] |

## Dependencies

| DEP-n (from the roadmap) | Depends on | Owning team | Status |
|---|---|---|---|
| DEP-1 | A CRI mechanism for the kubelet to query a container's current CPU and memory configuration (REQ-4) | [CONFIRM: team] | [CONFIRM: status] |
| DEP-2 | Runtime support for `UpdateContainerResources` on Windows and other non-Linux runtimes (REQ-3) | [CONFIRM: team] | [CONFIRM: status] |
| DEP-3 | The actors named in the input (users, VPA, StatefulSet, JobController) decide how to proceed on a failed resize (G-2) | [CONFIRM: team] | [CONFIRM: status] |

Proposed for the roadmap: a dependency on the owner of the PodSpec and API-server change that makes container `Resources` mutable for REQ-1 and REQ-2 (the input states the field is immutable today, and the roadmap assigns it no owner); `program-roadmap-and-deps` mints its DEP-n.

## Handoff

To: tpm/program-status-review (top risks) · Carries: R-1, R-2, R-3, R-4, R-5, R-6, R-7, R-8, A-1, A-2, A-3, I-1, I-2, I-3, I-4, I-5, DEP-1, DEP-2, DEP-3 · Open: [CONFIRM: owner]; [CONFIRM: date]; [CONFIRM: team]; [CONFIRM: status]; [CONFIRM: impact]

## Import target
Confluence — the program RAID page.
