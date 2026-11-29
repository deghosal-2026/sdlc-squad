# Go/no-go — In-place update of Pod resources, [CONFIRM: release], [CONFIRM: launch date]

Kit 0.1.3 · Skill tpm/release-readiness-check · Schema none

Launch pinned (from the inputs): what ships is the in-place update of a running Pod's container CPU and memory request and limit, with the per-container resize setting, the CRI query for current limits, and the `UpdateContainerResources` change for non-Linux runtimes. It ships to cluster operators, behind [CONFIRM: flag name] (feature gate, Proposed in the deploy plan), on [CONFIRM: launch date] in [CONFIRM: release]. Deploy window and freeze dates: [CONFIRM: deploy window]. Sign-off deadline: [CONFIRM: sign-off deadline]. The flag state is unknown, so the checklist starts `[CONFIRM]` on every flag row. No sign-offs have been collected (per the request). Nothing in this checklist was run or verified: the test plan cases are a Proposed matrix with no environment named.

## Checklist
| Section | Item | State | Evidence / source | Owner | By | Blocking? |
|---|---|---|---|---|---|---|
| Flags | Flag name, default state, and owner | [CONFIRM: flag name]; default state [CONFIRM: default state]. Proposed in the deploy plan: versioned feature gate, off by default in alpha, not decided | Design §Rollback step 1; deploy plan §Deploy/release split and Flag ledger | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Flags | Flip plan: alpha (opt-in per cluster), beta (on by default), GA (locked on, then removed) | Proposed, not accepted (deploy plan Q-1). Stage approvers [CONFIRM: approver]; cohort [CONFIRM: cohort]; bake [CONFIRM: bake] | Deploy plan §Rollout ladder (the ramp is copied from there, not from the design) | [CONFIRM: approver] | [CONFIRM: date] | Yes |
| Flags | Removal date | [CONFIRM: date]. A flag without a removal date is debt, and this one is debt until the date is set | Deploy plan §Flag ledger; §Post-promote checks | [CONFIRM: owner] | [CONFIRM: date] | No |
| Flags | Both flag states verified (evidence) | Open. T-14 rehearsal not run. TC-39 is manual and not run. TC-6 (flag off, refused) and TC-1 (flag on, accepted) are unit cases with no run recorded | Design T-14; test plan TC-39, TC-6, TC-1 | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Flags | Whether the CRI change is flag-gated or ships always | [CONFIRM: whether the CRI change is flag-gated or ships always]. The CRI change may be breaking (design T-4, [CONFIRM: existing clients]) | Deploy plan §Deploy/release split, row 4 | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Migrations/backfill | Data migration or stored-value change | None named in the design or the inputs. Not supplied is not absent: [CONFIRM: any data migration, or stored-value change]. Reversibility: per-container settings stay stored when the flag is off; no backward migration is claimed | Design §Rollback; deploy plan §Pre-deploy gates | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Monitoring/alerts | M-4 guardrail: restarts or failures after an applied resize | Threshold [CONFIRM: threshold]; window [CONFIRM: window]; baseline [CONFIRM: baseline] | Metrics block M-4 (guardrail; Proposed definition) | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Monitoring/alerts | M-4 dashboard or query, and the alert that fires | Dashboard [CONFIRM: link]; alert [CONFIRM: alert]. Not built | Design §Observability; T-12 | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Monitoring/alerts | Restarts caused by resize / resizes applied (Pod event, FM-8) | Threshold [CONFIRM: threshold]. Pod event not built | Design FM-8, §Observability; deploy plan trigger table | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Monitoring/alerts | Post-update mismatch counter (FM-4) and start-up reconciliation counter (FM-2) | Threshold [CONFIRM: threshold]; alert [CONFIRM: alert] | Design FM-2, FM-4; deploy plan trigger table | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Monitoring/alerts | Stuck-resize alert: age of the oldest in-progress resize (FM-9) | Threshold [CONFIRM: threshold]; alert [CONFIRM: threshold] | Design FM-9, T-12 (DoD: alert fires on a forced stuck resize) | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Monitoring/alerts | Resize outcome counter and UpdateContainerResources error rate per runtime (FM-1, FM-3, FM-11) | Threshold [CONFIRM: threshold] | Deploy plan §Rollback triggers | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Monitoring/alerts | Engineering guardrails: resize apply latency, kubelet resize error rate, UpdateContainerResources error rate per runtime | No M-n for these. [CONFIRM: M-n]. Resize apply latency has no FM-n, so it is not a trigger: [CONFIRM: FM-n] | Metrics block (engineering guardrails); deploy plan §Rollback triggers | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Monitoring/alerts | Events that M-1 and M-4 read: resize_requested, resize_applied, container_restarted | Exists today: [CONFIRM: exists today]. Working names only; DAT mints the EV-n | Metrics block event table | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Monitoring/alerts | SLO and burn-rate alerts | No SLI-n supplied: [CONFIRM: SLI-n from the SRE's SLO doc] | Design §Observability; deploy plan §Rollback triggers | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Rollback | Steps 1 to 4 and the does-not-undo line (copied from the design) | Copied verbatim below. Steps are Proposed; undo mechanics [CONFIRM: undo mechanics]; rehearsal T-14 not run | Design §Rollback; deploy plan §Deploy rollback (same text) | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Rollback | Abort caller and last safe abort moment | Abort caller [CONFIRM: name]. Last safe abort moment [CONFIRM: last safe abort moment]. The design names neither | Design §Rollback (no caller or moment stated); Clarifying question 2 unanswered | [CONFIRM: name] | [CONFIRM: date] | Yes |
| Rollback | Automatic flag-off on a trigger | [CONFIRM: flag platform can act automatically]. Deploy plan Proposed: manual, since a gate is read at component start | Deploy plan §Rollback triggers; Q-2 | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Support runbook | Runbook entry (RB-n) | None exists: [CONFIRM: RB-n from the SRE runbook]. A draft on-call order is in the deploy plan, not a runbook | Deploy plan §On-call runbook order | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Support runbook | On-call for the launch window | [CONFIRM: on-call name]; rotation [CONFIRM: rotation] | Deploy plan §On-call runbook order | [CONFIRM: name] | [CONFIRM: date] | Yes |
| Support runbook | Who can flip the flag at 2am | [CONFIRM: who can flip the flag] | Deploy plan §On-call runbook order, step 5 | [CONFIRM: name] | [CONFIRM: date] | Yes |
| Support runbook | Escalation path (severity and who) | [CONFIRM: escalation chain] | Deploy plan §On-call runbook order, step 8 | [CONFIRM: name] | [CONFIRM: date] | Yes |
| Support runbook | Launch-window staffing and customer support | [CONFIRM: staffing] | Not supplied | [CONFIRM: name] | [CONFIRM: date] | No |
| Comms | Owner of DEP-1 (CRI query) told before alpha | [CONFIRM: channel]; sender [CONFIRM: owner] | Deploy plan §Comms | [CONFIRM: owner] | Before alpha | No |
| Comms | Owner of DEP-2 (Windows and other non-Linux runtimes) told before alpha | [CONFIRM: channel]; sender [CONFIRM: owner] | Deploy plan §Comms | [CONFIRM: owner] | Before alpha | No |
| Comms | Owner of DEP-3 (actors: users, VPA, StatefulSet, JobController) told before beta | [CONFIRM: channel]; sender [CONFIRM: owner] | Deploy plan §Comms | [CONFIRM: owner] | Before beta | No |
| Comms | Whoever owns the Pod API (PodSpec validation and Pod status review) | Roadmap lists no dependency: [CONFIRM: DEP-n from the program roadmap] | Deploy plan §Comms | [CONFIRM: owner] | Before alpha | No |
| Comms | Runtime implementers: written expected behavior of UpdateContainerResources and the query (T-13) | [CONFIRM: channel]; sender [CONFIRM: owner] | Deploy plan §Comms | [CONFIRM: owner] | Before alpha | No |
| Comms | Cluster operators: release notes, gate state per release, rollback steps | [CONFIRM: channel]; sender [CONFIRM: owner] | Deploy plan §Comms | [CONFIRM: owner] | Each stage | No |
| Comms | Customer-facing message: what is said, when, and by whom | [CONFIRM: customer message] | Not supplied | [CONFIRM: owner] | [CONFIRM: date] | No |
| Sign-offs | Required SRE and SEC sign-offs | None collected. Threat model: "not ready to sign". Privacy review: "not ready to sign" | Sign-offs table below; sec/threat-model Sign-off; sec/privacy-review Sign-off | [CONFIRM: name] | [CONFIRM: date] | Yes |
| Sign-offs | Full sign-off list (who must sign, by when) | [CONFIRM: sign-off list] | Not supplied | [CONFIRM: name] | [CONFIRM: sign-off deadline] | Yes |
| Verification | Smoke checks TC-33 to TC-40, and TC-48 | None run. Environment [CONFIRM: environment]; framework [CONFIRM: e2e framework or job]; fault tooling [CONFIRM: fault-injection tooling] | Test plan §Test matrix and Coverage notes; deploy plan §Pre-deploy gates | [CONFIRM: owner] | [CONFIRM: date] | Yes |

Rollback text copied verbatim from the design §Rollback (the same text is in the deploy plan):

1. Turn the resize path off with its feature flag, [CONFIRM: flag platform and flag name]. New resize requests are refused as today. Both flag states are verified before rollout (T-14).
2. Resizes already "in progress" are reported "not possible" with reason `feature off` so actors stop waiting (FM-9).
3. Containers keep the resource values already applied; setting them back is a normal resize by the actor, or Pod recreation as today.
4. Revert the deployed change only if step 1 is not enough: [CONFIRM: undo mechanics].

Does not undo (Proposed, to confirm): resource values already applied to running containers; per-container settings already written to Pods (reading is flag-gated, the stored values stay); any consumer that cached the old values: [CONFIRM: consumers].

## Sign-offs
| Name | Role | Signs for | By | Written? |
|---|---|---|---|---|
| [CONFIRM: name] | SRE | SLOs and error budgets, runbook, on-call handoff (no SRE input was supplied; scope [CONFIRM: scope of sign-off]) | [CONFIRM: date] | No. None collected |
| [CONFIRM: name] | SEC | Threat model (TM-1 to TM-12). Reviewer "not signed"; recommendation "not ready to sign" | [CONFIRM: date] | No. Not signed |
| [CONFIRM: name] | SEC | Privacy review (no PD-n minted; Q-1 open). Reviewer "not signed"; recommendation "not ready to sign" | [CONFIRM: date] | No. Not signed |
| [CONFIRM: name] | SDE (design owner) | Technical design and deploy gates. Scope [CONFIRM: scope of sign-off] | [CONFIRM: date] | No. None collected |

The input names no other signer. The RACI lists PMT, SDM, SDE, UXD, SRE, SEC and DAT as consulted or informed for this checklist, not as signers. Any other signer: [CONFIRM: name].

## Verification
| ID | Smoke check | Expected | Verification |
|---|---|---|---|
| TC-33 | CPU change on a running Pod in a real cluster (flag on) | Start time and restart count unchanged; new CPU value in effect | automated: [CONFIRM: e2e framework or job]; environment [CONFIRM: environment] |
| TC-34 | Memory change on a running Pod in a real cluster (flag on) | Start time and restart count unchanged; new memory value in effect | automated: [CONFIRM: e2e framework or job]; environment [CONFIRM: environment] |
| TC-35 | Resource update on a Windows container runtime | Update applied; the query shows the new values, as for a Linux container | automated: [CONFIRM: e2e framework or job]; Windows node and runtime [CONFIRM: environment] |
| TC-36 | Resource update on each other runtime in scope | Update applied; the query shows the new values, as for a Linux container | automated: [CONFIRM: e2e framework or job]; runtimes [CONFIRM: runtimes] |
| TC-37 | QoS-changing request on a running Pod | Refused with a reason; container values, start time and restart count unchanged | automated: [CONFIRM: e2e framework or job] |
| TC-38 | Node cannot hold the increase; actor submits the resize | Outcome "not possible" with the reason readable from Pod status; no other Pod evicted | automated: [CONFIRM: e2e framework or job] |
| TC-39 | Rollback rehearsal: refused with the flag off, works with it back on | Both flag states recorded; a person other than the author runs design Rollback steps 1 and 2 (T-14) | manual: [CONFIRM: owner] runs it; not yet run |
| TC-40 | Two-container Pod: marked container resized without restart, other follows its setting | Marked container start time and restart count unchanged; other container per [CONFIRM: allowed settings, PRD Q-2] | automated: [CONFIRM: e2e framework or job] |
| TC-48 | Flag turned off while a resize is in progress | In-progress resize reported "not possible" with reason `feature off`; applied values stay on the container | automated: [CONFIRM: fault-injection tooling] |

Recommendation: NO-GO

Reason: NO-GO while blocking rows are `[CONFIRM]` or named gaps. Open blocking rows: flag name, default state and both-states evidence (Flags); the migration or stored-value confirmation; M-4 threshold and window and the alerts (Monitoring/alerts); the abort caller and last safe abort moment (Rollback); the RB-n runbook, on-call and escalation (Support runbook); and the required SRE and SEC sign-offs, none collected (Sign-offs). Milestones the inputs put at risk, with source:
- MS-1 (CRI contract for UpdateContainerResources and the CRI query) is the head of the critical path. DEP-1 and DEP-4 have no owner, date or status (program roadmap, Critical path and Dependencies; RAID R-2 and R-3, Proposed).
- MS-2 (resize without restart) depends on DEP-2 (non-Linux runtimes), whose runtimes in scope are not named (program roadmap; RAID R-2, Proposed).
- MS-4 (failed-resize handling) depends on DEP-3 (initiating actors), whose owners are not named (program roadmap).
- MS-5 (launch) has no definition of done, phasing or launch criteria (program roadmap, MS-5 row).
The user decides. Recommendation is not a decision.

## Handoff
To: sde/deploy-plan-and-release for the blocking gates (flag name, ramp, undo mechanics, smoke TC-n); sre/write-runbook-and-handoff for RB-n, the on-call rota and escalation; sec/threat-model-and-security-review for the open TM-n rows and the sign-off · Carries: TC-33, TC-34, TC-35, TC-36, TC-37, TC-38, TC-39, TC-40, TC-48; M-1, M-2, M-3, M-4; MS-1, MS-2, MS-3, MS-4, MS-5; DEP-1, DEP-2, DEP-3, DEP-4 · Open: [CONFIRM: flag name]; [CONFIRM: flag platform and flag name]; [CONFIRM: default state]; [CONFIRM: owner]; [CONFIRM: date]; [CONFIRM: approver]; [CONFIRM: cohort]; [CONFIRM: bake]; [CONFIRM: whether the CRI change is flag-gated or ships always]; [CONFIRM: existing clients]; [CONFIRM: any data migration, or stored-value change]; [CONFIRM: threshold]; [CONFIRM: window]; [CONFIRM: baseline]; [CONFIRM: link]; [CONFIRM: alert]; [CONFIRM: exists today]; [CONFIRM: M-n]; [CONFIRM: FM-n]; [CONFIRM: SLI-n from the SRE's SLO doc]; [CONFIRM: undo mechanics]; [CONFIRM: consumers]; [CONFIRM: name]; [CONFIRM: last safe abort moment]; [CONFIRM: flag platform can act automatically]; [CONFIRM: RB-n from the SRE runbook]; [CONFIRM: rotation]; [CONFIRM: on-call name]; [CONFIRM: who can flip the flag]; [CONFIRM: escalation chain]; [CONFIRM: staffing]; [CONFIRM: channel]; [CONFIRM: DEP-n from the program roadmap]; [CONFIRM: customer message]; [CONFIRM: scope of sign-off]; [CONFIRM: sign-off list]; [CONFIRM: sign-off deadline]; [CONFIRM: environment]; [CONFIRM: e2e framework or job]; [CONFIRM: fault-injection tooling]; [CONFIRM: runtimes]; [CONFIRM: allowed settings, PRD Q-2]; [CONFIRM: release]; [CONFIRM: launch date]; [CONFIRM: deploy window]; [CONFIRM: sign-off deadline]. Blocking first, in the order of the checklist.

## Import target

Confluence — the launch doc.
Also: the decision line and open blockers are copied to the Jira release ticket.
