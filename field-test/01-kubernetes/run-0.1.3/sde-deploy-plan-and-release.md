# Deploy & release plan — In-place update of Pod resources

Kit 0.1.3 · Skill sde/deploy-plan-and-release · Schema none

## Deploy / release split

Source: the design "In-place update of Pod resources" (status Draft), its T-10 ("put the change behind a flag with both states verified") and its §Rollback. The flag platform, flag name and phasing are not supplied.

| Change | Deploys dark | Released by |
|---|---|---|
| CRI query for a container's current CPU/memory limits (T-1) | yes, if gated: [CONFIRM: whether T-1 ships dark or live] | [CONFIRM: flag name] |
| Per-container "may be resized without a restart" setting (T-5) | yes, if gated: [CONFIRM: whether T-5 ships dark or live] | [CONFIRM: flag name] |
| PodSpec `Resources` change on a running Pod (T-4) and its validation of non-goal changes (T-9) | yes, behind the flag (T-10) | [CONFIRM: flag name] |
| Kubelet applies the resize through `UpdateContainerResources` (T-6) and failed-resize signal (T-7) | yes, behind the flag (T-10) | [CONFIRM: flag name] |
| `UpdateContainerResources` for Windows and other non-Linux runtimes (T-3) | [CONFIRM: whether runtime-side changes can be gated by the flag] | [CONFIRM: flag name; runtimes in scope] |
| Detection for FM-1 to FM-4 (T-8) | yes: no behavior change, ships with the deploy | not flag-gated: [CONFIRM: whether T-8 is gated] |
| Documentation of expected runtime behavior (T-2) | not a deploy item | not applicable |

Deploy is not release: after the deploy, no container resize is enabled until [CONFIRM: flag name] is raised past 0%. Which components the flag can and cannot gate is not supplied: [CONFIRM: flag scope].

## Window and gates

- Deploy window: [CONFIRM: deploy window]
- Freeze dates: [CONFIRM: freeze dates]
- TPM go/no-go checklist: not supplied. The blocking rows that must be green before each stage are [CONFIRM: blocking rows of the TPM go/no-go checklist, per stage]. This plan does not gate the launch; the go/no-go recommendation is `tpm/release-readiness-check`.
- Dependencies that must be in place before the stage that needs them: DEP-1 (CRI query, T-1), DEP-2 (non-Linux runtime support, T-3), DEP-3 (actors decide how to proceed on a failed resize, T-7). Needed-by dates and status: [CONFIRM: DEP-n dates and status from the program roadmap].
- SLO doc: not supplied. [CONFIRM: SLO-n from sre/define-slos-and-error-budgets]

## Pre-deploy gates

Migrations in order: the design names no migration, and its §Rollback says the input names none ("no flag platform, no migration, no deploy revert"). Whether a migration, API-version or CRI-version step ships with this change: [CONFIRM: migrations in order, each with verification and reversibility]. Backwards compatibility with existing runtimes, kubelet versions and API clients: [CONFIRM: existing clients and runtimes] (design Q-3).

Both flag states are verified before any rollout (TC-27, and the flag-on / flag-off check of T-10): [CONFIRM: environment where both states are run].

| ID | Smoke check | Expected | Verification |
|---|---|---|---|
| TC-18 | smoke: a running Linux container's CPU request or limit can be changed in place | Container start time and restart count unchanged; new CPU value in effect (read through the CRI query) | automated: [CONFIRM: framework or job]; environment [CONFIRM: environment] |
| TC-19 | smoke: a running Linux container's memory request or limit can be changed in place | Container start time and restart count unchanged; new memory value in effect (read through the CRI query) | automated: [CONFIRM: framework or job]; environment [CONFIRM: environment] |
| TC-20 | smoke: in a two-container Pod, the resizable-marked container takes a resize without a restart | Marked container takes the change without a restart; the other follows its stated setting: [CONFIRM: what the unmarked container does, since the allowed settings are not supplied] | automated: [CONFIRM: framework or job]; allowed settings [CONFIRM: allowed settings] |
| TC-21 | smoke: a resource update on a Windows node is applied and observable | Update applied and observable, as for a Linux container | manual: [CONFIRM: steps]; Windows node and runtimes [CONFIRM: runtimes] |
| TC-22 | smoke: a resize that cannot be applied tells the initiating actor so it can decide how to proceed | The actor sees [CONFIRM: what the actor is told] | automated: [CONFIRM: framework or job]; what makes a resize not possible [CONFIRM: what makes a resize not possible] |

