# Deploy & release plan — In-place update of Pod resources (KEP-1287)

Kit 0.1.3 · Skill sde/deploy-plan-and-release · Schema none

## Deploy / release split

Every change below deploys dark in the Kubernetes release and is released only when its switch is turned on. "Deploys dark" means the code is in the release with the resize path off.

| Change (design ID) | Deploys dark? | Released by |
|---|---|---|
| Kubelet resize flow: read limits, apply, re-read, report outcome (T-3, T-8, T-11) | yes | Resize feature gate, `[CONFIRM: flag name]` (T-1) |
| PodSpec validation that accepts CPU/memory changes on a running container (T-6) | yes | Same gate. With it off, a CPU change is refused as today (T-1 DoD) |
| Per-container resize setting (T-7) | yes | `[CONFIRM: own gate, or the same gate]`. Design §Rollback says reading the setting is flag-gated |
| Pod status outcome and reason (T-9) | yes | Same gate |
| Failure paths, observability, runtime behavior docs (T-10, T-12, T-13) | yes | Same gate; docs go out with it |
| CRI query (T-2) and CRI `UpdateContainerResources` change (T-4) | no | Not flag-gated. A CRI wire change cannot be hidden behind a kubelet switch. It is inert until the kubelet calls it. Breaking or not: `[CONFIRM: existing clients]` (T-4) |

Proposed: one feature gate for the resize path, named `[CONFIRM: flag name]`, covering T-1, T-6, T-8, T-9, T-10, T-11 and T-12. Reason: the input says this ships in Kubernetes releases, and no flag platform or flag name was supplied.

## Window and gates

- Deploy window: `[CONFIRM: deploy window]`.
- Release cycle and freeze dates: `[CONFIRM: release cycle and freeze dates]`.
- Kubernetes release the change lands in: `[CONFIRM: release]`.
- TPM go/no-go checklist: not supplied. Blocking rows per stage: `[CONFIRM: TPM go/no-go rows]`.
- Before the first stage: T-14 (both flag states rehearsed) is recorded. T-5 conformance is recorded for each runtime in scope before any stage that lets that runtime receive a resize. T-12 dashboard exists: `[CONFIRM: dashboard link]`. These rows come from the design; the TPM checklist decides whether they block.

## Pre-deploy gates

Migrations: none named in the design. `[CONFIRM: migrations, including any stored-API change for the per-container setting]`. Reversible: `[CONFIRM: reversible]`.

| ID | Smoke check | Expected | Verification |
|---|---|---|---|
| `[CONFIRM: TC-n from the test plan]` | smoke: CPU change on a running container, gate on | New value in effect; start time and restart count unchanged (AC-3, AC-4) | `[CONFIRM: verification]` |
| `[CONFIRM: TC-n from the test plan]` | smoke: same change, gate off | Refused as today (T-1) | `[CONFIRM: verification]` |
| `[CONFIRM: TC-n from the test plan]` | smoke: memory change on a running container, gate on | Accepted; new value in effect (T-6, AC-4) | `[CONFIRM: verification]` |
| `[CONFIRM: TC-n from the test plan]` | smoke: change to an extended resource or a non-restartable InitContainer | Refused with a stated reason (FM-7) | `[CONFIRM: verification]` |
| `[CONFIRM: TC-n from the test plan]` | smoke: resize the node cannot hold | "Not possible" with reason in Pod status; container unchanged (FM-5, AC-9) | `[CONFIRM: verification]` |
| `[CONFIRM: TC-n from the test plan]` | smoke: runtime without the new query | "Not possible", reason `runtime lacks query`, never a silent success (FM-11) | `[CONFIRM: verification]` |
| `[CONFIRM: TC-n from the test plan]` | smoke: non-Linux runtime, `UpdateContainerResources` | Applied; query returns new values (T-5, AC-5, AC-6); runtimes `[CONFIRM: runtimes]` | `[CONFIRM: verification]` |
| `[CONFIRM: TC-n from the test plan]` | smoke: kubelet stopped mid-resize, then restarted | Ends at desired values or "not possible" (FM-2, T-11) | `[CONFIRM: verification]` |
| `[CONFIRM: TC-n from the test plan]` | smoke: both flag states | Refused with gate off, works with gate on (T-14) | `[CONFIRM: verification]` |

No TC-n IDs were supplied, so every smoke row carries a `[CONFIRM]` in its ID cell. The AC-n references come from the design's acceptance criteria, not from a test plan.

