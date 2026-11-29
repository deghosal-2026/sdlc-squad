Before the plan: three questions. I have drafted without the answers, so every gap below is marked `[CONFIRM]`.

1. Can you paste the TPM go/no-go checklist with its blocking rows? No checklist was supplied, so the gates below cannot name its rows.
2. What is the deploy window before the 2026-12-21 freeze, and who approves each promote step?
3. Which dashboards and alerts exist today, can the flag platform act automatically, and does the team have ramp, bake and threshold values beyond M-3's?

Reminder: redact any customer personal data before pasting logs or dashboards into a chat. Nothing in this paste needed redaction.

---

# Deploy & release plan — order-status self-service

## Deploy / release split

| Change | Deploys dark? | Released by |
|---|---|---|
| PR 1: migration `migrations/0431_add_state.py` (reversible, as supplied) | yes. Schema change only, nothing user-visible | not flag-gated. It takes effect at deploy and is reversed manually (§Rollback step 2) |
| PR 2: read path `GET /status/{order_ref}`, `get_status`, with its tests | yes. Unreachable while the flag is off (TC-6: `get_status` not called) | `order_status_self_serve` |
| PR 3: flag wiring, default off | yes. Ships with the flag off | `order_status_self_serve` |

Deploy order is the PR order given: 1, then 2, then 3. The release is the flag flip alone; no deploy happens during the ramp.

## Window and gates

- Deploy window: `[CONFIRM: deploy window]`. It must close before the change freeze starts on 2026-12-21. MS-3 Launch is "before the change freeze" (as supplied); MS-3 date `[CONFIRM: MS-3 date from the program roadmap]`.
- TPM go/no-go blocking rows that must be green before each stage: `[CONFIRM: blocking rows from the TPM go/no-go checklist]`. Not supplied.
- Dependency state, from the program paste. I list these as facts for the checklist; I do not judge them.
  - DEP-2 Email template slot · Notifications · blocks MS-3 · status **not-started**. MS-3 is the launch this plan ramps. Whether DEP-2 blocks the flag flip or only the email part of the launch: `[CONFIRM: TPM]`.
  - DEP-1 Status events · Checkout · blocks MS-2. FM-3 (status events missing or late) depends on it. DEP-1 status `[CONFIRM: DEP-1 status]`.

| Stage | Must be green before it starts |
|---|---|
| Deploy (PRs 1 to 3, flag off) | `[CONFIRM: go/no-go blocking rows]` · pre-deploy gates below pass |
| Canary | `[CONFIRM: go/no-go blocking rows]` · DEP-2 decision above `[CONFIRM]` |
| Full | canary promote criteria held · `[CONFIRM: go/no-go blocking rows]` |

## Pre-deploy gates

Migrations, in the design's order:

1. `migrations/0431_add_state.py`. Verification: TC-7 (apply, then reverse) passes in `[CONFIRM: pre-production environment]`; after the production apply, the migration log shows a full apply (FM-5 detection). Reversible: yes, as supplied. Rehearsed by TC-7.

Smoke checks:

| ID | Smoke check | Expected | Verification |
|---|---|---|---|
| TC-7 | smoke: migration 0431 applies and reverses cleanly | apply, then reverse, both succeed (as supplied) | `[CONFIRM: automated or manual, which environment]` |
| TC-6 | smoke: flag off keeps the read path dark | `[CONFIRM: flag-off behavior]`; `get_status` not called | `[CONFIRM: verification]`, run after deploy with the flag off |
| TC-8 | smoke: unauthenticated response leaks no extra fields | response keys are exactly `state`, `eta` | `[CONFIRM: verification]`, run with the flag on for `[CONFIRM: test cohort or environment]` |
| TC-10 | smoke: guest can see order status from a status link | flag on: status shown without login, no personal data | `[CONFIRM: verification]`, flag on for `[CONFIRM: test cohort or environment]` |
| TC-11 | smoke: unrecognised ref returns no personal data | flag on: no personal data | `[CONFIRM: verification]`, flag on for `[CONFIRM: test cohort or environment]` |

TC-6 gives the flag-off evidence and TC-8, TC-10 and TC-11 give the flag-on evidence. Both states must pass before the canary.

## Rollout ladder

| Stage | Audience % / cohort | Bake | Promote criteria | Approver |
|---|---|---|---|---|
| Deploy | 0% (flag off) | `[CONFIRM: bake]` | migration log shows a full 0431 apply; route error rate ≤ `[CONFIRM: threshold]`; TC-6 passes | `[CONFIRM: approver]` |
| Canary | `[CONFIRM: audience % or cohort]` | `[CONFIRM: bake, matched to the slowest signal, likely newest-event age per order (FM-3)]` | M-3 = 0 through the bake (threshold 0, from Rina Shah); response-field check log shows no field other than `state`, `eta`; unrecognised-ref rate ≤ `[CONFIRM: threshold]`; newest-event age per order ≤ `[CONFIRM: threshold]`; route error rate ≤ `[CONFIRM: threshold]` | `[CONFIRM: approver]` |
| `[CONFIRM: intermediate stages, if any]` | `[CONFIRM: audience %]` | `[CONFIRM: bake]` | canary criteria held | `[CONFIRM: approver]` |
| Full | 100% | — | canary criteria held; M-3 = 0 | `[CONFIRM: approver]` |

