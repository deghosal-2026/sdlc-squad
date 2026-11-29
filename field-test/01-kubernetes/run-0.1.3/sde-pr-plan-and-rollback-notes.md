## What this changes

Kit 0.1.3 · Skill sde/pr-plan-and-rollback-notes · Schema pr-description@0.1.3

Adds the new CRI query that returns the CPU and memory limits currently configured on a container (CRI definition and runtime implementations: [CONFIRM: read the code]). Serves: REQ-4 · T-1
Closes #[CONFIRM: issue]
Out of scope: T-2 (documentation of runtime behavior), T-3 (non-Linux `UpdateContainerResources`), T-4 (PodSpec `Resources` change), T-5 (per-container resize setting), T-6 (kubelet resize), T-7 (failed-resize signal), T-8 (detection for FM-1 to FM-4), T-9 (non-goal change handling), T-10 (flag). Each is its own PR. This PR is T-1 because the design's other tasks (T-2, T-3, T-6, T-7, T-8) depend on it and T-1 depends only on DEP-1. [CONFIRM: that T-1 is the intended first PR; the design gives task order by ID, not a sequence]

## Implementation checklist (merge order)

- [ ] [CONFIRM: T-n] migration: the design has no migration task and states none
- [ ] T-1 code with its tests: the new CRI query on the CRI definition and the runtime implementations in scope ([CONFIRM: read the code]; [CONFIRM: runtimes]); blocked on DEP-1 ([CONFIRM: team])
- [ ] T-10 flag wiring: [CONFIRM: flag name], default off. [CONFIRM: whether the flag wiring ships in this PR or in the PR for T-10, which also depends on T-4 and T-6]

## Verification

| TC-n | Command | Expected output | Where (local / CI / staging) |
|---|---|---|---|
| TC-10 | [CONFIRM: framework or job; command] | Response carries the container's current CPU and memory limits ([CONFIRM: expected output; the request and response shape is not supplied]) | [CONFIRM: where; no automation surface supplied] |
| TC-9 | [CONFIRM: framework or job; command] | After an update through `UpdateContainerResources`, the query returns the new CPU and memory values | [CONFIRM: where; no automation surface supplied] |
| TC-11 | [CONFIRM: framework or job; command] | [CONFIRM: response]; kubelet reaction [CONFIRM: kubelet behavior] | [CONFIRM: where; no automation surface supplied] |

No command was supplied and no test output was pasted, so none of these rows has been run. The T-1 DoD (a reviewer other than the author runs an update, then the query, and the query returns the new CPU and memory values) is checked by TC-9 and TC-10. TC-9 uses `UpdateContainerResources`, which this PR does not change for non-Linux runtimes; whether a Linux runtime in scope can run it in this PR is [CONFIRM: environment].

## Migration / backfill order

No data movement is stated in the design for T-1. The input names no migration or backfill. [CONFIRM: that no data moves in this PR]

## Rollback

- Rollback step: The input names no undo mechanics: no flag platform, no migration, no deploy revert (PRD phasing and flag: [CONFIRM: phasing and flag]). So no step is asserted. Ordered steps, to be filled from the user's facts:
  1. [CONFIRM: flag name, and the step that turns it off]
  2. [CONFIRM: next undo step, in order]
  3. [CONFIRM: further undo steps]

  Both flag states (on and off) are verified before rollout: [CONFIRM: flag name].
- What rollback does **not** undo: [CONFIRM: data, state and consumers affected]. Resource values already changed on running Pods, and what the new CRI query reports for them after rollback, are not stated by the input and are [CONFIRM: effect on already-resized containers].
- Blast radius if this is wrong (one-way or two-way door): [CONFIRM: one-way or two-way door; the design does not say, and whether adding a CRI query is breaking for existing runtimes and clients is [CONFIRM: existing clients and runtimes]]

## Deploy / release

- Deploy step: [CONFIRM: from the deploy plan; none supplied]
- Release gate (flag? canary? audience?): [CONFIRM: from the deploy plan; none supplied]
- Flag owner + removal date (if flagged): [CONFIRM: owner] · [CONFIRM: date]

## Review

- [ ] Self-reviewed first (small, reviewable diff)
- [ ] Tests cover the change
- [ ] No secrets, no real customer data
- [ ] `nit:` used for non-blocking comments

## Handoff
To: sde/deploy-plan-and-release, or tpm/release-readiness-check for the rollback · Carries: T-1, T-10, TC-9, TC-10, TC-11 · Open: [CONFIRM: that T-1 is the intended first PR]; [CONFIRM: read the code]; [CONFIRM: runtimes]; [CONFIRM: team]; [CONFIRM: flag name, and the step that turns it off]; [CONFIRM: next undo step, in order]; [CONFIRM: further undo steps]; [CONFIRM: flag name]; [CONFIRM: phasing and flag]; [CONFIRM: data, state and consumers affected]; [CONFIRM: effect on already-resized containers]; [CONFIRM: one-way or two-way door]; [CONFIRM: existing clients and runtimes]; [CONFIRM: framework or job; command]; [CONFIRM: expected output]; [CONFIRM: where]; [CONFIRM: response]; [CONFIRM: kubelet behavior]; [CONFIRM: environment]; [CONFIRM: T-n]; [CONFIRM: that no data moves in this PR]; [CONFIRM: whether the flag wiring ships in this PR or in the PR for T-10]; [CONFIRM: issue]; [CONFIRM: from the deploy plan]; [CONFIRM: owner]; [CONFIRM: date]

## Import target
GitHub — the Pull Request description.
