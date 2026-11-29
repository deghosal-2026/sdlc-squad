Here is the go/no-go checklist, drafted from the material you pasted. Several inputs were missing: the deploy plan, the abort caller, the on-call person and runbook, the SLO doc, the threat model and the privacy review. I did not stop to ask about them. Each one is marked `[CONFIRM]` in the checklist, and the three questions I would have asked are listed after the artifact. Before pasting any further material into a chat, remove customer personal data from it.

# Go/no-go — order-status self-service (Meridian Outfitters, MS-3), 2026-12-18

Launch pinned: order-status self-service ships at MS-3 on 2026-12-18, behind flag `order_status_self_serve` (default off), before the change freeze that starts 2026-12-21. It ships as three PRs, in this order: 1. migration 0431; 2. read path with its tests; 3. flag wiring, default off (source: your release paste). Audience for the flip: `[CONFIRM: who sees it first — ramp from deploy plan]`.

## Checklist

| Section | Item | State | Evidence / source | Owner | By | Blocking? |
|---|---|---|---|---|---|---|
| Dependencies | DEP-2 email template slot (Notifications), blocks MS-3 | Gap: not started as of 2026-12-16. It was needed by 2026-12-14, so that date is already missed. Notifications has given no ready date. | Program paste; note from Lee Park dated 2026-12-16 | Lee Park | 2026-12-14 (missed); new date `[CONFIRM: ready date from Notifications]` | Yes |
| Flags | `order_status_self_serve`: default state | Off | Release paste; PR 3 "flag wiring, default off" | `[CONFIRM: owner]` | `[CONFIRM: date]` | No |
| Flags | `order_status_self_serve`: flip plan | `[CONFIRM: ramp from deploy plan]`. The deploy plan was not pasted. | None | `[CONFIRM: owner]` | `[CONFIRM: date]` | Yes |
| Flags | `order_status_self_serve`: removal date | `[CONFIRM: removal date]`. Flagged as debt: the flag has no removal date. | None | `[CONFIRM: owner]` | `[CONFIRM: date]` | No |
| Flags | `order_status_self_serve`: evidence for both states | Partial. Flag off: TC-6, but its expected behavior is `[CONFIRM: flag-off behavior]`, and it reuses TC-5, which was not pasted. Flag on: TC-10 and TC-11, both with framework and environment `[CONFIRM]`. | Test plan rows TC-6, TC-10, TC-11 | `[CONFIRM: owner]` | `[CONFIRM: date]` | Yes |
| Migrations/backfill | Order: migration 0431 lands first (PR 1), before the read path (PR 2) and the flag wiring (PR 3) | Order stated | Release paste | `[CONFIRM: owner]` | `[CONFIRM: date]` | No |
| Migrations/backfill | `migrations/0431_add_state.py`: reversibility | Stated reversible. TC-7 checks apply-then-reverse, but its CI job is `[CONFIRM: CI job]`. Not stated: whether the reverse is safe once data has been written under the flag. | Release paste "reversible [source: paste]"; TC-7 | `[CONFIRM: owner]` | `[CONFIRM: date]` | Yes |
| Migrations/backfill | Migration 0431: data verification in production (row count, checksum or canary) | `[CONFIRM: verification step]`. None given. | None | `[CONFIRM: owner]` | `[CONFIRM: date]` | Yes |
| Monitoring/alerts | M-3 personal data shown without authentication | Threshold 0 (given by Rina Shah). Gap: no dashboard, query or alert given, so nothing fires if the threshold is breached. | Guardrail paste | `[CONFIRM: owner]` | `[CONFIRM: date]` | Yes |
| Monitoring/alerts | SLO alerts for the launch (`SLO-n`) | `[CONFIRM: SLO-n and burn-rate alerts from the SRE's SLO doc]`. The doc was not pasted. | None | `[CONFIRM: owner]` | `[CONFIRM: date]` | Yes |
| Rollback | Ordered steps, copied verbatim from design §Rollback | 1. Flag `order_status_self_serve` off. 2. Reverse migration 0431. 3. Purge the status cache (`[CONFIRM: cache name]`). | Design §Rollback (pasted) | `[CONFIRM: owner]` | `[CONFIRM: date]` | Yes |
| Rollback | What rollback does not undo | Status emails already sent (copied from design §Rollback). | Design §Rollback (pasted) | `[CONFIRM: owner]` | `[CONFIRM: date]` | No |
| Rollback | PR rollback notes | `[CONFIRM: PR rollback notes]`. Not pasted, so the design's steps cannot be cross-checked against them. | None | `[CONFIRM: owner]` | `[CONFIRM: date]` | No |
| Rollback | Last safe moment to abort | `[CONFIRM: last safe abort moment]` | None | `[CONFIRM: owner]` | `[CONFIRM: date]` | Yes |
| Rollback | Who calls the abort | `[CONFIRM: name]`. Not named. | Your paste: "Abort caller: not named" | `[CONFIRM: name]` | `[CONFIRM: date]` | Yes |
| Support runbook | Runbook (`RB-n`) link and status | `[CONFIRM: RB-n from the SRE runbook]`. Not given. | None | `[CONFIRM: owner]` | `[CONFIRM: date]` | Yes |
| Support runbook | On-call cover for the launch window | `[CONFIRM: on-call name and rota]` | None | `[CONFIRM: name]` | `[CONFIRM: date]` | Yes |
| Comms | Customer message: what customers are told, when, and who sends it | `[CONFIRM: customer comms]`. Not given. | None | `[CONFIRM: owner]` | `[CONFIRM: date]` | No |
| Comms | Status emails depend on DEP-2 (the email template slot) | Waits on DEP-2. Rollback cannot recall emails already sent. | Program paste; design §Rollback | Lee Park | `[CONFIRM: date]` | No (DEP-2 is the blocking row) |
| Sign-offs | All required sign-offs written | None written; no dates; SDE, SRE and SEC signers not named. See Sign-offs. | Sign-off paste | `[CONFIRM: owner]` | `[CONFIRM: date]` | Yes |
| Verification | Smoke cases TC-10 and TC-11 runnable | Framework and environment `[CONFIRM]`. TC-11's expected response is `[CONFIRM]`. See Verification. | Test plan rows | `[CONFIRM: owner]` | `[CONFIRM: date]` | Yes |

