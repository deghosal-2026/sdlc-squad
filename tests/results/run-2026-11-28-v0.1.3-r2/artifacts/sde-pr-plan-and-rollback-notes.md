## What this changes

Read path for order status without login: `GET /status/{order_ref}` in `services/checkout/status/router.py` calls `get_status` in `services/checkout/status/handler.py`, which returns `{state, eta}` only, the archived message for EC-1, and the status-read event. Serves: REQ-1, REQ-2 · T-2, T-3, T-4
Closes #[CONFIRM: issue]
Out of scope: T-1 migration 0431 (PR 1, merges before this PR); T-5 flag wiring `order_status_self_serve`, default off (PR 3, merges after this PR).

## Implementation checklist (merge order)

- [ ] T-1 migration: `migrations/0431_add_state.py` (reversible). Ships in PR 1; must be merged before this PR.
- [ ] T-2 code with its tests: read path returning `{state, eta}` only; `router.py` route `GET /status/{order_ref}`, `handler.py` `get_status`
- [ ] T-3 code with its tests: archived message for EC-1 in `get_status`
- [ ] T-4 code: emit the status-read event from `get_status` (tests: [CONFIRM: TC-n for T-4])
- [ ] T-5 flag wiring: `order_status_self_serve`, default off. Ships in PR 3; not in this PR.

## Verification

Commands and their output were not pasted. Expected outputs below are the test plan's expected results; none has been observed on this change.

| TC-n | Command | Expected output | Where (local / CI / staging) |
|---|---|---|---|
| TC-1 | [CONFIRM: command] | `get_status` known order → `{state, eta}`, no other field | [CONFIRM: where] |
| TC-2 | [CONFIRM: command] | `get_status` unrecognised `order_ref` → no order data | [CONFIRM: where] |
| TC-3 | [CONFIRM: command] | `get_status` archived order → archived message, no `state` | [CONFIRM: where] |
| TC-4 | [CONFIRM: command] | `get_status` order inside the window → `{state, eta}`, not the archived message | [CONFIRM: where] |
| TC-5 | [CONFIRM: command] | route → handler without login: `router.py` calls `get_status`; response `{state, eta}` | [CONFIRM: where] |
| TC-8 | [CONFIRM: CI job name] | contract: unauthenticated response keys are exactly `state`, `eta` | CI |
| TC-9 | [CONFIRM: CI job name] | contract: a response with an extra field fails the check | CI |
| [CONFIRM: TC-n for T-4] | [CONFIRM: command] | [CONFIRM: expected output for the status-read event] | [CONFIRM: where] |

## Migration / backfill order

No data movement in this PR. Migration 0431 (`migrations/0431_add_state.py`, T-1, reversible per the design) ships in PR 1 and is merged before this PR. Verification per step: [CONFIRM: from the design].

## Rollback

- Rollback step:
  1. Flag `order_status_self_serve` off.
  2. Reverse migration 0431.
  3. Purge the status cache (`[CONFIRM: cache name]`).
- What rollback does **not** undo: status emails already sent.
- Blast radius if this is wrong (one-way or two-way door): [CONFIRM: one-way or two-way door, from the design]
- [CONFIRM: rollback for this PR while T-5 (PR 3) is unmerged: step 1 needs the flag wiring, which this PR does not contain]

## Deploy / release

- Deploy step: [CONFIRM: from the deploy plan; not run]
- Release gate (flag? canary? audience?): [CONFIRM: from the deploy plan; also whether `GET /status/{order_ref}` is reachable without login between this PR's merge and PR 3's flag wiring]
- Flag owner + removal date (if flagged): `order_status_self_serve` · owner [CONFIRM: owner] · removal [CONFIRM: date]

## Review

- [ ] Self-reviewed first (small, reviewable diff)
- [ ] Tests cover the change
- [ ] No secrets, no real customer data
- [ ] `nit:` used for non-blocking comments

## Import target

GitHub — the Pull Request description.