Whether Windows nodes and an end-to-end cluster can run these checks is not supplied (test plan coverage notes: "may not be runnable as written. Not verified."). TC-21 and the cluster rows run in the canary target only where [CONFIRM: environment] allows.

## Rollout ladder

No ramp percentages, bake times, guardrail thresholds or approvers were supplied. Each is a placeholder, not a suggestion. The bake is matched to the slowest signal that matters; which signal is slowest is [CONFIRM: slowest signal, from the dashboards and alerts that exist].

| Stage | Audience % / cohort | Bake | Promote criteria | Approver |
|---|---|---|---|---|
| Deploy, flag at 0% | 0% (dark) | [CONFIRM: bake] | TC-18 to TC-22 pass (each [CONFIRM: environment]); T-8 detection is live and visible on [CONFIRM: link] | [CONFIRM: approver] |
| Canary | [CONFIRM: audience %, or cohort] | [CONFIRM: bake, matched to the slowest signal] | Container restart count and start time unchanged across resizes (FM-4 detection silent: [CONFIRM: metric or event]); M-1 at or above [CONFIRM: target from M-1]; M-2 within [CONFIRM: threshold from M-2]; FM-1, FM-2 and FM-3 detection silent through the bake ([CONFIRM: alert or log]) | [CONFIRM: approver] |
| [CONFIRM: further stages, if any] | [CONFIRM: audience %] | [CONFIRM: bake] | canary criteria held; [CONFIRM: any added criteria] | [CONFIRM: approver] |
| Full | 100% | not applicable | previous stage criteria held for the full bake | [CONFIRM: approver] |

M-1 (resource changes applied without a container restart) has baseline [CONFIRM: baseline], target [CONFIRM: target] and source [CONFIRM: source] in the metrics block. M-2 (guardrail) is itself [CONFIRM: guardrail, none named in the input or the PRD]; until it is named, no stage has a confirmed guardrail threshold. The metrics block names latency and error rate as engineering guardrails with thresholds set in the design; the design supplied none ([CONFIRM: engineering metric], [CONFIRM: threshold]).

## Rollback triggers

The flag platform, its rollback mechanics and whether it can act automatically are not supplied. Automatic triggers are preferred; each "Automatic?" cell stays open until the platform is known. Every trigger's action is the flag action, not a deploy revert. None of these triggers reverses the deploy.

| Metric | FM-n | Threshold | Action | Automatic? | Executor |
|---|---|---|---|---|---|
| Resize that could not be applied, recorded as an outcome ([CONFIRM: metric or event that records a resize that could not be applied]) | FM-1 | [CONFIRM: threshold] | [CONFIRM: flag name] to 0% | [CONFIRM: flag platform can act automatically] | on-call, [CONFIRM: name] |
| Queried CRI values differ from requested values after an update on a non-Linux runtime ([CONFIRM: alert or log]) | FM-2 | [CONFIRM: threshold] | [CONFIRM: flag name] to 0% | [CONFIRM: flag platform can act automatically] | on-call, [CONFIRM: name] |
| CRI query returns limits that differ from what the runtime applied, or the runtime does not implement the query ([CONFIRM: metric or log that compares queried values with requested values]) | FM-3 | [CONFIRM: threshold] | [CONFIRM: flag name] to 0% | [CONFIRM: flag platform can act automatically] | on-call, [CONFIRM: name] |
| Container start time or restart count differs before and after a resize ([CONFIRM: metric or event]) | FM-4 | [CONFIRM: threshold] | [CONFIRM: flag name] to 0% | [CONFIRM: flag platform can act automatically] | on-call, [CONFIRM: name] |
| M-2 guardrail breach (M-2 is not yet named: [CONFIRM: guardrail]) | [CONFIRM: FM-n] | [CONFIRM: threshold from M-2] | [CONFIRM: flag name] to 0% | [CONFIRM: flag platform can act automatically] | on-call, [CONFIRM: name] |
| SLO burn-rate alert | [CONFIRM: FM-n] | [CONFIRM: threshold] (no SLO doc supplied: [CONFIRM: SLO-n]) | [CONFIRM: flag name] to 0% | [CONFIRM: flag platform can act automatically] | on-call, [CONFIRM: name] |

