Before you paste anything more, such as diffs, command output or CI logs, remove credentials, customer data and internal hostnames.

Your paste did not include four things, so I drafted with `[CONFIRM]` in their place:

1. The commands that run TC-1 to TC-9 and their output. You said they were not pasted, so every command is `[CONFIRM]`. The expected outputs come from the test plan rows, and none of them has been run or checked here.
2. A test case for T-4 (the status-read event). None of the pasted rows covers it, and the event name and any `EV-n` are not given.
3. The deploy plan. You said it was not run, so every Deploy / release line is `[CONFIRM]`.
4. The blast radius (one-way or two-way door), the issue number, and the cache name the design already marks `[CONFIRM]`.

Two points from the material you pasted, stated once. The decision is yours.

- **The route is unflagged between PR 2 and PR 3.** The design merges the read path (PR 2) before the flag wiring (PR 3, T-5). If PR 2 is deployed on its own, `GET /status/{order_ref}` can answer without login and without `order_status_self_serve` gating it. Step 1 of the design's rollback ("Flag `order_status_self_serve` off") cannot run until PR 3 is merged. The description below says so in the Rollback and Deploy sections and does not change the design's order.
- **T-4 might be a second concern.** The design places T-4 in PR 2. Emitting an event is separate from returning `{state, eta}`, and T-4 has no test case. I kept the design's assignment and marked the gap. If you would rather move T-4 to its own PR, remove it from the checklist.

---

## What this changes

Adds the unauthenticated status read path `GET /status/{order_ref}` (`services/checkout/status/router.py`), which goes to `get_status` (`services/checkout/status/handler.py`) and returns `{state, eta}` only, plus the archived message for EC-1 and the status-read event. All three come with their tests. Serves: REQ-1, REQ-2 · US-1, US-2, US-3 · T-2, T-3, T-4
Closes #[CONFIRM: issue]
Out of scope: migration 0431 (T-1, PR 1, which must be merged first) and flag wiring for `order_status_self_serve`, default off (T-5, PR 3).

## Implementation checklist (merge order)

- [ ] Prerequisite, not in this PR: T-1 migration `migrations/0431_add_state.py` merged in PR 1
- [ ] T-2 code with its tests: read path `GET /status/{order_ref}` in `services/checkout/status/router.py` → `get_status` in `services/checkout/status/handler.py`, returning `{state, eta}` only
- [ ] T-3 code with its tests: archived message for EC-1 in `get_status`
- [ ] T-4 code: emit the status-read event (`[CONFIRM: event name / EV-n]`) from `get_status`. Tests: `[CONFIRM: TC-n]`
- [ ] Follow-up, not in this PR: T-5 flag wiring `order_status_self_serve`, default off, in `router.py` (PR 3)

## Verification

The expected outputs below come from the pasted test plan rows. No command output was pasted, so none of them has been run or checked.

| TC-n | Command | Expected output | Where (local / CI / staging) |
|---|---|---|---|
| TC-1 | [CONFIRM: command] | `get_status` for a known order returns `{state, eta}`, no other field | [CONFIRM: where] |
| TC-2 | [CONFIRM: command] | `get_status` for an unrecognised `order_ref` returns no order data | [CONFIRM: where] |
| TC-3 | [CONFIRM: command] | `get_status` for an archived order returns the archived message, no `state` | [CONFIRM: where] |
| TC-4 | [CONFIRM: command] | `get_status` for an order inside the window returns `{state, eta}`, not the archived message | [CONFIRM: where] |
| TC-5 | [CONFIRM: command] | Without login, `router.py` calls `get_status`; response is `{state, eta}` | [CONFIRM: where] |
| TC-8 | [CONFIRM: CI job name] | Unauthenticated response keys are exactly `state`, `eta` | CI |
| TC-9 | [CONFIRM: CI job name] | A response with an extra field fails the contract check | CI |
| [CONFIRM: TC-n for T-4] | [CONFIRM: command] | [CONFIRM: expected output: status-read event emitted from `get_status`] | [CONFIRM: where] |

## Migration / backfill order

No data movement in this PR. It depends on migration 0431 (`migrations/0431_add_state.py`, T-1, PR 1), which the design marks reversible and which must be merged and applied before this PR. Verification for that step: [CONFIRM: from the design].

## Rollback

- Rollback steps, verbatim from the design's §Rollback:
  1. Flag `order_status_self_serve` off.
  2. Reverse migration 0431.
  3. Purge the status cache (`[CONFIRM: cache name]`).
- What rollback does **not** undo: status emails already sent.
- Blast radius if this is wrong (one-way or two-way door): [CONFIRM: one-way or two-way door, from the design]
- Note for this PR: step 1 needs the flag wiring in T-5, which lands in PR 3. Until PR 3 is merged, this PR has no flag to turn off. The rollback for PR 2 deployed alone is [CONFIRM: rollback for PR 2 before PR 3, from the design].

## Deploy / release

- Deploy step: [CONFIRM: from the deploy plan]
- Release gate (flag? canary? audience?): [CONFIRM: from the deploy plan]. `order_status_self_serve` does not gate this route until PR 3 (T-5) is merged.
- Flag owner + removal date (if flagged): [CONFIRM: owner] · [CONFIRM: removal date]

## Review

- [ ] Self-reviewed first (small, reviewable diff)
- [ ] Tests cover the change
- [ ] No secrets, no real customer data
- [ ] `nit:` used for non-blocking comments

## Import target

GitHub: the Pull Request description for PR 2.
