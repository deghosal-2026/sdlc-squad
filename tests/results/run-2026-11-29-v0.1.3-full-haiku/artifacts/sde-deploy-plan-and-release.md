# Deploy & release plan — order-status self-service
Kit 0.1.3 · Skill sde/deploy-plan-and-release · Schema none

## Deploy / release split

- PR 1, migration `migrations/0431_add_state.py` (reversible): deploys dark (schema only). Released by: none stated. [CONFIRM: confirm no flag is needed for the migration]
- PR 2, read path `GET /status/{order_ref}` and `get_status`, with tests: deploys the route code. Released by: [CONFIRM: whether the route is reachable before PR 3]. Flag-off behavior is [CONFIRM: flag-off behavior] (TC-6).
- PR 3, flag wiring, default off: released by `order_status_self_serve` (default off).

Ship order: PR 1, then PR 2, then PR 3.

## Window and gates

- Deploy window: [CONFIRM: deploy window]
- Change freeze from 2026-12-21 (input). Freeze end: [CONFIRM: freeze end date]. MS-3 Launch must land before the freeze.
- TPM go/no-go checklist, blocking rows green before each stage: [CONFIRM: TPM go/no-go blocking rows] (checklist not supplied).
- DEP-1 status events (Checkout) blocks MS-2. Status not supplied: [CONFIRM: DEP-1 status], and [CONFIRM: stage at which DEP-1 must be green].
- DEP-2 email template slot (Notifications) blocks MS-3. Status is not-started, so the MS-3 launch gate is not met until DEP-2 is done.

## Pre-deploy gates

Migrations in order:
1. `0431_add_state`: verification TC-7 (apply, then reverse). Reversible: yes (input). Design §Rollback step 2 reverses it.

| ID | Smoke check | Expected | Verification |
|---|---|---|---|
| TC-7 | migration 0431 apply, then reverse | [CONFIRM: expected result] | [CONFIRM: verification] |
| TC-6 | smoke: flag off, `get_status` not called | `get_status` not called; response is [CONFIRM: flag-off behavior] | [CONFIRM: verification] |
| TC-8 | smoke: unauthenticated response keys | exactly `state`, `eta` | [CONFIRM: verification] |
| TC-10 | smoke: guest opens a status link, flag on | status shown without login; no personal data | [CONFIRM: verification] |
| TC-11 | smoke: unrecognised ref, flag on | no personal data | [CONFIRM: verification] |

## Rollout ladder

| Stage | Audience % / cohort | Bake | Promote criteria | Approver |
|---|---|---|---|---|
| Dark deploy | 0% (flag off, default) | [CONFIRM: bake] | PRs 1–3 merged; TC-7 and TC-8 green; TC-6 green per [CONFIRM: flag-off behavior] | [CONFIRM: approver] |
| Canary | [CONFIRM: audience %] | [CONFIRM: bake, matched to the slowest signal that matters, FM-3 event age] | M-3 (personal data shown without authentication) = 0, threshold given by Rina Shah; TC-10 and TC-11 green; FM-1 unrecognised-ref rate and FM-3 event age within [CONFIRM: thresholds] | [CONFIRM: approver] |
| Full | 100% | — | canary criteria held through the canary bake | [CONFIRM: approver] |

## Rollback triggers

| Metric | FM-n | Threshold | Action | Automatic? | Executor |
|---|---|---|---|---|---|
| M-3 personal data shown without authentication | [CONFIRM: FM-n for M-3] (FM-2 is the nearest match; not stated) | 0 (given by Rina Shah) | `order_status_self_serve` to 0% | [CONFIRM: flag platform can act automatically] | [CONFIRM: on-call name] |
| Response-field check log | FM-2 | [CONFIRM: threshold] (failure is any field other than `state`, `eta`) | `order_status_self_serve` to 0% | [CONFIRM: flag platform can act automatically] | [CONFIRM: on-call name] |
| Unrecognised-ref rate | FM-1 | [CONFIRM: threshold] | `order_status_self_serve` to 0% | [CONFIRM: flag platform can act automatically] | [CONFIRM: on-call name] |
| Newest-event age per order | FM-3 | [CONFIRM: threshold] | `order_status_self_serve` to 0% | [CONFIRM: flag platform can act automatically] | [CONFIRM: on-call name] |
| Migration log and route error rate | FM-5 | migration fails or applies partially (FM-5); route error rate [CONFIRM: threshold] | `order_status_self_serve` to 0% | [CONFIRM: flag platform can act automatically] | [CONFIRM: on-call name] |