## Rollout ladder

Proposed: a versioned feature gate moving alpha → beta → GA, off by default in each release. Reason: the change ships in Kubernetes releases, and the stage mechanism for a release-gated feature is the gate, not a percentage ramp. The project's own release-stage rules apply: `[CONFIRM: project release-stage rules as written]`.

| Stage | Audience % / cohort | Bake | Promote criteria | Approver |
|---|---|---|---|---|
| Alpha | Gate off by default; opt-in clusters `[CONFIRM: opt-in cohort]` | `[CONFIRM: bake]`, not shorter than the in-progress tolerance `[CONFIRM: tolerance]` | M-1 reported on opt-in clusters; FM-1 to FM-4 outcome counters below `[CONFIRM: threshold]`; T-5 conformance recorded for each runtime in scope | `[CONFIRM: approver]` |
| Beta | `[CONFIRM: audience and default state]` | `[CONFIRM: bake]` | M-4 at or below `[CONFIRM: threshold]` through the bake; no rollback trigger fired | `[CONFIRM: approver]` |
| GA | `[CONFIRM: GA rule]` | — | Beta criteria held; flag ledger removal date set | `[CONFIRM: approver]` |

## Rollback triggers

Proposed: the FM-n below are the design's Proposed failure modes. Each trigger uses the design's FM-n verbatim. Thresholds are not supplied and stay `[CONFIRM]`.

| Metric | FM-n | Threshold | Action | Automatic? | Executor |
|---|---|---|---|---|---|
| M-4 restarts or failures after an applied resize | FM-8 | `[CONFIRM: threshold]` | `[CONFIRM: flag name]` to 0% | `[CONFIRM: flag platform can act automatically]` | On-call, `[CONFIRM: name]` |
| Kubelet resize error rate; `UpdateContainerResources` error rate per runtime | FM-1 | `[CONFIRM: threshold]` | `[CONFIRM: flag name]` to 0% | `[CONFIRM: flag platform can act automatically]` | On-call, `[CONFIRM: name]` |
| Outcome "not possible", reason `runtime unsupported` | FM-3 | `[CONFIRM: threshold]` | `[CONFIRM: flag name]` to 0% | `[CONFIRM: flag platform can act automatically]` | On-call, `[CONFIRM: name]` |
| Outcome "not possible", reason `runtime lacks query` (version skew) | FM-11 | `[CONFIRM: threshold]` | `[CONFIRM: flag name]` to 0% | `[CONFIRM: flag platform can act automatically]` | On-call, `[CONFIRM: name]` |
| Post-update mismatch counter | FM-4 | `[CONFIRM: threshold]` | `[CONFIRM: flag name]` to 0% | `[CONFIRM: flag platform can act automatically]` | On-call, `[CONFIRM: name]` |
| Start-up reconciliation mismatch counter | FM-2 | `[CONFIRM: threshold]` | `[CONFIRM: flag name]` to 0% | `[CONFIRM: flag platform can act automatically]` | On-call, `[CONFIRM: name]` |
| Age of oldest in-progress resize | FM-9 | `[CONFIRM: threshold]` (design alert threshold) | `[CONFIRM: flag name]` to 0% | `[CONFIRM: flag platform can act automatically]` | On-call, `[CONFIRM: name]` |
| Resize apply latency (engineering guardrail, design §Observability) | `[CONFIRM: FM-n]` | `[CONFIRM: threshold]` | `[CONFIRM: flag name]` to 0% | `[CONFIRM: flag platform can act automatically]` | On-call, `[CONFIRM: name]` |

Proposed: "to 0%" is the flag action the skill requires. For a feature gate it means the gate set off. `[CONFIRM: the wording the flag platform uses]`.

Deploy rollback is never automatic. It is manual, per the design's §Rollback step 4: `[CONFIRM: undo mechanics]`. A trigger flips the flag and does not reverse the deploy.

## Flag ledger

| Flag | Owner | Removal date | Both states tested (evidence) |
|---|---|---|---|
| `[CONFIRM: flag name]` (resize path, T-1) | `[CONFIRM: owner]` | `[CONFIRM: removal date]` (flagged as debt until set) | `[CONFIRM: TC-n]`; T-14 rehearsal `[CONFIRM: evidence]` |
| `[CONFIRM: flag name]` (per-container setting, T-7), only if it has its own gate | `[CONFIRM: owner]` | `[CONFIRM: removal date]` (flagged as debt until set) | `[CONFIRM: TC-n]` |