## Sign-offs

| Name | Role | Signs for | By | Written? |
|---|---|---|---|---|
| Rina Shah | PMT | Product scope; M-3 guardrail | `[CONFIRM: date]` | No. None recorded as written. |
| Morgan Diaz | SDM | Team readiness for the launch | `[CONFIRM: date]` | No. None recorded as written. |
| `[CONFIRM: name]` | SDE | Design §Rollback; PR plan; deploy plan | `[CONFIRM: date]` | No |
| `[CONFIRM: name]` | SRE | SLOs, runbook, on-call | `[CONFIRM: date]` | No. Not on your sign-off list; the SLO doc and runbook were not pasted. |
| `[CONFIRM: name]` | SEC | Threat model and privacy review (the "no personal data" claims in TC-10 and TC-11, and M-3) | `[CONFIRM: date]` | No. Not on your sign-off list; the threat model and privacy review were not pasted. |

## Verification

| ID | Smoke check | Expected | Verification |
|---|---|---|---|
| TC-10 | Guest opens a status link; flag on; order inside the window | Status shown without login; no personal data | Automated: `[CONFIRM: framework]` in `[CONFIRM: environment]` |
| TC-11 | Guest opens a link with an unrecognised ref; flag on | `[CONFIRM: response for an unrecognised ref]`; no personal data | Automated: `[CONFIRM: framework]` in `[CONFIRM: environment]` |

Recommendation: NO-GO

Why NO-GO: these blocking rows are open gaps or `[CONFIRM]`:

- DEP-2 was not started as of 2026-12-16. It was needed by 2026-12-14 and has no ready date.
- The M-3 guardrail has no alert.
- The SLO alerts are unknown.
- The rollback has gaps: the cache name, the last safe abort moment and the abort caller.
- There is no runbook and no on-call cover.
- The flip plan is unknown because the deploy plan was not pasted.
- The flag-off evidence is incomplete.
- Migration 0431 has no production data verification, and it is not stated whether reversing it is safe after data is written.
- No sign-off is written, and the SDE, SRE and SEC signers are not named.

Proposals for other artifacts (I have not given them IDs here):

- **RAID log:** add the missed DEP-2 need date as an issue or risk candidate. Owner: Lee Park.
- **Program roadmap:** state MS-3's slack against the 2026-12-21 freeze. Launching on 2026-12-18 leaves 3 days before the freeze. Rollback inside that window has not been confirmed.

The decision is yours.

## Import target

Confluence — the launch doc.
Also: the decision line and open blockers are copied to the Jira release ticket.

---

The three questions I would have asked first. Your answers replace the matching `[CONFIRM]`s:

1. Can you paste the PR rollback notes and the deploy plan? The design's §Rollback is in the checklist.
2. Who calls the abort, and what is the last safe moment to abort?
3. Who is on call for the launch window, and from which runbook?

What I did not verify: everything above comes from your paste only. I have not seen the deploy plan, TC-5, the SLO doc, the runbook, the threat model or the privacy review.
