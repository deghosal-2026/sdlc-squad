## What this changes

Kit 0.1.3 · Skill sde/pr-plan-and-rollback-notes · Schema pr-description@0.1.3

Feature flag that gates the in-place resize path for a running container's CPU and memory, default off, so a CPU or memory change stays refused as today. Serves: REQ-1 · T-1
Closes #[CONFIRM: issue]
Out of scope: the CRI query and the `UpdateContainerResources` change (T-2, T-4), runtime conformance (T-5), PodSpec validation and the per-container setting (T-6, T-7), the kubelet resize flow (T-3, T-8), Pod status reporting (T-9), failure paths, reconciliation and observability (T-10, T-11, T-12), CRI documentation (T-13), rollback rehearsal (T-14) and version-skew handling (T-15). The flag gates no code path until T-6 and T-8 land.
Proposed: T-1 is the first PR, because it has no dependency in the design and rollback step 1 names its flag. [CONFIRM: PR order from the user]

## Implementation checklist (merge order)

- [ ] [T-1] code with its tests: feature-flag check on the resize path, path [CONFIRM: read the code]
- [ ] [T-1] flag wiring: [CONFIRM: flag platform and flag name], default off

## Verification

| TC-n | Command | Expected output | Where (local / CI / staging) |
|---|---|---|---|
| TC-6 | [CONFIRM: TC-6 command, unit framework or job] | [CONFIRM: expected output]; TC-6 expected result: refused as today, no resize attempted | [CONFIRM: local / CI] |

TC-6 is the only case this PR can verify. The flag-on half of T-1's Definition of Done (the change is accepted with the flag on) needs T-6 and is verified by TC-1 in its own PR.

## Migration / backfill order

The design names no migration or backfill for T-1. [CONFIRM: migration or backfill for this PR]

## Rollback

- Rollback step: verbatim from the design's §Rollback, in order
  1. Turn the resize path off with its feature flag, [CONFIRM: flag platform and flag name]. New resize requests are refused as today. Both flag states are verified before rollout (T-14).
  2. Resizes already "in progress" are reported "not possible" with reason `feature off` so actors stop waiting (FM-9).
  3. Containers keep the resource values already applied; setting them back is a normal resize by the actor, or Pod recreation as today.
  4. Revert the deployed change only if step 1 is not enough: [CONFIRM: undo mechanics].
- What rollback does **not** undo: (Proposed, to confirm) resource values already applied to running containers; per-container settings already written to Pods (reading is flag-gated, the stored values stay); any consumer that cached the old values: [CONFIRM: consumers]
- Blast radius if this is wrong (one-way or two-way door): [CONFIRM: one-way or two-way door]

## Deploy / release

- Deploy step: [CONFIRM: from the deploy plan]
- Release gate (flag? canary? audience?): flag, default off; both flag states verified before rollout (T-14). Canary and audience: [CONFIRM: from the deploy plan]
- Flag owner + removal date (if flagged): [CONFIRM: owner], [CONFIRM: date]

## Review

- [ ] Self-reviewed first (small, reviewable diff)
- [ ] Tests cover the change
- [ ] No secrets, no real customer data
- [ ] `nit:` used for non-blocking comments

## Handoff
To: sde/deploy-plan-and-release (flag rollout and both flag states) · Carries: T-1, TC-6 · Open: [CONFIRM: PR order from the user]; [CONFIRM: read the code]; [CONFIRM: flag platform and flag name]; [CONFIRM: TC-6 command, unit framework or job]; [CONFIRM: expected output]; [CONFIRM: local / CI]; [CONFIRM: owner]; [CONFIRM: date]; [CONFIRM: undo mechanics]; [CONFIRM: one-way or two-way door]; [CONFIRM: consumers]; [CONFIRM: issue]; [CONFIRM: migration or backfill for this PR]; [CONFIRM: from the deploy plan]

## Import target

GitHub — the Pull Request description.