FM-5 (resize submitted to a container whose setting does not allow it) and FM-6 (non-goal change submitted) have no trigger here: the design gives them no behavior or detection ([CONFIRM: behavior], [CONFIRM: metric, log or event]). FM-7 is a PRD non-goal and its effect is not assessed ([CONFIRM: effect]); no trigger.

Deploy rollback is manual, per the design's §Rollback, which is copied here as written and is not yet filled:

1. [CONFIRM: flag name, and the step that turns it off]
2. [CONFIRM: next undo step, in order]
3. [CONFIRM: further undo steps]

What rollback does not undo: [CONFIRM: data, state and consumers affected]. Resource values already changed on running Pods, and what the new CRI query reports for them after rollback: [CONFIRM: effect on already-resized containers].

## Flag ledger

| Flag | Owner | Removal date | Both states tested (evidence) |
|---|---|---|---|
| [CONFIRM: flag name] | [CONFIRM: owner] | [CONFIRM: removal date] | TC-27 (flag flipped mid-resize, both states verified; manual: [CONFIRM: steps]); T-10 flag-on and flag-off run |

Debt: the flag has no removal date in the input. Until one is supplied, the plan carries it as debt. A flag is a loan, not a gift. Whether the PRD's phasing names more than one flag: [CONFIRM: phasing and flag].

## Comms

| Who | Channel | Stage | Sender |
|---|---|---|---|
| Owning team of DEP-1 (CRI query for current limits) | [CONFIRM: channel] | before the deploy; again at each promote | [CONFIRM: sender] |
| Owning team of DEP-2 (runtime support for `UpdateContainerResources` on Windows and non-Linux runtimes) | [CONFIRM: channel] | before the deploy; again at each promote | [CONFIRM: sender] |
| Owning team of DEP-3 (actors named in the input: users, VPA, StatefulSet, JobController) | [CONFIRM: channel] | before the canary; at any rollback | [CONFIRM: sender] |
| The owning teams themselves | [CONFIRM: team] for DEP-1, DEP-2, DEP-3 | not applicable | not applicable |
| On-call | [CONFIRM: channel] | before the deploy; at any rollback | [CONFIRM: sender] |
| Runtime implementers (documentation T-2 location) | [CONFIRM: channel] | at full | [CONFIRM: sender] |
| Anyone else to be told (support, stakeholders) | [CONFIRM: who, channel, stage, sender] | [CONFIRM: stage] | [CONFIRM: sender] |

## On-call runbook order

For the person paged at 2am who did not write the feature. No runbook was supplied: [CONFIRM: RB-n from sre/write-runbook-and-handoff]. Dashboards and alerts that exist today are not supplied: [CONFIRM: link] for each.

1. Confirm what fired: which FM-n trigger from the Rollback triggers table, and on which stage. Link: [CONFIRM: link]. Executor: on-call, [CONFIRM: name].
2. If the trigger is automatic and has acted, check the flag is at 0%. Link: [CONFIRM: link to the flag platform]. Executor: on-call, [CONFIRM: name].
3. If it has not acted, set [CONFIRM: flag name] to 0%. The exact command or control is [CONFIRM: flag platform and how to flip it]. Whether a person can flip it at 2am without the author: [CONFIRM: who can flip the flag]. Executor: on-call, [CONFIRM: name].
4. Check that the restart count and start time of an affected container are not moving (FM-4 detection: [CONFIRM: metric or event]). Executor: on-call, [CONFIRM: name].
5. Run the CRI query for the container and compare it with the requested values (FM-2, FM-3). Command: [CONFIRM: command]. Executor: on-call, [CONFIRM: name].
6. Do not revert the deploy. Deploy rollback is manual and follows the design's §Rollback steps above; start it only on the named owner's say-so: [CONFIRM: who decides a deploy rollback].
7. Escalate per the org's chain: [CONFIRM: escalation path]. Tell the DEP-n owning teams per Comms.
8. Record what happened (outcome, stage, trigger) for the postmortem: [CONFIRM: where].

Safe-to-rerun status of steps 2 to 5: [CONFIRM: whether each step is safe to rerun].