On a deploy that ran migration 0431, every trigger flips the flag to 0% and never auto-reverses the deploy. Deploy rollback is manual, per the design §Rollback: (1) flag `order_status_self_serve` off, (2) reverse migration 0431, (3) purge the status cache, [CONFIRM: cache name]. Rollback does not undo status emails already sent.

## Flag ledger

| Flag | Owner | Removal date | Both states tested (evidence) |
|---|---|---|---|
| order_status_self_serve | [CONFIRM: owner] | [CONFIRM: removal date] | [CONFIRM: evidence]. Candidate rows: TC-6 (flag off); TC-10 and TC-11 (flag on) |

Flag debt: no removal date is supplied, so this flag is recorded as debt until one is set.

## Comms

- Checkout (owner of DEP-1, status events): [CONFIRM: channel] · [CONFIRM: stage] · [CONFIRM: sender]
- Notifications (owner of DEP-2, email template slot): [CONFIRM: channel] · [CONFIRM: stage] · [CONFIRM: sender]
- On-call rotation: [CONFIRM: channel] · [CONFIRM: stage] · [CONFIRM: sender]

## On-call runbook order

1. Check the M-3 signal (personal data shown without authentication), threshold 0. Link: [CONFIRM: dashboard]. Executor: on-call, [CONFIRM: name].
2. Check the FM-2 response-field check log, the FM-1 unrecognised-ref rate, the FM-3 newest-event age per order, and the FM-5 migration log and route error rate. Links: [CONFIRM: dashboards and alerts]. Executor: on-call.
3. If any trigger fires, set `order_status_self_serve` to 0%. Link: [CONFIRM: flag platform]. Executor: [CONFIRM: who can flip the flag at 2am].
4. Deploy rollback only if needed, manual per the design §Rollback: reverse migration 0431, then purge the status cache, [CONFIRM: cache name]. Executor: [CONFIRM: named executor].

No RB-n runbook entry was supplied: [CONFIRM: RB-n from sre/write-runbook-and-handoff].

## Post-promote checks

- Unauthenticated responses carry exactly `state` and `eta` (TC-8), and M-3 stays at 0 through the full stage.
- FM-3 newest-event age and FM-1 unrecognised-ref rate stay within [CONFIRM: thresholds].
- Flag removal reminder: remove `order_status_self_serve` on [CONFIRM: removal date], owner [CONFIRM: owner].

## Handoff

To: tpm/release-readiness-check, sre/write-runbook-and-handoff · Carries: TC-6, TC-7, TC-8, TC-10, TC-11; FM-1, FM-2, FM-3, FM-5; M-3 (threshold 0); DEP-1, DEP-2 · Open: [CONFIRM: TPM go/no-go blocking rows]; [CONFIRM: deploy window]; [CONFIRM: freeze end date]; [CONFIRM: approver]; [CONFIRM: audience %]; [CONFIRM: bake]; [CONFIRM: thresholds for FM-1, FM-2, FM-3, FM-5 route error rate]; [CONFIRM: FM-n for M-3]; [CONFIRM: FM-4] (not supplied; numbering skips from FM-3 to FM-5); [CONFIRM: flag-off behavior] (TC-6); [CONFIRM: expected result] (TC-7); [CONFIRM: DEP-1 status]; [CONFIRM: DEP-2 status] (not-started, blocks MS-3); [CONFIRM: dashboards and alerts]; [CONFIRM: flag platform can act automatically]; [CONFIRM: on-call names]; [CONFIRM: comms channels and senders]; [CONFIRM: flag owner]; [CONFIRM: removal date]; [CONFIRM: cache name]; [CONFIRM: RB-n]; [CONFIRM: whether the route is reachable before PR 3]; [CONFIRM: whether the migration needs a flag]

## Import target

GitHub — the release issue.
Also: the runbook-order section pastes into the Confluence runbook page.
