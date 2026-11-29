# Deploy & release plan — order-status self-service

## Deploy / release split

| Change (PR order) | Deploy | Release |
|---|---|---|
| 1. Migration `migrations/0431_add_state.py` (reversible) | Ships in the deploy; applies pre-deploy | Not flag-gated; schema change is live once applied |
| 2. Read path `GET /status/{order_ref}`, `get_status`, with its tests | Deploys dark | Released by `order_status_self_serve` |
| 3. Flag wiring, default off | Deploys with `order_status_self_serve` off | Released by `order_status_self_serve` |

Deploy is not release: after PRs 1 to 3 deploy, no user sees the status page until `order_status_self_serve` is turned on.

## Window and gates

- Deploy window: `[CONFIRM: deploy window]`
- Freeze: change freeze from 2026-12-21. MS-3 Launch is before the change freeze.
- TPM go/no-go rows that must be green: `[CONFIRM: blocking rows from the TPM go/no-go checklist, per stage]` (checklist not supplied).
- Dependencies as given: DEP-1 Status events · Checkout · blocks MS-2. DEP-2 Email template slot · Notifications · blocks MS-3 · status not-started. Whether DEP-2 must be done before the canary stage is a go/no-go row: `[CONFIRM: DEP-2 gate per stage]`.

## Pre-deploy gates

Migrations in the design's order:

1. `migrations/0431_add_state.py` · verification: TC-7 (apply, then reverse) · reversible: yes (as given). Failure mode FM-5 (fails or applies partially), detected by the migration log and route error rate.

| ID | Smoke check | Expected | Verification |
|---|---|---|---|
| TC-7 | smoke: migration 0431 applies and reverses cleanly | apply, then reverse, succeeds | `[CONFIRM: verification]` |
| TC-6 | smoke: flag off keeps the read path dark | `[CONFIRM: flag-off behavior]`, `get_status` not called | `[CONFIRM: verification]` |
| TC-8 | smoke: unauthenticated response leaks no extra field | unauthenticated response keys are exactly `state`, `eta` | `[CONFIRM: verification]` |
| TC-10 | smoke: guest can open a status link (flag on, canary target) | status shown without login, no personal data | `[CONFIRM: verification]` |
| TC-11 | smoke: unrecognised ref shows no personal data (flag on, canary target) | no personal data | `[CONFIRM: verification]` |

## Rollout ladder

| Stage | Audience % / cohort | Bake | Promote criteria | Approver |
|---|---|---|---|---|
| Deploy dark | 0% (`order_status_self_serve` off) | `[CONFIRM: bake]` | TC-7 and TC-6 pass; migration log clean (FM-5); route error rate ≤ `[CONFIRM: threshold]` | `[CONFIRM: approver]` |
| Canary | `[CONFIRM: audience %]` | `[CONFIRM: bake, matched to the slowest signal: newest-event age per order (FM-3)]` | M-3 = 0 through the bake; TC-8, TC-10, TC-11 pass on the canary; unrecognised-ref rate ≤ `[CONFIRM: threshold]`; newest-event age per order ≤ `[CONFIRM: threshold]` | `[CONFIRM: approver]` |
| Full | 100% | `[CONFIRM: bake]` | canary criteria held | `[CONFIRM: approver]` |

## Rollback triggers

| Metric | FM-n | Threshold | Action | Automatic? | Executor |
|---|---|---|---|---|---|
| M-3 personal data shown without authentication | `[CONFIRM: FM-n]` | 0 (given by Rina Shah) | `order_status_self_serve` to 0% | `[CONFIRM: flag platform can act]` | on-call, `[CONFIRM: name]` |
| response-field check log | FM-2 | `[CONFIRM: threshold]` | `order_status_self_serve` to 0% | `[CONFIRM: flag platform can act]` | on-call, `[CONFIRM: name]` |
| unrecognised-ref rate | FM-1 | `[CONFIRM: threshold]` | `order_status_self_serve` to 0% | `[CONFIRM: flag platform can act]` | on-call, `[CONFIRM: name]` |
| newest-event age per order | FM-3 | `[CONFIRM: threshold]` | `order_status_self_serve` to 0% | `[CONFIRM: flag platform can act]` | on-call, `[CONFIRM: name]` |
| migration log, route error rate | FM-5 | `[CONFIRM: threshold]` | `order_status_self_serve` to 0% | `[CONFIRM: flag platform can act]` | on-call, `[CONFIRM: name]` |

This deploy runs migration 0431, so no trigger auto-reverses the deploy. Deploy rollback is manual, per the design's §Rollback:

1. Flag `order_status_self_serve` off.
2. Reverse migration 0431.
3. Purge the status cache (`[CONFIRM: cache name]`).

It does **not** undo: status emails already sent.

Executor for steps 2 and 3: `[CONFIRM: owner]`.

## Flag ledger

| Flag | Owner | Removal date | Both states tested (evidence) |
|---|---|---|---|
| `order_status_self_serve` | `[CONFIRM: owner]` | `[CONFIRM: removal date]` | off: TC-6 · on: TC-10, TC-11 |

Debt: `order_status_self_serve` has no removal date yet.

## Comms

| Who | Channel | Stage | Sender |
|---|---|---|---|
| Checkout (DEP-1 Status events) | `[CONFIRM: channel]` | `[CONFIRM: stage]` | `[CONFIRM: sender]` |
| Notifications (DEP-2 Email template slot) | `[CONFIRM: channel]` | `[CONFIRM: stage]` | `[CONFIRM: sender]` |
| `[CONFIRM: other parties to tell]` | `[CONFIRM: channel]` | `[CONFIRM: stage]` | `[CONFIRM: sender]` |

## On-call runbook order

Runbook entry: `[CONFIRM: RB-n from the runbook]`.

1. Check M-3 (personal data shown without authentication); any value above 0 → `order_status_self_serve` to 0% · link: `[CONFIRM: link]` · executor: on-call, `[CONFIRM: name]`
2. Check the response-field check log (FM-2) · link: `[CONFIRM: link]` · executor: on-call, `[CONFIRM: name]`
3. Check the unrecognised-ref rate (FM-1) · link: `[CONFIRM: link]` · executor: on-call, `[CONFIRM: name]`
4. Check newest-event age per order (FM-3, DEP-1 status events) · link: `[CONFIRM: link]` · executor: on-call, `[CONFIRM: name]`
5. Check the migration log and route error rate (FM-5) · link: `[CONFIRM: link]` · executor: on-call, `[CONFIRM: name]`
6. If any trigger trips: `order_status_self_serve` to 0% · link: `[CONFIRM: flag platform link]` · executor: on-call, `[CONFIRM: name]`
7. If the deploy itself must roll back: the design's §Rollback steps 2 and 3, manual · link: `[CONFIRM: link to the design's §Rollback]` · executor: `[CONFIRM: owner]`

## Post-promote checks

- At 100%: M-3 = 0; TC-8, TC-10 and TC-11 pass; unrecognised-ref rate, newest-event age per order and route error rate within `[CONFIRM: threshold]`.
- Flag-removal reminder: remove `order_status_self_serve` by `[CONFIRM: removal date]`, owner `[CONFIRM: owner]`.

## Import target

GitHub — the release issue.
Also: the runbook-order section pastes into the Confluence runbook page.
