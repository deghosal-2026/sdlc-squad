# Deploy & release plan — in-place update of Pod resources (KEP-1287), [CONFIRM: Kubernetes release]

Kit 0.1.3 · Skill sde/deploy-plan-and-release · Schema none

Inputs used: the KEP-1287 problem and goals (input.md); the design `run-0.1.3b/sde-technical-design-and-breakdown.md` (FM-1 to FM-11, T-1 to T-15, AC-n as cited there); the metrics block `run-0.1.3b/pmt-define-success-metrics.md` (M-1 to M-4, engineering guardrails). Not supplied: the test plan (no TC-n), the TPM go/no-go checklist, the SLO doc, dashboards, alert rules, on-call names, release calendar, ramp or threshold values. Every such value is `[CONFIRM]`. No code was read; the design's code cells stay `[CONFIRM: read the code]` and nothing below describes existing code as fact.

## Deploy / release split

- **Resize path (design T-1, T-8).** Deploys dark behind a feature gate, `[CONFIRM: feature gate name]`. The design's T-1 DoD says that with the flag off a CPU change on a running container is refused as today, and with it on the same change is accepted. Released by: the gate set to on. Proposed: a versioned feature gate, alpha (off by default) then beta then GA, per Kubernetes release, because the input says the change ships in Kubernetes releases and names no other mechanism.
- **PodSpec validation for CPU and memory changes (design T-6).** Dark or released: `[CONFIRM: gated or not]`. The design makes T-6 depend on T-1 but does not say that T-6 is behind the same gate.
- **Per-container resize setting, new PodSpec field (design T-7).** Dark or released: `[CONFIRM: gated or not]`. Existing Pods without the field: `[CONFIRM: default when unset]` (design §Data model).
- **CRI query for current CPU and memory limits (design T-2, T-3).** Dark or released: `[CONFIRM: gated or not]`. It is a new runtime-facing call; the design does not say whether runtimes see it before the gate is on.
- **`UpdateContainerResources` request change, not Linux-specific (design T-4).** Dark or released: `[CONFIRM: gated or not]`. The design marks it possibly breaking for existing runtimes: `[CONFIRM: existing clients]`.
- **Pod status reporting of outcome and reason (design T-9).** Dark or released: `[CONFIRM: gated or not]`.
- **Documentation (design T-13).** Not a deploy artifact; released with the release notes `[CONFIRM: channel]`.

Proposed: enable the gate only after the runtimes in scope answer the CRI query and apply `UpdateContainerResources` (design DEP-1 and DEP-2, FM-11 version skew). Reason: a kubelet with the new flow meeting a runtime without the query must report "not possible", not succeed silently.

## Window and gates

- Deploy window: `[CONFIRM: deploy window]`. Release freeze dates: `[CONFIRM: release freeze dates]`. Kubernetes release date: `[CONFIRM: Kubernetes release]`.
- TPM go/no-go blocking rows that must be green before each stage: `[CONFIRM: TPM go/no-go checklist]`. No checklist was supplied, so no row is named here.
- Runtime dependencies that must be done before stage 1: DEP-1 (CRI query, design T-2, T-3) and DEP-2 (non-Linux runtimes, design T-4, T-5). Their status: `[CONFIRM: DEP-1 status]`, `[CONFIRM: DEP-2 status]`.

## Pre-deploy gates

Ordering gate (not a migration): runtimes in scope apply `UpdateContainerResources` and answer the CRI query before the gate is enabled anywhere (Proposed, reason in the split above). Verification: design T-15 plus `[CONFIRM: TC-n from the test plan]`.

Migrations: the design names none (its data-model changes are the PodSpec field, the CRI shape and the Pod status). Migration order and reversibility: `[CONFIRM: any data migration and its order, reversible or not]`.

| ID | Smoke check | Expected | Verification |
|---|---|---|---|
| [CONFIRM: TC-n from the test plan] | smoke: the CRI query returns a running container's configured CPU and memory limits | the configured limits (AC-1) | [CONFIRM: verification] |
| [CONFIRM: TC-n from the test plan] | smoke: a CPU and memory change on a running container is accepted with the gate on and refused as today with it off | accepted with the gate on; refused with a stated reason with it off (design T-1, T-6; FM-6, FM-7) | [CONFIRM: verification] |
| [CONFIRM: TC-n from the test plan] | smoke: after a resize, the container's start time and restart count are unchanged | both unchanged (AC-3, AC-4) | [CONFIRM: verification] |
| [CONFIRM: TC-n from the test plan] | smoke: a not-possible resize shows its reason in Pod status | reason readable by the initiating actor (AC-9) | [CONFIRM: verification] |
| [CONFIRM: TC-n from the test plan] | smoke: a runtime without the CRI query reports "not possible", never a silent success | reason `runtime lacks query` (FM-11, design T-15) | [CONFIRM: verification] |
| [CONFIRM: TC-n from the test plan] | smoke: both gate states verified before rollout | refused with the gate off; works with it back on (design T-14, Rollback steps 1 and 2) | [CONFIRM: verification] |

