# Deploy & release plan — In-place update of Pod resources

Kit 0.1.3 · Skill sde/deploy-plan-and-release · Schema none

Inputs read: the design (`sde/technical-design-and-breakdown`: §Rollback, T-1, T-14, FM-1 to FM-11), the success metrics block (M-1 to M-4) and the pasted KEP text. Not supplied: the test plan (no `TC-n`), the TPM go/no-go checklist, the SLO doc (no `SLO-n`), dashboards, alerts, on-call names, approvers, release dates, thresholds. Each is `[CONFIRM]` below. Anything marked `Proposed:` is for you to accept or reject. Nothing here was run or verified.

## Deploy / release split

You said this ships in Kubernetes releases. The design's §Rollback names a feature flag, and the flag platform and name are not supplied (`[CONFIRM: flag platform and flag name]`). Proposed: treat the flag as a versioned feature gate (alpha, then beta, then GA, off by default in alpha, per release), because you named release trains and no percentage-based flag platform. Reason: Kubernetes ships in versioned releases, not by traffic percentage. Accept or reject.

| Change | Deploys dark | Released by |
|---|---|---|
| Resize path in PodSpec validation (T-6) | Yes, refuses CPU/memory changes as today while the flag is off (T-1) | [CONFIRM: flag name] |
| Kubelet resize flow, outcome reporting, start-up reconciliation (T-8, T-9, T-10, T-11, T-15) | Yes, behind the same flag | [CONFIRM: flag name] |
| Per-container resize setting (T-7) | Field shape [CONFIRM: read the code]. Reading is flag-gated; stored values stay when the flag goes off (design §Rollback) | [CONFIRM: flag name] |
| CRI query and the non-Linux-neutral `UpdateContainerResources` (T-2, T-4) | [CONFIRM: whether the CRI change is flag-gated or ships always]. It is possibly a breaking change (design, T-4) | [CONFIRM: flag name or "not flagged"] |
| Observability (T-12) | Yes. Metrics and events exist before the flag is on | n/a |
| Runtime conformance on Windows and other runtimes (T-5, DEP-2) | Owned outside this design | [CONFIRM: team] |

## Window and gates

- Deploy window and freeze dates: [CONFIRM: deploy window]. Release dates per stage: [CONFIRM: date].
- TPM go/no-go checklist: not supplied. Its blocking rows must be green before each stage, named as the checklist names them: [CONFIRM: TPM go/no-go checklist and its blocking rows].
- Proposed gate: DEP-1 (the CRI query) and DEP-2 (non-Linux runtimes apply the update and answer the query) are green before any stage past the first. Reason: FM-3 and FM-11 are the failures when they are not. Owning teams: [CONFIRM: team].
- Open upstream, cited not re-asked: the design's Q-1 to Q-6 and the PRD's open questions. Q-2 (allowed per-container settings) and Q-4 (cases where a restart is allowed) change what "applied without a restart" means for the stage criteria.

## Pre-deploy gates

Migrations: none is named in the design or the inputs. Not supplied is not absent: [CONFIRM: any data migration, or stored-value change]. The design says per-container settings already written to Pods stay stored when the flag is off (reversible by leaving them; no backward migration is claimed).

Order:

1. T-14 passes: a person other than the author ran Rollback steps 1 and 2 and recorded that a resize is refused with the flag off and works with it back on.
2. T-1 passes: with the flag off a CPU change on a running container is refused as today; with it on, it is accepted.
3. Smoke checks below pass in [CONFIRM: environment].

No test plan was supplied, so no `TC-n` exists to cite. Each smoke row is named by risk and carries `[CONFIRM: TC-n from the test plan]`. The Verification column is the design's DoD wording.

