## What this changes

Kit 0.1.3 · Skill sde/pr-plan-and-rollback-notes · Schema pr-description@0.1.3

Adds the read path `GET /status/{order_ref}` (route in `services/checkout/status/router.py`, handler `get_status` in `services/checkout/status/handler.py`), which returns only `{state, eta}`, with its tests. Serves: REQ-1 · REQ-2 · T-2
Closes #[CONFIRM: issue]
Out of scope: migration 0431 (T-1, PR 1, merged before this PR); flag wiring `order_status_self_serve` (T-5, PR 3); [CONFIRM: T-3 archived message and T-4 status-read event are assigned to PR 2 in the design but are not in this PR's merge order. In this PR or out?]

## Implementation checklist (merge order)

- [ ] [T-2] code with its tests: `GET /status/{order_ref}` route and `get_status` handler, response `{state, eta}` only

## Verification

No commands or outputs were pasted, so no row is verified yet.

| TC-n | Command | Expected output | Where (local / CI / staging) |
|---|---|---|---|
| TC-1 | [CONFIRM: command] | [CONFIRM: expected output]. Test-plan row: known order → `{state, eta}`, no other field | [CONFIRM: where] |
| TC-2 | [CONFIRM: command] | [CONFIRM: expected output]. Test-plan row: unrecognised `order_ref` → no order data | [CONFIRM: where] |
| TC-3 | [CONFIRM: command] | [CONFIRM: expected output]. Test-plan row: archived order → archived message, no `state` | [CONFIRM: where] |
| TC-4 | [CONFIRM: command] | [CONFIRM: expected output]. Test-plan row: order inside the window → `{state, eta}`, not the archived message | [CONFIRM: where] |
| TC-5 | [CONFIRM: command] | [CONFIRM: expected output]. Test-plan row: route calls `get_status` without login; response `{state, eta}` | [CONFIRM: where] |
| TC-8 | [CONFIRM: command] | [CONFIRM: expected output]. Test-plan row: unauthenticated response keys are exactly `state`, `eta` | CI |
| TC-9 | [CONFIRM: command] | [CONFIRM: expected output]. Test-plan row: a response with an extra field fails the check | CI |

## Migration / backfill order

Migration 0431 (`migrations/0431_add_state.py`, reversible per the design's T-1) merges in PR 1, before this PR. [CONFIRM: verification per step and whether data moves in this PR, from the design]

## Rollback

- Rollback step: 1) Flag `order_status_self_serve` off. 2) Reverse migration 0431. 3) Purge the status cache (`[CONFIRM: cache name]`).
- [CONFIRM: step 1 needs flag `order_status_self_serve`, which is wired in PR 3 (T-5). The design does not say how step 1 applies after PR 2 alone.]
- What rollback does **not** undo: status emails already sent.
- Blast radius if this is wrong (one-way or two-way door): [CONFIRM: from the design]

## Deploy / release

- Deploy step: [CONFIRM: from the deploy plan. Not supplied and not run.]
- Release gate (flag? canary? audience?): [CONFIRM: from the deploy plan]
- Flag owner + removal date (if flagged): not flagged in this PR; `order_status_self_serve` is wired in PR 3. [CONFIRM: owner] · [CONFIRM: date]

## Review

- [ ] Self-reviewed first (small, reviewable diff)
- [ ] Tests cover the change
- [ ] No secrets, no real customer data
- [ ] `nit:` used for non-blocking comments

## Handoff
To: tpm/release-readiness-check for the rollback · Carries: T-2 / TC-1, TC-2, TC-3, TC-4, TC-5, TC-8, TC-9 · Open: [CONFIRM: T-3 and T-4 in or out of this PR]; [CONFIRM: cache name]; [CONFIRM: issue]; [CONFIRM: command] and [CONFIRM: expected output] for TC-1 to TC-5, TC-8, TC-9; [CONFIRM: where] for TC-1 to TC-5; [CONFIRM: from the design] migration verification, data movement and blast radius; [CONFIRM: from the deploy plan] deploy step and release gate; [CONFIRM: owner]; [CONFIRM: date]

## Import target

GitHub — the Pull Request description.