## Rollback triggers

| Metric | FM-n | Threshold | Action | Automatic? | Executor |
|---|---|---|---|---|---|
| M-3 personal data shown without authentication (measured from `[CONFIRM: M-3 data source]`) | FM-2 | > 0 (threshold 0, from Rina Shah) | flag `order_status_self_serve` to 0% | `[CONFIRM: flag platform can act]`. Automatic preferred | on-call, `[CONFIRM: name]` |
| response-field check log: a field other than `state`, `eta` in an unauthenticated response | FM-2 | any occurrence (follows from M-3 threshold 0) | flag to 0% | `[CONFIRM: flag platform can act]` | on-call, `[CONFIRM: name]` |
| unrecognised-ref rate | FM-1 | `[CONFIRM: threshold]` | flag to 0% | `[CONFIRM: flag platform can act]` | on-call, `[CONFIRM: name]` |
| newest-event age per order | FM-3 | `[CONFIRM: threshold]` | `[CONFIRM: flag to 0% or hold promotion]` | `[CONFIRM: flag platform can act]` | on-call, `[CONFIRM: name]` |
| migration log / route error rate | FM-5 | migration fails or applies partially; route error rate `[CONFIRM: threshold]` | stop the rollout and keep the flag at 0%; then deploy rollback (manual, below) | no. The deploy ran a migration, so it is never auto-reversed | on-call, `[CONFIRM: name]` |

No SLO doc was supplied, so no trigger cites an `SLO-n` burn-rate alert. The only threshold set here is M-3's. Every other one stays `[CONFIRM]`.

Deploy rollback is manual. Copied from the design's §Rollback, run in this order:

1. Flag `order_status_self_serve` off.
2. Reverse migration 0431.
3. Purge the status cache (`[CONFIRM: cache name]`).

It does **not** undo status emails already sent.

## Flag ledger

| Flag | Owner | Removal date | Both states tested (evidence) |
|---|---|---|---|
| `order_status_self_serve` | `[CONFIRM: owner]` | `[CONFIRM: removal date]` | off: TC-6 · on: TC-8, TC-10, TC-11 |

Debt: no removal date was supplied. Until it has an owner and a removal date, the flag is unplanned debt.

## Comms

| Who | Channel | Stage | Sender |
|---|---|---|---|
| `[CONFIRM: who]` | `[CONFIRM: channel]` | Deploy (flag off) | `[CONFIRM: sender]` |
| `[CONFIRM: who]` | `[CONFIRM: channel]` | Canary start, and each promote | `[CONFIRM: sender]` |
| `[CONFIRM: who]` (Rina Shah set the M-3 threshold; whether she is told on an M-3 trigger: `[CONFIRM]`) | `[CONFIRM: channel]` | any rollback trigger fires | on-call, `[CONFIRM: name]` |
| `[CONFIRM: who]` | `[CONFIRM: channel]` | Full (100%) | `[CONFIRM: sender]` |

## On-call runbook order

For whoever is paged at 2am. It does not need the author. Runbook entry: `[CONFIRM: RB-n from the runbook]`.

1. Check M-3 and the response-field check log (FM-2). If either is above 0, set flag `order_status_self_serve` to 0% at once · link `[CONFIRM: dashboard or log link]` · executor: on-call, `[CONFIRM: name]`.
2. Check the unrecognised-ref rate (FM-1) against `[CONFIRM: threshold]`. If it is over, set the flag to 0% · link `[CONFIRM: dashboard link]` · executor: on-call.
3. Check the route error rate and the migration log (FM-5). If 0431 failed or applied partially, keep the flag at 0% and escalate to `[CONFIRM: escalation path]` for the manual deploy rollback · link `[CONFIRM: dashboard or log link]` · executor: on-call.
4. Check newest-event age per order (FM-3, DEP-1 status events) against `[CONFIRM: threshold]`. Take the action from the triggers table · link `[CONFIRM: dashboard link]` · executor: on-call.
5. If you rolled back: confirm the flag reads 0%, then run TC-6 (flag off, `get_status` not called) · link `[CONFIRM: flag platform link]` · executor: on-call.
6. Manual deploy rollback, only on escalation: §Rollback steps 2 (reverse 0431) and 3 (purge the status cache, `[CONFIRM: cache name]`). Status emails already sent are not undone · executor: `[CONFIRM: who runs a migration reversal]`.

## Post-promote checks

- At 100%: M-3 = 0; the response-field check log shows only `state`, `eta`; TC-8, TC-10 and TC-11 re-run and pass; unrecognised-ref rate, newest-event age and route error rate are within `[CONFIRM: thresholds]`.
- Flag-removal reminder: remove `order_status_self_serve` by `[CONFIRM: removal date]`, owner `[CONFIRM: owner]`.

Read-back. Each stage has criteria, but most values are `[CONFIRM]`. No stage has an approver yet. Each trigger has an executor seat, but no names. The migrating deploy is never auto-reversed. The one threshold set here is M-3's (0, Rina Shah). The flag still lacks an owner and a removal date. Not verified: the M-3 data source, the flag-off behavior in TC-6, the cache name, and whether the flag platform can act automatically.

## Import target

GitHub — the release issue.
Also: the On-call runbook order section pastes into the Confluence runbook page.