| ID | Smoke check | Expected | Verification |
|---|---|---|---|
| [CONFIRM: TC-n from the test plan] | smoke: with the flag on, a CPU change on a running container is applied and the container's start time and restart count are unchanged | Resize accepted, new value in effect, no restart (T-8; AC-3, AC-4) | [CONFIRM: verification], design DoD: reviewer checks start time and restart count |
| [CONFIRM: TC-n from the test plan] | smoke: with the flag off, the same change is refused as today | Refused with a stated reason (T-1, T-6) | [CONFIRM: verification] |
| [CONFIRM: TC-n from the test plan] | smoke: the CRI query on a running container with limits set returns those limits, and after an update returns the new values | Query matches (T-2, T-3; AC-1, AC-2) | [CONFIRM: verification] |
| [CONFIRM: TC-n from the test plan] | smoke: a resize that cannot be done in place reports "not possible" with a reason the initiating actor can read | Reason in Pod status, container unchanged (T-9, T-10; AC-9) | [CONFIRM: verification] |
| [CONFIRM: TC-n from the test plan] | smoke: kubelet with the new flow against a runtime without the new query | "not possible", reason `runtime lacks query`, never a silent success (FM-11, T-15) | [CONFIRM: verification] |
| [CONFIRM: TC-n from the test plan] | smoke: a Windows or other non-Linux runtime in scope applies a resource update and the query shows the new values | As for a Linux container (T-5; AC-5, AC-6) | [CONFIRM: verification; runtimes: runtimes] |

## Rollout ladder

Percentages do not apply: Proposed: stages are releases of the feature gate, not traffic shares. Every bake and threshold comes from the inputs or is `[CONFIRM]`; none was supplied. The bake is matched to the slowest signal that matters: restarts or failures after an applied resize (M-4) take as long as the window in M-4, [CONFIRM: window], so no bake can be shorter than that window.

| Stage | Audience % / cohort | Bake | Promote criteria | Approver |
|---|---|---|---|---|
| Proposed: Alpha (gate off by default; opt-in per cluster) | Clusters that turn the gate on: [CONFIRM: cohort] | [CONFIRM: bake, at least the M-4 window [CONFIRM: window]] | Both flag states verified (T-14). Outcome counter shows resizes applied (T-12). Restarts caused by resize / resizes applied at or under [CONFIRM: threshold]. Oldest in-progress resize age under [CONFIRM: threshold]. No FM-n trigger below fired through the bake | [CONFIRM: approver] |
| Proposed: Beta (gate on by default, release after alpha) | All clusters on that release unless they turn it off | [CONFIRM: bake, in releases] | Alpha criteria held. M-4 within its threshold [CONFIRM: threshold]. DEP-1 and DEP-2 green on the runtimes in scope [CONFIRM: runtimes]. Open questions Q-2 and Q-4 answered upstream | [CONFIRM: approver] |
| Proposed: GA (gate locked on, then removed) | All clusters | n/a | Beta criteria held across [CONFIRM: number of releases]. M-1 has moved by at least [CONFIRM: target] from [CONFIRM: baseline] (metrics review rule 1) | [CONFIRM: approver] |

Which release number each stage lands in: [CONFIRM: release]. Whether the project's own gate rules apply to this change (graduation requirements): [CONFIRM: project graduation rules]. I did not check them.

## Rollback triggers

Guardrails: M-4 (restarts or failures after an applied resize) and the three engineering guardrails named in the metrics block (resize apply latency, kubelet resize error rate, `UpdateContainerResources` error rate per runtime). Whether a feature gate can act automatically is not supplied: [CONFIRM: flag platform can act automatically]. Proposed: a feature gate is set when a component starts, so turning it off means restarting the components that read it, which a human does. If that is right, no trigger below is automatic. Accept or reject; a trigger that needs a human to notice trades a fast failure for a slow one, so the alerts that page must exist (dashboards and alerts: not supplied).

The action for every trigger is "turn the feature gate off", the design's Rollback step 1. This deploy ran no migration that needs reversing, so the trigger never reverts the deploy; deploy revert is manual and only if step 1 is not enough (design Rollback step 4).