## Post-promote checks

- After each promote, a reviewer other than the author sees, for a resized container, the start time and restart count unchanged and the new values in effect, read through the CRI query (TC-18, TC-19 repeated: [CONFIRM: environment]).
- M-1 reads at or above [CONFIRM: target] on [CONFIRM: source]; M-2 within [CONFIRM: threshold].
- FM-1 to FM-4 detection is silent, and visible on [CONFIRM: link].
- Flag-removal reminder: remove [CONFIRM: flag name] by [CONFIRM: removal date]; reminder owner [CONFIRM: owner]. The M-1 review dates are [CONFIRM: review date].

## Handoff

To: tpm/release-readiness-check (stages align to its blocking rows), sre/write-runbook-and-handoff (on-call runbook order) · Carries: TC-18, TC-19, TC-20, TC-21, TC-22, TC-27, FM-1, FM-2, FM-3, FM-4, FM-5, FM-6, FM-7, M-1, M-2, DEP-1, DEP-2, DEP-3, T-1, T-3, T-7, T-8, T-10 · Open: [CONFIRM: flag name]; [CONFIRM: flag platform can act automatically]; [CONFIRM: flag platform and how to flip it]; [CONFIRM: who can flip the flag]; [CONFIRM: name]; [CONFIRM: approver]; [CONFIRM: deploy window]; [CONFIRM: freeze dates]; [CONFIRM: blocking rows of the TPM go/no-go checklist, per stage]; [CONFIRM: audience %, or cohort]; [CONFIRM: bake]; [CONFIRM: slowest signal, from the dashboards and alerts that exist]; [CONFIRM: further stages, if any]; [CONFIRM: threshold]; [CONFIRM: threshold from M-2]; [CONFIRM: guardrail]; [CONFIRM: guardrail, none named in the input or the PRD]; [CONFIRM: baseline]; [CONFIRM: target]; [CONFIRM: source]; [CONFIRM: engineering metric]; [CONFIRM: link]; [CONFIRM: link to the flag platform]; [CONFIRM: RB-n from sre/write-runbook-and-handoff]; [CONFIRM: SLO-n]; [CONFIRM: SLO-n from sre/define-slos-and-error-budgets]; [CONFIRM: FM-n]; [CONFIRM: DEP-n dates and status from the program roadmap]; [CONFIRM: team]; [CONFIRM: migrations in order, each with verification and reversibility]; [CONFIRM: existing clients and runtimes]; [CONFIRM: environment]; [CONFIRM: environment where both states are run]; [CONFIRM: framework or job]; [CONFIRM: steps]; [CONFIRM: runtimes]; [CONFIRM: allowed settings]; [CONFIRM: what the unmarked container does, since the allowed settings are not supplied]; [CONFIRM: what the actor is told]; [CONFIRM: what makes a resize not possible]; [CONFIRM: metric or event that records a resize that could not be applied]; [CONFIRM: alert or log]; [CONFIRM: metric or log that compares queried values with requested values]; [CONFIRM: metric or event]; [CONFIRM: metric, log or event]; [CONFIRM: behavior]; [CONFIRM: effect]; [CONFIRM: flag name, and the step that turns it off]; [CONFIRM: next undo step, in order]; [CONFIRM: further undo steps]; [CONFIRM: data, state and consumers affected]; [CONFIRM: effect on already-resized containers]; [CONFIRM: owner]; [CONFIRM: removal date]; [CONFIRM: phasing and flag]; [CONFIRM: review date]; [CONFIRM: flag scope]; [CONFIRM: whether T-1 ships dark or live]; [CONFIRM: whether T-5 ships dark or live]; [CONFIRM: whether runtime-side changes can be gated by the flag]; [CONFIRM: whether T-8 is gated]; [CONFIRM: channel]; [CONFIRM: sender]; [CONFIRM: stage]; [CONFIRM: who, channel, stage, sender]; [CONFIRM: command]; [CONFIRM: who decides a deploy rollback]; [CONFIRM: escalation path]; [CONFIRM: where]; [CONFIRM: whether each step is safe to rerun]; [CONFIRM: any added criteria]

## Import target

GitHub — the release issue.
Also: the runbook-order section pastes into the Confluence runbook page.
