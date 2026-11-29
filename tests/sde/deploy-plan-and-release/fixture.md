# Fixture — sde/deploy-plan-and-release

Synthetic end to end. Input facts come only from `docs/0.1.3-plans/14-canonical-story.md`
and the design and test-plan fixtures' FM-n / TC-n rows, pasted here so the fixture stands
alone.

## Input

> Release: order-status self-service. Flag `order_status_self_serve`, default off.
>
> Change, three PRs in order: 1. migration `migrations/0431_add_state.py` (reversible) ·
> 2. read path (`GET /status/{order_ref}`, `get_status`) with its tests · 3. flag wiring,
> default off.
>
> Design §Rollback (paste):
> 1. Flag `order_status_self_serve` off.
> 2. Reverse migration 0431.
> 3. Purge the status cache (`[CONFIRM: cache name]`).
>
> It does **not** undo: status emails already sent.
>
> Design failure modes (paste): FM-1 request for an `order_ref` the requester was not sent ·
> detection: unrecognised-ref rate. FM-2 unauthenticated response carries a field other than `state`, `eta` · detection:
> response-field check log. FM-3 DEP-1 status events missing or late · detection:
> newest-event age per order. FM-5 migration 0431 fails or applies partially · detection:
> migration log, route error rate.
>
> Test plan rows (paste): TC-6 flag off → [CONFIRM: flag-off behavior], `get_status` not called · TC-7 migration 0431 apply, then
> reverse · TC-8 unauthenticated response keys are exactly `state`, `eta` · TC-10 guest opens
> a status link, flag on → status shown without login, no personal data · TC-11 unrecognised
> ref, flag on → no personal data.
>
> Program: MS-3 Launch, before the change freeze. Change freeze from 2026-12-21. DEP-1 Status
> events · Checkout · blocks MS-2. DEP-2 Email template slot · Notifications · blocks MS-3 ·
> status not-started.
>
> Launch guardrail: M-3 (personal data shown without authentication). Threshold 0, given by
> Rina Shah.
>
> Not supplied: TPM go/no-go checklist, deploy window, approvers, ramp percentages, bake
> times, thresholds other than M-3's, dashboards, flag-platform automation, on-call names,
> comms channels, flag owner, removal date.

## Expected artifact

# Deploy & release plan — order-status self-service

Kit 0.1.3 · Skill sde/deploy-plan-and-release · Schema none

## Deploy / release split
- PR 1, migration 0431: deploys first; not user-visible.
- PR 2, read path: deploys dark — [CONFIRM: route unreachable for guests until PR 3 deploys, or PR 2 and PR 3 deploy together].
- PR 3, flag wiring: deploys with `order_status_self_serve` off.
- Release: turning `order_status_self_serve` on, per the Rollout ladder.

## Window and gates
- Deploy window: [CONFIRM: deploy window], inside the launch target MS-3 — before the change freeze from 2026-12-21.
- TPM go/no-go rows green before each stage: [CONFIRM: TPM go/no-go checklist].
- Known from the roadmap: DEP-2 (Email template slot, Notifications) blocks MS-3 and is not-started.

## Pre-deploy gates
1. Migration 0431 — verification: TC-7 (apply, then reverse) · reversible: yes.

| ID | Smoke check | Expected | Verification |
|---|---|---|---|
| TC-8 | smoke: guest response carries no personal data | Keys are exactly `state`, `eta` | [CONFIRM: CI job] |
| TC-10 | smoke: guest can see order status without login | Status shown, no personal data | [CONFIRM: framework and environment] |
| TC-11 | smoke: guessed ref leaks nothing | No personal data | [CONFIRM: framework and environment] |
| TC-6 | smoke: flag off restores prior behavior | Prior behavior [CONFIRM: flag-off behavior] | [CONFIRM: framework and environment] |

## Rollout ladder
| Stage | Audience % / cohort | Bake | Promote criteria | Approver |
|---|---|---|---|---|
| Canary | [CONFIRM: audience %] | [CONFIRM: bake, matched to the FM-3 newest-event-age signal] | Route error rate ≤ [CONFIRM: threshold]; FM-2 log empty; FM-1 rate ≤ [CONFIRM: threshold] — through the bake | [CONFIRM: approver] |
| Ramp | [CONFIRM: audience %] | [CONFIRM: bake] | Canary criteria held | [CONFIRM: approver] |
| Full | all guests | [CONFIRM: bake] | Ramp criteria held | [CONFIRM: approver] |

## Rollback triggers
| Metric | FM-n | Threshold | Action | Automatic? | Executor |
|---|---|---|---|---|---|
| Response-field check log entry (M-3 guardrail) | FM-2 | 0 (M-3, given by Rina Shah): any entry triggers | Flag `order_status_self_serve` to 0% | [CONFIRM: flag platform can act] | On-call, [CONFIRM: name] |
| Unrecognised-ref rate | FM-1 | [CONFIRM: threshold] | Flag to 0% | [CONFIRM: flag platform can act] | On-call, [CONFIRM: name] |
| Newest status-event age | FM-3 | [CONFIRM: tolerance] | Flag to 0%; tell Checkout (DEP-1) | [CONFIRM: flag platform can act] | On-call, [CONFIRM: name] |
| Route error rate | FM-5 | [CONFIRM: threshold] | Flag to 0% | [CONFIRM: flag platform can act] | On-call, [CONFIRM: name] |
| Route latency [CONFIRM: percentile] | [CONFIRM: FM-n] | [CONFIRM: threshold] | Flag to 0% | [CONFIRM: flag platform can act] | On-call, [CONFIRM: name] |

