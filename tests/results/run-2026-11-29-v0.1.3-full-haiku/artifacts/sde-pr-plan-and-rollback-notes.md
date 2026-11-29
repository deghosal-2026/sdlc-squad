## What this changes

Kit 0.1.3 · Skill sde/pr-plan-and-rollback-notes · Schema pr-description@0.1.3

PR 2 of 3: read path for `GET /status/{order_ref}` returning `{state, eta}` only, with the archived message for archived orders, and its tests. Serves: REQ-1, REQ-2 · T-2, T-3, T-4 (US-1, US-2, US-3)
Closes #[CONFIRM: issue]
Out of scope: T-1 migration 0431 (PR 1, merged before this PR); T-5 flag wiring `order_status_self_serve`, default off (PR 3).

## Implementation checklist (merge order)

- [ ] [T-2] code with its tests: route `GET /status/{order_ref}` in `services/checkout/status/router.py`; `get_status` in `services/checkout/status/handler.py` returns `{state, eta}` only
- [ ] [T-3] code with its tests: archived message for EC-1 in `get_status`
- [ ] [T-4] code: emit the status-read event from `get_status` [CONFIRM: T-4 tests]

Prerequisite, not in this PR: [T-1] migration `migrations/0431_add_state.py` (reversible), merged in PR 1.

## Verification

| TC-n | Command | Expected output | Where (local / CI / staging) |
|---|---|---|---|
| TC-1 | [CONFIRM: runnable command] | [CONFIRM: expected output]. Test plan: known order returns `{state, eta}`, no other field | [CONFIRM: local / CI] |
| TC-2 | [CONFIRM: runnable command] | [CONFIRM: expected output]. Test plan: unrecognised `order_ref` returns no order data | [CONFIRM: local / CI] |
| TC-3 | [CONFIRM: runnable command] | [CONFIRM: expected output]. Test plan: archived order returns archived message, no `state` | [CONFIRM: local / CI] |
| TC-4 | [CONFIRM: runnable command] | [CONFIRM: expected output]. Test plan: order inside the window returns `{state, eta}`, not the archived message | [CONFIRM: local / CI] |
| TC-5 | [CONFIRM: runnable command] | [CONFIRM: expected output]. Test plan: route calls `get_status` without login; response `{state, eta}` | [CONFIRM: local / CI / staging] |
| TC-8 | [CONFIRM: runnable command] | [CONFIRM: expected output]. Test plan: unauthenticated response keys are exactly `state`, `eta` | CI (per test plan) |
| TC-9 | [CONFIRM: runnable command] | [CONFIRM: expected output]. Test plan: a response with an extra field fails the check | CI (per test plan) |

No test commands or output were pasted, so no row is verified.

## Migration / backfill order

No data movement in this PR. Migration 0431 runs in PR 1, before this PR [CONFIRM: verification per step from the design].

## Rollback

- Rollback step: 1. Flag `order_status_self_serve` off. 2. Reverse migration 0431. 3. Purge the status cache (`[CONFIRM: cache name]`).
- What rollback does **not** undo: status emails already sent.
- Blast radius if this is wrong (one-way or two-way door): [CONFIRM: from the design]

## Deploy / release

- Deploy step: [CONFIRM: from the deploy plan; not run]
- Release gate (flag? canary? audience?): [CONFIRM: from the deploy plan]
- Flag owner + removal date (if flagged): [CONFIRM: owner] · [CONFIRM: removal date]

## Review

- [ ] Self-reviewed first (small, reviewable diff)
- [ ] Tests cover the change
- [ ] No secrets, no real customer data
- [ ] `nit:` used for non-blocking comments

## Handoff
To: sde/deploy-plan-and-release · Carries: T-2, T-3, T-4 / TC-1, TC-2, TC-3, TC-4, TC-5, TC-8, TC-9 · Open: (1) [CONFIRM: rollback step 1 turns off flag `order_status_self_serve`, which T-5 in PR 3 wires; until PR 3 lands this PR has no flag, so confirm the rollback order for PR 2 alone] (2) [CONFIRM: runnable commands and expected output for TC-1 to TC-5, TC-8, TC-9] (3) [CONFIRM: cache name] (4) [CONFIRM: blast radius] (5) [CONFIRM: issue number] (6) [CONFIRM: deploy step, release gate, flag owner, removal date]

## Import target

GitHub — the Pull Request description.
