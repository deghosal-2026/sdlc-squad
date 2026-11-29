## What this changes

Kit 0.1.3 · Skill sde/pr-plan-and-rollback-notes · Schema pr-description@0.1.3

Proposed first PR: adds the feature flag that gates the in-place resize path, default off, so every later task in the design ships behind it and Rollback step 1 exists. Reason: T-1 has no dependency, and T-6 and T-8 depend on it. The design does not name a PR order or PR boundaries, so accept or change this choice. Serves: REQ-1 · T-1
Closes #[CONFIRM: issue]
Out of scope: every other design task. T-2 to T-5 and T-13 (CRI query, CRI contract change, conformance, runtime documentation), T-6 and T-7 (PodSpec validation and per-container setting), T-8 to T-12 and T-15 (kubelet flow, Pod status, failure paths, observability, version skew) and T-14 (rollback rehearsal) each go in their own PR. The flag-on half of T-1's DoD ("the same change is accepted") needs the validation change in T-6, so it is shown in the T-6 PR, not here. Flag code location and platform: [CONFIRM: read the code], [CONFIRM: flag platform and flag name].

## Implementation checklist (merge order)

- [ ] No migration: this PR moves no data (see Migration / backfill order)
- [ ] T-1 code with its tests: the feature flag that gates the resize path; with the flag off a CPU change on a running container is refused as today
- [ ] T-1 flag wiring: [CONFIRM: flag platform and flag name], default off

## Verification

| TC-n | Command | Expected output | Where (local / CI / staging) |
|---|---|---|---|
| TC-6 | [CONFIRM: unit framework or job] | Refused as today; no resize attempted (test plan TC-6; no output was pasted) | [CONFIRM: local / CI] |

Not run: no command output was supplied, so nothing here is shown as passing. TC-1 (flag on, change accepted) cannot pass until T-6 lands; TC-39 and TC-48 belong to T-14 and T-8 and are not part of this PR.

## Migration / backfill order

No data movement.

## Rollback

- Rollback step: 1. Turn the resize path off with its feature flag, [CONFIRM: flag platform and flag name]. New resize requests are refused as today. Both flag states are verified before rollout (T-14).
- Rollback step: 2. Resizes already "in progress" are reported "not possible" with reason `feature off` so actors stop waiting (FM-9).
- Rollback step: 3. Containers keep the resource values already applied; setting them back is a normal resize by the actor, or Pod recreation as today.
- Rollback step: 4. Revert the deployed change only if step 1 is not enough: [CONFIRM: undo mechanics].
- What rollback does **not** undo: Proposed, to confirm: resource values already applied to running containers; per-container settings already written to Pods (reading is flag-gated, the stored values stay); any consumer that cached the old values: [CONFIRM: consumers].
- Blast radius if this is wrong (one-way or two-way door): [CONFIRM: one-way or two-way door]. The design states no door type. Note that the design's Rollback is Proposed, not decided, and its steps 2 and 3 describe behavior from later tasks (T-8, T-9); with only T-1 merged there are no in-progress resizes and no applied values.

## Deploy / release

- Deploy step: [CONFIRM: deploy step, no deploy plan supplied]
- Release gate (flag? canary? audience?): flag [CONFIRM: flag platform and flag name], default off; canary and audience [CONFIRM: from the deploy plan]
- Flag owner + removal date (if flagged): [CONFIRM: owner], [CONFIRM: date]

## Review

- [ ] Self-reviewed first (small, reviewable diff)
- [ ] Tests cover the change
- [ ] No secrets, no real customer data
- [ ] `nit:` used for non-blocking comments

## Handoff
To: sde/deploy-plan-and-release, or tpm/release-readiness-check for the rollback · Carries: T-1, TC-6 · Open: [CONFIRM: issue]; [CONFIRM: read the code]; [CONFIRM: flag platform and flag name]; [CONFIRM: unit framework or job]; [CONFIRM: local / CI]; [CONFIRM: undo mechanics]; [CONFIRM: consumers]; [CONFIRM: one-way or two-way door]; [CONFIRM: deploy step, no deploy plan supplied]; [CONFIRM: from the deploy plan]; [CONFIRM: owner]; [CONFIRM: date]

## Import target
GitHub — the Pull Request description.