| Metric | FM-n | Threshold | Action | Automatic? | Executor |
|---|---|---|---|---|---|
| M-4: restarts or failures within [CONFIRM: window] after an applied resize / applied resizes | FM-8 | [CONFIRM: threshold] (metrics review rule 2: breach turns the flag off) | Turn [CONFIRM: flag name] off | [CONFIRM: flag platform can act automatically] | On-call, [CONFIRM: name] |
| Restarts caused by resize / resizes applied (Pod event) | FM-8 | [CONFIRM: threshold] | Turn [CONFIRM: flag name] off | [CONFIRM: flag platform can act automatically] | On-call, [CONFIRM: name] |
| Post-update mismatch counter | FM-4 | [CONFIRM: threshold] | Turn [CONFIRM: flag name] off | [CONFIRM: flag platform can act automatically] | On-call, [CONFIRM: name] |
| Resize outcome counter, reason `runtime lacks query` or runtime error, per runtime (`UpdateContainerResources` error rate) | FM-1, FM-3, FM-11 | [CONFIRM: threshold] | Turn [CONFIRM: flag name] off | [CONFIRM: flag platform can act automatically] | On-call, [CONFIRM: name] |
| Age of the oldest in-progress resize | FM-9 | [CONFIRM: threshold], alert [CONFIRM: threshold] | Turn [CONFIRM: flag name] off | [CONFIRM: flag platform can act automatically] | On-call, [CONFIRM: name] |
| Start-up reconciliations that found a difference | FM-2 | [CONFIRM: threshold] | Turn [CONFIRM: flag name] off | [CONFIRM: flag platform can act automatically] | On-call, [CONFIRM: name] |

