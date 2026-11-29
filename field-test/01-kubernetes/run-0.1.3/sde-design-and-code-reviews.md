# Review — Design: In-place update of Pod resources

Kit 0.1.3 · Skill sde/design-and-code-reviews · Schema none

## Findings
| # | File:line | Category (design / correctness / security / tests / complexity) | Blocking or nit | Comment |
|---|---|---|---|---|
| 1 | §Affected modules / services (all rows) | design | blocking | Every path, symbol and field is `[CONFIRM: read the code]`; the design says no code was pasted. Design fit cannot be checked until the PodSpec `Resources` validation, the kubelet resource handling and the CRI `UpdateContainerResources` call are pasted (the design's own Q-2). |
| 2 | §External dependencies DEP-1, DEP-2, DEP-3 | design | blocking | The input carries no `DEP-n`; the PRD's milestones and roadmap are `[CONFIRM]`. The table mints DEP-1..DEP-3 locally, which the ID rules forbid. Use `[CONFIRM: DEP-n from the program roadmap]` and keep the needs as rows without numbers. |
| 3 | §External dependencies DEP-3 | design | nit | nit: "actors decide how to proceed" is a behavior of the actors, not a cross-team dependency with an owning team. Move it to a Q-n or to T-7's context. |
| 4 | §Failure modes FM-1 (Detection) | correctness | blocking | Detection is only `[CONFIRM: metric or event ...]`: no condition, metric, log or event is named. FM-1 is the most likely failure (EC-1), and T-8's DoD cannot be checked without it. |
| 5 | §Failure modes FM-3 (Detection) | correctness | blocking | Detection is `[CONFIRM: metric or log ...]` with no condition. The failure includes "the runtime does not implement the query", so the condition should name that case. |
| 6 | §Failure modes FM-2 (Detection) vs FM-3 | correctness | blocking | FM-2's detection relies on the new CRI query returning values. FM-3 says that same query can return wrong values or not exist, so FM-2 can go undetected exactly when FM-3 occurs. State an independent detection path (for example a runtime-side error or a kubelet log) or mark it `[CONFIRM: detection]`. |
| 7 | §Failure modes FM-5, FM-6, FM-7 (Detection) | correctness | blocking | FM-5 and FM-6 detection is `[CONFIRM: metric, log or event]` only. FM-7 reads "Not assessed". Each FM-n needs a detection path (a metric, condition, log or event; a test is not detection). T-8 covers only FM-1..FM-4, so FM-5..FM-7 have no task either. |
| 8 | §Failure modes FM-1 | design | nit | nit: FM-1 groups every cause of "not possible" (node cannot fit the new value, runtime refuses, setting forbids it). Distinct causes may need distinct detection. Whether the node-capacity case is a separate failure mode is `[CONFIRM: causes of a resize that is not possible]`. |
| 9 | §Rollback (steps 1-3, "does not undo") | correctness | blocking | The three ordered steps are all placeholders, and data effects are `[CONFIRM]`. There is no ordered, named rollback. The design does raise the key question (resource values already changed on running Pods after rollback, and what the CRI query then reports), but leaves it unanswered. A change without a rollback note is not ready to ship. |
| 10 | §Sub-tasks T-10 (DoD) | tests | blocking | The DoD says the reviewer "sees the Rollback steps work", but those steps are placeholders (finding 9). A reviewer other than the author cannot check this DoD. |
| 11 | §Sub-tasks T-7 and T-9 (DoD) | tests | blocking | T-7 says the actor "receives the signal defined in PRD Q-5" and T-9 says "the behavior stated in FM-6"; both are `[CONFIRM]`. Neither DoD is checkable by someone other than the author until the behavior exists. |
| 12 | §Sub-tasks T-1..T-10 (Owner, Serves) | tests | nit | nit: every Owner is `[CONFIRM: owner]` and every Serves carries `US-n: [CONFIRM: US-n]`. Acceptable for a draft, but the DoD-checker for each task cannot be named. |
| 13 | §Sub-tasks T-9 | complexity | blocking | T-9 builds handling for the PRD's non-goals (QoS class, InitContainers, extended resources, manager policies). The PRD gives no reason for them and no requirement for rejecting them. T-9 adds scope beyond REQ-1..REQ-5 and serves REQ-1 only by stretch. Turn it into a question for PMT (PRD Q-n) instead of a task. |
| 14 | §Sub-tasks T-4 (DoD) and T-9 | complexity | nit | nit: T-4's DoD points at T-9 for the handling of other resource types, which couples the two tasks and makes T-4 not done-defined alone. |
| 15 | §Sub-tasks T-6 (Depends on) | complexity | nit | nit: T-6 depends on T-3 (non-Linux runtimes). Nothing in the design says the Linux path needs Windows work first. If the dependency is real, say why; otherwise drop it. |
| 16 | §Open questions Q-1 | complexity | nit | nit: "the pasted KEP text is public" is asserted, not supplied. PRD Q-6 (license terms) is not carried into the design's open questions. |
| 17 | §Security & privacy (Abuse case, Who can reach it) | security | blocking | No task or `T-n` mitigates who may submit a resize, or what stops an actor raising a running container's resources beyond what the node or its owner allows (both `[CONFIRM]`). This is a new write path on a running workload. Add a task, or hand the question to sec/threat-model-and-security-review with `[CONFIRM: TM-n]` and make the task depend on it. |
| 18 | §Observability (engineering metric, threshold) | design | nit | nit: no engineering metric, threshold or dashboard. PRD REQ-6 supplied none, so this is correctly open (Q-7); it should block the deploy plan, not the design. |

Verdict: request changes — blocking findings 1, 2, 4, 5, 6, 7, 9, 10, 11, 13 and 17: no code was read, DEP numbers are minted locally, FM-1, FM-3, FM-5, FM-6 and FM-7 have no detection path, the rollback and two sub-task DoDs are unfinished, and the authorization question has no task. Turnaround is `[CONFIRM: turnaround norm]`.

## Import target

Confluence — a comment on the design page.
