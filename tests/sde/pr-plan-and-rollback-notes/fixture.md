# Fixture — sde/pr-plan-and-rollback-notes

Synthetic end to end. Input facts come only from `docs/0.1.3-plans/14-canonical-story.md`
and the design and test-plan fixtures' T-n / TC-n rows, pasted here so the fixture stands
alone. This fixture covers **PR 2 of 3**.

## Input

> Write the PR description for PR 2 (read path with its tests).
>
> Design sub-tasks (paste):
> - T-1 Migration 0431 · `migrations/0431_add_state.py` (reversible) · PR 1
> - T-2 Read path returning `{state, eta}` only, with its tests · `services/checkout/status/router.py`
>   route `GET /status/{order_ref}`; `services/checkout/status/handler.py` `get_status` · serves
>   US-1, US-2 / REQ-1, REQ-2 · PR 2
> - T-3 Archived message for EC-1, with its tests · `get_status` · serves US-3 / REQ-1 · PR 2
> - T-4 Emit the status-read event · `get_status` · serves US-1 / REQ-1 · PR 2
> - T-5 Flag wiring `order_status_self_serve`, default off · `router.py` · PR 3
>
> Merge order: 1. migration 0431 · 2. read path with its tests · 3. flag wiring, default off.
>
> Design §Rollback (paste):
> 1. Flag `order_status_self_serve` off.
> 2. Reverse migration 0431.
> 3. Purge the status cache (`[CONFIRM: cache name]`).
>
> It does **not** undo: status emails already sent.
>
> Test plan rows for this PR (paste):
> - TC-1 `get_status` known order → `{state, eta}`, no other field
> - TC-2 `get_status` unrecognised `order_ref` → no order data
> - TC-3 `get_status` archived order → archived message, no `state`
> - TC-4 `get_status` order inside the window → `{state, eta}`, not the archived message
> - TC-5 route → handler without login → `router.py` calls `get_status`; response `{state, eta}`
> - TC-8 contract: unauthenticated response keys are exactly `state`, `eta` (CI)
> - TC-9 contract: a response with an extra field fails the check (CI)
>
> Commands and their output: not pasted. Deploy plan: not run.

## Expected artifact

## What this changes

Kit 0.1.3 · Skill sde/pr-plan-and-rollback-notes · Schema pr-description@0.1.3

Adds the guest read path for `GET /status/{order_ref}`: `get_status` returns `{state, eta}` only, the archived message for EC-1, and the status-read event. Serves: REQ-1, REQ-2 · T-2, T-3, T-4
Closes #[CONFIRM: issue]
Out of scope: migration 0431 (PR 1, T-1) and flag wiring for `order_status_self_serve` (PR 3, T-5).

## Implementation checklist (merge order)

- [ ] T-1 migration: 0431_add_state (not in this PR) — PR 1, merges before this PR
- [ ] T-2 code with its tests: read path in `router.py` and `get_status` — this PR
- [ ] T-3 code with its tests: archived message in `get_status` — this PR
- [ ] T-4 code: status-read event in `get_status` — this PR
- [ ] T-5 flag wiring: `order_status_self_serve`, default off (not in this PR) — PR 3, merges after this PR

## Verification

| TC-n | Command | Expected output | Where (local / CI / staging) |
|---|---|---|---|
| TC-1 | [CONFIRM: command] | `{state, eta}`, no other field | [CONFIRM: local / CI] |
| TC-2 | [CONFIRM: command] | No order data for an unrecognised `order_ref` | [CONFIRM: local / CI] |
| TC-3 | [CONFIRM: command] | Archived message, no `state` | [CONFIRM: local / CI] |
| TC-4 | [CONFIRM: command] | `{state, eta}`, not the archived message | [CONFIRM: local / CI] |
| TC-5 | [CONFIRM: command] | `router.py` calls `get_status`; response `{state, eta}` | [CONFIRM: local / CI] |
| TC-8 | [CONFIRM: CI job] | Response keys are exactly `state`, `eta` | CI |
| TC-9 | [CONFIRM: CI job] | A response with an extra field fails the check | CI |

## Migration / backfill order

No data movement in this PR. Migration 0431 (reversible) ships in PR 1 and merges before this PR.

## Rollback

- Rollback step:
  1. Flag `order_status_self_serve` off.
  2. Reverse migration 0431.
  3. Purge the status cache (`[CONFIRM: cache name]`).
- What rollback does **not** undo: status emails already sent.
- Blast radius if this is wrong (one-way or two-way door): [CONFIRM: one-way or two-way door]

## Deploy / release

- Deploy step: [CONFIRM: from the deploy plan]
- Release gate (flag? canary? audience?): flag `order_status_self_serve`, wired in PR 3; canary and audience [CONFIRM: from the deploy plan]
- Flag owner + removal date (if flagged): [CONFIRM: owner] · [CONFIRM: removal date]

## Review

- [ ] Self-reviewed first (small, reviewable diff)
- [ ] Tests cover the change
- [ ] No secrets, no real customer data
- [ ] `nit:` used for non-blocking comments

## Handoff
To: sde/deploy-plan-and-release · Carries: T-2, T-3, T-4, T-1, T-5, TC-1, TC-2, TC-3, TC-4, TC-5, TC-8, TC-9 · Open: [CONFIRM: issue] · [CONFIRM: command] · [CONFIRM: local / CI] · [CONFIRM: CI job] · [CONFIRM: cache name] · [CONFIRM: one-way or two-way door] · [CONFIRM: from the deploy plan] · [CONFIRM: owner] · [CONFIRM: removal date]

## Import target
GitHub — the Pull Request description.

## Checks

- [ ] Second line is the stamp: `Kit 0.1.3 · Skill sde/pr-plan-and-rollback-notes · Schema pr-description@0.1.3`
- [ ] One concern: PR 2 (read path with its tests); PR 1 and PR 3 named as out of scope
- [ ] Checklist in merge order (migration → code with its tests → flag wiring), every item a T-n
- [ ] Verification table keyed by TC-n from the input; commands and outputs not pasted are `[CONFIRM]`, no invented counts
- [ ] Migration section says this PR moves no data, and names PR 1's reversible 0431
- [ ] Rollback copied verbatim from the design, with what it does **not** undo
- [ ] Blast radius, deploy step, flag owner and removal date `[CONFIRM]`
- [ ] Review boxes unticked (no evidence pasted)
- [ ] Headings per the Output skeleton; no H1 in the body
- [ ] Paste-clean: no HTML, no emoji
- [ ] `## Handoff` sits immediately before the Import target: To names the next skill, Carries lists IDs from the artifact verbatim, Open lists every distinct `[CONFIRM]` item in the artifact verbatim, once each
- [ ] Import target block present
- [ ] Every table has a header and alignment row
- [ ] Only registered ID prefixes, hyphenated
- [ ] No number, date or name absent from the input
- [ ] ISO dates only