No `SLO-n` was supplied, so no trigger references a burn-rate alert: [CONFIRM: SLI-n from the SRE's SLO doc]. Resize apply latency has no `FM-n` in the design; it is not wired as a trigger until the design names one: [CONFIRM: FM-n].

Deploy rollback, copied from the design's §Rollback (manual; the design marks the steps Proposed and the undo mechanics `[CONFIRM]`):

1. Turn the resize path off with its feature flag, [CONFIRM: flag platform and flag name]. New resize requests are refused as today. Both flag states are verified before rollout (T-14).
2. Resizes already "in progress" are reported "not possible" with reason `feature off` so actors stop waiting (FM-9).
3. Containers keep the resource values already applied; setting them back is a normal resize by the actor, or Pod recreation as today.
4. Revert the deployed change only if step 1 is not enough: [CONFIRM: undo mechanics].

Does not undo (design, to confirm): resource values already applied to running containers; per-container settings already written to Pods; any consumer that cached the old values: [CONFIRM: consumers].

## Flag ledger

| Flag | Owner | Removal date | Both states tested (evidence) |
|---|---|---|---|
| [CONFIRM: flag name] (feature gate, Proposed) | [CONFIRM: owner] | [CONFIRM: date]. A flag with no removal date is debt; this one is debt until the date is set | T-14 (design); [CONFIRM: TC-n from the test plan] |

## Comms

Proposed audiences, from the design's dependencies and the KEP's actors. Channels, stages and senders are not supplied.

| Who | Why | Channel | Stage | Sender |
|---|---|---|---|---|
| Owning team of DEP-1 (CRI query) | Needs the query before the first stage | [CONFIRM: channel] | Before alpha | [CONFIRM: owner] |
| Owning team of DEP-2 (Windows and other runtimes) | Must apply the update and answer the query | [CONFIRM: channel] | Before alpha | [CONFIRM: owner] |
| Owning team of DEP-3 (actors: users, VPA, StatefulSet, JobController) | Read the outcome and decide | [CONFIRM: channel] | Before beta | [CONFIRM: owner] |
| Whoever owns the Pod API (PodSpec validation and Pod status review) | Roadmap lists no dependency: [CONFIRM: DEP-n from the program roadmap] | [CONFIRM: channel] | Before alpha | [CONFIRM: owner] |
| Runtime implementers | Written expected behavior of `UpdateContainerResources` and the query (T-13) | [CONFIRM: channel] | Before alpha | [CONFIRM: owner] |
| Cluster operators | Gate state per release; what to do on rollback | Release notes, [CONFIRM: channel] | Each stage | [CONFIRM: owner] |

## On-call runbook order

For the person paged at 2am who did not write the feature. No runbook (`RB-n`) and no dashboard link exist yet: [CONFIRM: RB-n from the SRE runbook], [CONFIRM: link]. Names are not known: [CONFIRM: on-call name].

1. Check the resize outcome counter by outcome and reason, per node and per runtime. Link: [CONFIRM: link]. Executor: on-call.
2. Check the post-update mismatch counter (FM-4) and the start-up reconciliation counter (FM-2). Link: [CONFIRM: link]. Executor: on-call.
3. Check the restart-caused-by-resize Pod event and the restart count of containers with an applied resize (FM-8, M-4). Link: [CONFIRM: link]. Executor: on-call.
4. Check the age of the oldest in-progress resize (FM-9). Link: [CONFIRM: link]. Executor: on-call.
5. If any trigger in the Rollback triggers table is over its threshold: turn [CONFIRM: flag name] off per the design's Rollback step 1. Link: [CONFIRM: link to the flag platform]. Executor: on-call, [CONFIRM: name]. Who can flip it at 2am is not supplied: [CONFIRM: who can flip the flag].
6. Confirm Rollback step 2: in-progress resizes now report "not possible", reason `feature off`. Executor: on-call.
7. Do not revert the deployed change unless step 5 is not enough; that is a manual call by [CONFIRM: owner] (design Rollback step 4).
8. Escalation path (severity and who): [CONFIRM: escalation chain].

## Post-promote checks

- After each stage: the outcome counter shows "applied" for resizes and no unexplained rise in "not possible" reasons; the restart-caused-by-resize ratio is at or under [CONFIRM: threshold]; the oldest in-progress age is under [CONFIRM: threshold].
- M-1 read against [CONFIRM: baseline] and [CONFIRM: target] at the review date [CONFIRM: date]; M-4 read against [CONFIRM: threshold]. Both depend on events (`resize_requested`, `resize_applied`, `container_restarted`) whose existence today is [CONFIRM: exists today]; DAT mints the `EV-n`.
- Flag-removal reminder: remove [CONFIRM: flag name] on [CONFIRM: date], after GA criteria hold. Owner: [CONFIRM: owner].

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Do you accept treating the release mechanism as a versioned feature gate (alpha, beta, GA) rather than a percentage ramp? | — | — |
| Q-2 | Can the flag platform turn the flag off automatically, or does it need a component restart by a person? This decides every "Automatic?" cell. | — | — |
| Q-3 | Please paste the test plan (`TC-n`), the TPM go/no-go checklist and the SLO doc if they exist, so the smoke, gate and `SLO-n` cells can be filled. | — | — |

Owners and needed-by dates: [CONFIRM]. The design's Q-1 to Q-6 and the metrics block's Q-1 to Q-3 stay open upstream and are cited, not re-asked.

## Handoff

To: tpm/release-readiness-check, then sre/write-runbook-and-handoff · Carries: FM-1, FM-2, FM-3, FM-4, FM-8, FM-9, FM-11, T-1, T-14, M-1, M-4, DEP-1, DEP-2, DEP-3 · Open: [CONFIRM: flag platform and flag name]; [CONFIRM: flag name]; [CONFIRM: flag platform can act automatically]; [CONFIRM: TC-n from the test plan]; [CONFIRM: TPM go/no-go checklist and its blocking rows]; [CONFIRM: deploy window]; [CONFIRM: date]; [CONFIRM: release]; [CONFIRM: project graduation rules]; [CONFIRM: approver]; [CONFIRM: cohort]; [CONFIRM: bake]; [CONFIRM: window]; [CONFIRM: threshold]; [CONFIRM: baseline]; [CONFIRM: target]; [CONFIRM: number of releases]; [CONFIRM: FM-n]; [CONFIRM: SLI-n from the SRE's SLO doc]; [CONFIRM: undo mechanics]; [CONFIRM: consumers]; [CONFIRM: any data migration, or stored-value change]; [CONFIRM: whether the CRI change is flag-gated or ships always]; [CONFIRM: environment]; [CONFIRM: runtimes]; [CONFIRM: verification]; [CONFIRM: read the code]; [CONFIRM: owner]; [CONFIRM: team]; [CONFIRM: name]; [CONFIRM: who can flip the flag]; [CONFIRM: escalation chain]; [CONFIRM: RB-n from the SRE runbook]; [CONFIRM: link]; [CONFIRM: link to the flag platform]; [CONFIRM: channel]; [CONFIRM: DEP-n from the program roadmap]; [CONFIRM: exists today]

## Import target

GitHub — the release issue.
Also: the runbook-order section pastes into the Confluence runbook page.