## Comms

Nothing was supplied for who is told, on which channel, at which stage, or by whom. Parties the design names:

- DEP-1 owner (CRI query), `[CONFIRM: team]`. Told before alpha.
- DEP-2 owners (non-Linux runtimes), `[CONFIRM: team]`. Told before alpha, because T-5 conformance depends on them.
- DEP-3 actors (VPA, StatefulSet, JobController), `[CONFIRM: team]`. Told before the stage that exposes outcomes to them.
- Pod API owner for the PodSpec change (T-6, T-7), `[CONFIRM: DEP-n from the program roadmap]`. Told before alpha.
- Runtime implementers, via the written behavior (T-13): `[CONFIRM: documentation owner and channel]`.
- Each stage: `[CONFIRM: channel]`, `[CONFIRM: sender]`.

## On-call runbook order

Executor for every step: on-call, `[CONFIRM: name]`. Links: `[CONFIRM: dashboard link]`.

1. Check the resize outcome counter by outcome and reason, per node and per runtime (design §Observability).
2. Check the post-update mismatch counter (FM-4) and the oldest in-progress resize gauge (FM-9).
3. Check restart-caused-by-resize Pod events against applied resizes (FM-8, M-4).
4. If a trigger in §Rollback triggers breaches, set `[CONFIRM: flag name]` to 0%. Expect new requests refused with reason `feature off` and in-progress resizes reported "not possible" (design §Rollback steps 1 and 2). The author is not needed.
5. Do not revert the deploy. If the flag change does not stop the breach, escalate via `[CONFIRM: escalation path (sev + who)]`. Deploy rollback follows the design's §Rollback step 4, `[CONFIRM: undo mechanics]`.
6. Record the trigger, the time and the flag state in `[CONFIRM: incident record]`.

## Post-promote checks

- The promoted state shows the outcome counters with a non-zero sample after a triggered resize (T-12 DoD), and the stuck-resize alert fires on a forced stuck resize at `[CONFIRM: threshold]`.
- M-1 is read with start time and restart count unchanged. M-1 is Proposed; accept or reject it (pmt metrics Q-1). Event names await `[CONFIRM: EV-n from the instrumentation spec]`.
- Flag removal reminder: `[CONFIRM: flag name]` is removed by `[CONFIRM: removal date]`, owned by `[CONFIRM: owner]`.

## Handoff

To: tpm/release-readiness-check, sre/write-runbook-and-handoff · Carries: M-1, M-4, FM-1, FM-2, FM-3, FM-4, FM-8, FM-9, FM-11, T-1, T-5, T-14; no TC-n IDs were supplied · Open: `[CONFIRM: TC-n from the test plan]`; `[CONFIRM: TPM go/no-go rows]`; `[CONFIRM: deploy window]`; `[CONFIRM: release cycle and freeze dates]`; `[CONFIRM: flag name]`; `[CONFIRM: flag platform can act automatically]`; `[CONFIRM: threshold]`; `[CONFIRM: approver]`; `[CONFIRM: owner]`; `[CONFIRM: removal date]`; `[CONFIRM: existing clients]`; `[CONFIRM: runtimes]`; `[CONFIRM: bake]`; `[CONFIRM: audience and default state]`; `[CONFIRM: GA rule]`; `[CONFIRM: opt-in cohort]`; `[CONFIRM: undo mechanics]`; `[CONFIRM: migrations, including any stored-API change for the per-container setting]`; `[CONFIRM: FM-n]`; `[CONFIRM: escalation path (sev + who)]`; `[CONFIRM: name]`; `[CONFIRM: dashboard link]`; `[CONFIRM: team]`; `[CONFIRM: DEP-n from the program roadmap]`; `[CONFIRM: EV-n from the instrumentation spec]`; `[CONFIRM: documentation owner and channel]`; `[CONFIRM: channel]`; `[CONFIRM: sender]`; `[CONFIRM: verification]`; `[CONFIRM: evidence]`; `[CONFIRM: incident record]`; `[CONFIRM: project release-stage rules as written]`; `[CONFIRM: release]`; `[CONFIRM: tolerance]`; `[CONFIRM: existing clients]`

## Import target

GitHub — the release issue.
Also: the runbook-order section pastes into the Confluence runbook page.
