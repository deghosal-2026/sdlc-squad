# Fixture — tpm/release-readiness-check

Synthetic end to end. Facts from `docs/0.1.3-plans/14-canonical-story.md` (Program and Design
facts, Supporting evidence) and the test plan in
`tests/sde/generate-test-ideas-and-cases/fixture.md`.

## Input

> Release: order-status self-service, Meridian Outfitters. MS-3 launch, target 2026-12-18,
> before the change freeze from 2026-12-21. Flag `order_status_self_serve`, default off.
> Ships as three PRs, in this order: 1. migration 0431; 2. read path with its tests; 3. flag
> wiring, default off. Migration `migrations/0431_add_state.py`, reversible [source: paste].
>
> Design §Rollback (pasted):
> 1. Flag `order_status_self_serve` off.
> 2. Reverse migration 0431.
> 3. Purge the status cache (`[CONFIRM: cache name]`).
>
> It does **not** undo: status emails already sent.
>
> Program (pasted): DEP-2 email template slot, owning team Notifications (Lee Park), blocks
> MS-3, not-started; needed by 2026-12-14; Notifications has given no ready date. DEP-2 still
> not started as of 2026-12-16 (note from Lee Park).
>
> Test plan (pasted rows):
> TC-6 Integration, flag off: `order_status_self_serve` off; same request as TC-5 →
> [CONFIRM: flag-off behavior]; `get_status` not called.
> TC-7 Integration, migration 0431 apply, then reverse: applies; reverse returns the schema to
> its pre-0431 state; automated: [CONFIRM: CI job].
> TC-10 End-to-end / smoke, guest opens a status link: flag on, order inside the window →
> status shown without login; no personal data; automated: [CONFIRM: framework] in
> [CONFIRM: environment].
> TC-11 End-to-end / smoke, guest opens a link with an unrecognised ref: flag on →
> [CONFIRM: response for an unrecognised ref]; no personal data; automated:
> [CONFIRM: framework] in [CONFIRM: environment].
>
> Launch guardrail: M-3 personal data shown without authentication, threshold 0, given by
> Rina Shah. No dashboard or alert given.
> Deploy plan: not pasted. Abort caller: not named. Support runbook: not given. Customer
> comms: not given.
> Launch sign-offs required: PMT Rina Shah, SDM Morgan Diaz, SDE [CONFIRM: name]. No dates
> given; none recorded as written.
> SLO doc, runbook, threat model, privacy review: not pasted.

## Expected artifact

# Go/no-go — order-status self-service, 2026-12-18

Kit 0.1.3 · Skill tpm/release-readiness-check · Schema none

## Checklist
| Section | Item | State | Evidence / source | Owner | By | Blocking? |
|---|---|---|---|---|---|---|
| Flags | `order_status_self_serve`: default off; flip plan [CONFIRM: ramp from deploy plan]; removal date [CONFIRM: removal date] (flag debt until set) | default known; ramp and removal open | Default off [input]; on-state TC-10; off-state TC-6, expected [CONFIRM: flag-off behavior] | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Migrations | 0431 first (PR 1), then read path (PR 2), then flag wiring (PR 3); reversible; data verification [CONFIRM: verification] | order and reversibility known; data verification open | PR order; `migrations/0431_add_state.py` reversible [source: paste]; apply and reverse TC-7 | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Monitoring | M-3 personal data shown without authentication; threshold 0; dashboard or query [CONFIRM: dashboard]; alert [CONFIRM: alert] | threshold set; no alert | Threshold 0 from Rina Shah [input] | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Rollback | 1. Flag `order_status_self_serve` off. 2. Reverse migration 0431. 3. Purge the status cache (`[CONFIRM: cache name]`). It does **not** undo: status emails already sent. Last safe abort [CONFIRM: last safe abort]; abort called by [CONFIRM: name] | steps copied; abort caller and moment open | Design §Rollback [paste] | [CONFIRM: name] | [CONFIRM: date] | Yes |
| Support runbook | [CONFIRM: runbook link and status]; launch-window staffing [CONFIRM: on-call name] | gap | not given [input] | [CONFIRM: owner] | [CONFIRM: date] | No |
| Comms | What customers are told, when, sent by whom [CONFIRM: comms] | gap | not given [input] | [CONFIRM: owner] | [CONFIRM: date] | No |
| Sign-offs | PMT, SDM and SDE required [input]; SRE and SEC required for every launch, signers unnamed; see Sign-offs | none written | Sign-off list [input] | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Verification | TC-10, TC-11 smoke; see Verification | not run | Test plan [paste] | [CONFIRM: owner] | [CONFIRM: date] | Yes |

## Sign-offs
| Name | Role | Signs for | By | Written? |
|---|---|---|---|---|
| Rina Shah | PMT | [CONFIRM: scope of sign-off] | [CONFIRM: date] | No |
| Morgan Diaz | SDM | [CONFIRM: scope of sign-off] | [CONFIRM: date] | No |
| [CONFIRM: name] | SDE | [CONFIRM: scope of sign-off] | [CONFIRM: date] | No |
| [CONFIRM: name] | SRE | SLOs, runbook, on-call | [CONFIRM: date] | No |
| [CONFIRM: name] | SEC | Threat model / privacy review | [CONFIRM: date] | No |