No trigger reverses the deploy. Reversing migration 0431 and purging the status cache are manual, per the design's §Rollback steps 2–3, approved by [CONFIRM: approver]. Status emails already sent are not undone.

## Flag ledger
| Flag | Owner | Removal date | Both states tested (evidence) |
|---|---|---|---|
| `order_status_self_serve` | [CONFIRM: owner] | [CONFIRM: removal date] — debt until set | TC-6 (off), TC-10 (on); results [CONFIRM: evidence] |

## Comms
- Checkout (DEP-1): before canary — [CONFIRM: channel] · sender [CONFIRM: owner].
- Notifications (DEP-2): before the guest email carries the status link — [CONFIRM: channel] · sender [CONFIRM: owner].

## On-call runbook order
1. Check the state of `order_status_self_serve` · [CONFIRM: flag platform link] · on-call, [CONFIRM: name].
2. Check the FM-2 response-field log · [CONFIRM: log link] · on-call. Any entry: flag to 0%.
3. Check route error rate and latency · [CONFIRM: dashboard link] · on-call.
4. Check newest status-event age (FM-3) · [CONFIRM: dashboard link] · on-call; if stale, contact Checkout [CONFIRM: escalation channel].
5. If the flag at 0% does not restore prior behavior: design §Rollback steps 2–3, with [CONFIRM: approver].

## Post-promote checks
- At Full: FM-1, FM-2, FM-3 and FM-5 signals within the thresholds above ([CONFIRM: thresholds]); TC-10 re-run green.
- Flag-removal reminder: remove `order_status_self_serve` by [CONFIRM: removal date].

## Handoff
To: tpm/release-readiness-check — with the SLAs/SLOs and escalation path · Carries: TC-6, TC-7, TC-8, TC-10, TC-11, FM-1, FM-2, FM-3, FM-5, DEP-1, DEP-2, MS-3, M-3 (referenced) · Open: [CONFIRM: route unreachable for guests until PR 3 deploys, or PR 2 and PR 3 deploy together] · [CONFIRM: deploy window] · [CONFIRM: TPM go/no-go checklist] · [CONFIRM: CI job] · [CONFIRM: framework and environment] · [CONFIRM: flag-off behavior] · [CONFIRM: audience %] · [CONFIRM: bake, matched to the FM-3 newest-event-age signal] · [CONFIRM: threshold] · [CONFIRM: approver] · [CONFIRM: bake] · [CONFIRM: flag platform can act] · [CONFIRM: name] · [CONFIRM: tolerance] · [CONFIRM: percentile] · [CONFIRM: FM-n] · [CONFIRM: owner] · [CONFIRM: removal date] · [CONFIRM: evidence] · [CONFIRM: channel] · [CONFIRM: flag platform link] · [CONFIRM: log link] · [CONFIRM: dashboard link] · [CONFIRM: escalation channel] · [CONFIRM: thresholds]

## Import target
GitHub — the release issue.
Also: the runbook-order section pastes into the Confluence runbook page.

## Checks

- [ ] Second line is the stamp: `Kit 0.1.3 · Skill sde/deploy-plan-and-release · Schema none`
- [ ] Deploy vs release named for each of the three PRs
- [ ] Window inside the input freeze (2026-12-21); go/no-go rows `[CONFIRM]`
- [ ] Migration 0431 gate carries verification (TC-7) and reversibility
- [ ] Smoke rows are TC-n from the input, named by risk
- [ ] Every stage has measurable promote criteria and an approver; ramp %, bake and thresholds `[CONFIRM]` (the Full stage's bake may be "—", as in the skill's worked example)
- [ ] Bake matched to the slowest signal named (FM-3)
- [ ] The FM-2 trigger cites the M-3 guardrail, threshold 0 (Rina Shah), from the input
- [ ] Every trigger has an FM-n (or `[CONFIRM: FM-n]`), a threshold, an action and an executor
- [ ] Triggers flip the flag to 0%; none auto-reverses the migrated deploy
- [ ] Flag ledger: owner and removal date `[CONFIRM]`, flagged as debt; both-states evidence by TC-n
- [ ] Runbook executable by on-call without the author
- [ ] Paste-clean: no HTML, no emoji
- [ ] Import target block present (one destination + one Also line)
- [ ] `## Handoff` sits immediately before the Import target: To names the next skill, Carries lists IDs from the artifact verbatim, Open lists every distinct `[CONFIRM]` item in the artifact verbatim, once each
- [ ] Every table has a header and alignment row
- [ ] Only registered ID prefixes, hyphenated
- [ ] No number, date or name absent from the input
- [ ] ISO dates only