## Rollout ladder

Proposed: the stages below are feature-gate stages, not percentage ramps. The input names no percentage mechanism. Each stage advances at a Kubernetes release boundary: `[CONFIRM: release numbers per stage]`.

| Stage | Audience % / cohort | Bake | Promote criteria | Approver |
|---|---|---|---|---|
| 0. Ships dark | gate off in every cluster; no cluster sets it | [CONFIRM: bake] | pre-deploy gate rows above green; TPM blocking rows green `[CONFIRM: TPM go/no-go checklist]` | [CONFIRM: approver] |
| 1. Alpha, opt-in | clusters that set the gate, `[CONFIRM: opt-in cohort]` | [CONFIRM: bake, matched to the FM-9 stuck-resize tolerance `[CONFIRM: tolerance]`] | M-4 restarts or failures after an applied resize within `[CONFIRM: threshold]` over `[CONFIRM: window]`; kubelet resize error rate within `[CONFIRM: threshold]`; oldest in-progress resize age within `[CONFIRM: threshold]` | [CONFIRM: approver] |
| 2. Beta, default on | default on, excluding clusters that opt out, `[CONFIRM: default-on scope]` | [CONFIRM: bake] | post-update mismatch counter (FM-4) within `[CONFIRM: threshold]`; M-1 at `[CONFIRM: target]` from `[CONFIRM: baseline]` | [CONFIRM: approver] |
| 3. GA | gate locked on in all clusters | none, held at stage 2 criteria | stage 2 criteria held through `[CONFIRM: window]`; M-1 reviewed on `[CONFIRM: review date]` under the metrics decision rule | [CONFIRM: approver] |

Measurable criteria above use the metrics block's M-1 (Proposed definition, not yet accepted: `[CONFIRM: accept M-1 definition]`) and M-4, and the design's engineering guardrails (resize apply latency, kubelet resize error rate, `UpdateContainerResources` error rate per runtime). Their numeric values are not supplied.

## Rollback triggers

| Metric | FM-n | Threshold | Action | Automatic? | Executor |
|---|---|---|---|---|---|
| `UpdateContainerResources` error rate per runtime (guardrail) | FM-1, FM-3 | [CONFIRM: threshold] | `[CONFIRM: feature gate name]` to 0% | [CONFIRM: flag platform can act automatically] | whoever is on call, `[CONFIRM: rotation]` |
| Kubelet resize error rate (guardrail) | FM-1 | [CONFIRM: threshold] | `[CONFIRM: feature gate name]` to 0% | [CONFIRM: flag platform can act automatically] | whoever is on call, `[CONFIRM: rotation]` |
| Post-update mismatch counter | FM-4 | [CONFIRM: threshold] | `[CONFIRM: feature gate name]` to 0% | [CONFIRM: flag platform can act automatically] | whoever is on call, `[CONFIRM: rotation]` |
| Oldest in-progress resize age (gauge) | FM-9 | [CONFIRM: threshold] | `[CONFIRM: feature gate name]` to 0% | [CONFIRM: flag platform can act automatically] | whoever is on call, `[CONFIRM: rotation]` |
| M-4 restarts or failures after an applied resize | FM-8 | [CONFIRM: threshold] | `[CONFIRM: feature gate name]` to 0% | [CONFIRM: flag platform can act automatically] | whoever is on call, `[CONFIRM: rotation]` |
| Resize apply latency (guardrail) | [CONFIRM: FM-n] | [CONFIRM: threshold] | `[CONFIRM: feature gate name]` to 0% | [CONFIRM: flag platform can act automatically] | whoever is on call, `[CONFIRM: rotation]` |
| Outcome `runtime lacks query` count (version skew) | FM-11 | [CONFIRM: threshold] | `[CONFIRM: feature gate name]` to 0% | [CONFIRM: flag platform can act automatically] | whoever is on call, `[CONFIRM: rotation]` |

- No trigger auto-reverses a deploy. No migration is named, so no deploy-level reversal is triggered by a metric. If a migration is added, the rule applies: the trigger flips the gate to 0% and does not reverse the deploy.
- Deploy rollback (revert the deployed change) is manual, per the design's §Rollback step 4: `[CONFIRM: undo mechanics]`.
- Dashboards and alert rules for these metrics: none supplied, `[CONFIRM: dashboard]`, `[CONFIRM: alert]`. Design T-12 owns them.

## Flag ledger

| Flag | Owner | Removal date | Both states tested (evidence) |
|---|---|---|---|
| `[CONFIRM: feature gate name]` (design T-1, resize path) | [CONFIRM: owner] | [CONFIRM: removal date] | [CONFIRM: TC-n from the test plan]; design T-14 rehearsal planned, not yet run |