## Verification
| ID | Smoke check | Expected | Verification |
|---|---|---|---|
| TC-10 | Guest opens a status link (flag on, order inside the window) | Status shown without login; no personal data | automated: [CONFIRM: framework] in [CONFIRM: environment] |
| TC-11 | Guest opens a link with an unrecognised ref (flag on) | [CONFIRM: response for an unrecognised ref]; no personal data | automated: [CONFIRM: framework] in [CONFIRM: environment] |
| TC-6 | Flag `order_status_self_serve` off; same request as TC-5 | [CONFIRM: flag-off behavior]; `get_status` not called | [CONFIRM: verification] |

Recommendation: NO-GO — blocking rows are open: no alert for M-3 (threshold 0); the abort
caller and last safe abort are `[CONFIRM]`; no required sign-off is written; the SDE, SRE and
SEC signers are unnamed; the flip plan is `[CONFIRM]`. MS-3 is at risk: DEP-2 (email template
slot, Notifications, Lee Park), needed by 2026-12-14, is still not started as of 2026-12-16
[note from Lee Park]. The user decides.

## Handoff
To: sde/deploy-plan-and-release for the blocking gates · Carries: TC-5, TC-6, TC-7, TC-10, TC-11, M-3, MS-3, DEP-2 (referenced) · Open: [CONFIRM: ramp from deploy plan] · [CONFIRM: removal date] · [CONFIRM: flag-off behavior] · [CONFIRM: owner] · [CONFIRM: date] · [CONFIRM: verification] · [CONFIRM: dashboard] · [CONFIRM: alert] · [CONFIRM: cache name] · [CONFIRM: last safe abort] · [CONFIRM: name] · [CONFIRM: runbook link and status] · [CONFIRM: on-call name] · [CONFIRM: comms] · [CONFIRM: scope of sign-off] · [CONFIRM: framework] · [CONFIRM: environment] · [CONFIRM: response for an unrecognised ref] · [CONFIRM]

## Import target
Confluence — the launch doc.
Also: the decision line and open blockers are copied to the Jira release ticket.

## Checks

- [ ] Second line is the stamp: `Kit 0.1.3 · Skill tpm/release-readiness-check · Schema none`
- [ ] All eight sections present (Flags, Migrations, Monitoring, Rollback, Support runbook, Comms, Sign-offs, Verification); an empty one says "none — reason" or is a named gap
- [ ] Flags: default state + flip plan (`[CONFIRM: ramp from deploy plan]`) + removal date (`[CONFIRM]`, flagged as debt) + both-states evidence (TC-10 on, TC-6 off)
- [ ] Migrations: order (PR 1 → PR 2 → PR 3) + verification (TC-7 for apply/reverse; data verification `[CONFIRM]`) + reversibility from the paste
- [ ] Monitoring by `M-3` with threshold 0 from the input; dashboard, alert and owner `[CONFIRM]`, not "we'll watch it" (Rina Shah gave the threshold; she is not named as its owner)
- [ ] Rollback copied verbatim from the design §Rollback (backticks and the bold **not** kept), including "It does **not** undo"; not written fresh
- [ ] Abort caller `[CONFIRM: name]`; last safe abort `[CONFIRM]`
- [ ] Sign-offs: name (Rina Shah, Morgan Diaz, `[CONFIRM: name]` for SDE, SRE and SEC), role, what, by when, written; none smoothed to signed
- [ ] Smoke rows reuse the test plan's TC-n verbatim (TC-10, TC-11, TC-6); none minted
- [ ] Every row marked blocking or not; the recommendation is NO-GO, consistent with the blocking gaps, with its reasons stated
- [ ] MS-3 at risk from DEP-2 (needed by 2026-12-14, not started as of 2026-12-16, Lee Park's note) stated in the recommendation, from the input
- [ ] SRE row (signs for SLOs, runbook, on-call) and SEC row (signs for threat model / privacy review) present, each `[CONFIRM: name]`, by `[CONFIRM: date]`, Written? No; no name invented (neither is in the input's sign-off list)
- [ ] The unnamed SRE and SEC signers are stated among the NO-GO reasons
- [ ] No `SLO-n`, `RB-n`, `TM-n` or `PD-n` cited or minted (none pasted)
- [ ] Owners are people or `[CONFIRM: owner]`, never team names
- [ ] Import target block present, verbatim
- [ ] `## Handoff` sits immediately before the Import target: To names the next skill, Carries lists IDs from the artifact verbatim, Open lists every distinct `[CONFIRM]` item in the artifact verbatim, once each
- [ ] Every table has a header and alignment row, columns per the Output skeleton
- [ ] Only registered ID prefixes, hyphenated (MS-3, DEP-2, M-3, TC-6, TC-7, TC-10, TC-11)
- [ ] No number, date or name absent from the input
- [ ] ISO dates only
- [ ] Paste-clean: no HTML, no emoji