Debt: no removal date was supplied, so this flag is flagged as debt in this plan until one is set. The per-container resize setting (design T-7) is a PodSpec field, not a flag; its lifecycle is `[CONFIRM: owner]`.

## Comms

- Owning team of DEP-1 (CRI query): `[CONFIRM: team]` · channel `[CONFIRM: channel]` · before stage 0 · sender `[CONFIRM: sender]`
- Owning teams of DEP-2 (Windows and non-Linux runtimes): `[CONFIRM: team]` · channel `[CONFIRM: channel]` · before stage 1 · sender `[CONFIRM: sender]`
- Owning teams of DEP-3 (actors: users, VPA, StatefulSet, JobController, who read the outcome): `[CONFIRM: team]` · channel `[CONFIRM: channel]` · before stage 1 · sender `[CONFIRM: sender]`
- On-call rotation: `[CONFIRM: rotation]` · channel `[CONFIRM: channel]` · before stage 1 · sender `[CONFIRM: sender]`
- Release notes (gate off by default, reason strings new): `[CONFIRM: channel]` · at stage 0 · sender `[CONFIRM: sender]`

## On-call runbook order

Runbook link: `[CONFIRM: RB-n from sre/write-runbook-and-handoff]`. Executor for every step: whoever is on call, `[CONFIRM: on-call name]`, without the author.

1. Check the gate state in the affected cluster. Link: `[CONFIRM: how to read gate state]`.
2. Check the resize outcome counter by outcome and reason (applied, not possible, superseded), per runtime. Link: `[CONFIRM: dashboard]`.
3. Check the mismatch counter (FM-4), the oldest in-progress resize age (FM-9) and the `runtime lacks query` count (FM-11). Link: `[CONFIRM: dashboard]`.
4. If a trigger fired, set `[CONFIRM: feature gate name]` to 0%. Command: `[CONFIRM: gate-set command]`. Then verify that a new resize is refused and that in-progress resizes read "not possible" with reason `feature off` (design §Rollback steps 1 and 2).
5. Do not revert the deployed change. Deploy rollback is manual, owner `[CONFIRM: owner]`, per `[CONFIRM: undo mechanics]`.
6. Escalate: `[CONFIRM: escalation path]`.

## Post-promote checks

- Applied resizes leave the container's start time and restart count unchanged (AC-3, AC-4), read from the restart event (design FM-8 detection).
- Every not-possible resize carries a reason in Pod status (AC-9). No resize succeeds silently when the runtime lacks the query (FM-11).
- M-1 is read as defined in the metrics block, once `[CONFIRM: accept M-1 definition]` is answered.
- Flag-removal reminder: gate `[CONFIRM: feature gate name]` is removed by `[CONFIRM: removal date]`; reminder owner `[CONFIRM: owner]`.

## Handoff

To: tpm/release-readiness-check (go/no-go blocking rows, this plan's stage 0 to 3 gates) · sre/write-runbook-and-handoff (RB-n for the runbook order) · sde/generate-test-ideas-and-cases (TC-n for the smoke rows) · Carries: FM-1, FM-3, FM-4, FM-8, FM-9, FM-11, T-1, T-6, T-14, T-15, AC-1, AC-3, AC-4, AC-9, M-1, M-4 · Open: [CONFIRM: TC-n from the test plan]; [CONFIRM: Kubernetes release]; [CONFIRM: deploy window]; [CONFIRM: release freeze dates]; [CONFIRM: TPM go/no-go checklist]; [CONFIRM: any data migration and its order, reversible or not]; [CONFIRM: gated or not]; [CONFIRM: feature gate name]; [CONFIRM: DEP-1 status]; [CONFIRM: DEP-2 status]; [CONFIRM: flag platform can act automatically]; [CONFIRM: undo mechanics]; [CONFIRM: owner]; [CONFIRM: removal date]; [CONFIRM: approver]; [CONFIRM: bake]; [CONFIRM: opt-in cohort]; [CONFIRM: default-on scope]; [CONFIRM: release numbers per stage]; [CONFIRM: threshold]; [CONFIRM: window]; [CONFIRM: tolerance]; [CONFIRM: target]; [CONFIRM: baseline]; [CONFIRM: review date]; [CONFIRM: accept M-1 definition]; [CONFIRM: FM-n]; [CONFIRM: rotation]; [CONFIRM: on-call name]; [CONFIRM: dashboard]; [CONFIRM: alert]; [CONFIRM: team]; [CONFIRM: channel]; [CONFIRM: sender]; [CONFIRM: how to read gate state]; [CONFIRM: gate-set command]; [CONFIRM: escalation path]; [CONFIRM: RB-n from sre/write-runbook-and-handoff]; [CONFIRM: verification]; [CONFIRM: default when unset]; [CONFIRM: existing clients]; [CONFIRM: read the code]

## Import target

GitHub — the release issue.
Also: the runbook-order section pastes into the Confluence runbook page.
