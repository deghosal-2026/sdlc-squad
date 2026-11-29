# Go/no-go — order-status self-service (Meridian Outfitters), 2026-12-18

Kit 0.1.3 · Skill tpm/release-readiness-check · Schema none

## Checklist

| Section | Item | State | Evidence / source | Owner | By | Blocking? |
|---|---|---|---|---|---|---|
| Launch | Pin: order-status self-service for Meridian Outfitters; MS-3 launch behind flag `order_status_self_serve`, default off | Pinned by input | User paste: MS-3 target 2026-12-18; change freeze from 2026-12-21 | [CONFIRM: owner] | 2026-12-18 | No |
| Launch | DEP-2 email template slot (owning team Notifications) blocks MS-3 | Not started; no ready date from Notifications | User paste of program note: needed by 2026-12-14; not started as of 2026-12-16 [CONFIRM: note date, which is later than today, 2026-11-29] | Lee Park | 2026-12-14 (needed by) | Yes |
| Launch | Deploy plan (canary stages, rollback triggers, flip plan) | Not pasted | [CONFIRM: deploy plan from sde/deploy-plan-and-release] | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Launch | PR sequence: 1 migration 0431; 2 read path with its tests; 3 flag wiring, default off | Order given; merge status not supplied | User paste | [CONFIRM: owner] | [CONFIRM: date] | No |
| Flags | `order_status_self_serve`: default state | Off | User paste | [CONFIRM: owner] | [CONFIRM: date] | No |
| Flags | Flip plan | [CONFIRM: ramp from deploy plan] | Deploy plan not pasted | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Flags | Removal date (a flag without one is debt) | [CONFIRM: removal date] | Not supplied | [CONFIRM: owner] | [CONFIRM: date] | No |
| Flags | Both-states evidence: flag on | TC-10 and TC-11 (flag on) | Test plan paste | [CONFIRM: owner] | [CONFIRM: date] | No |
| Flags | Both-states evidence: flag off | [CONFIRM: flag-off behavior] (TC-6) | Test plan paste; expected result not given | [CONFIRM: owner] | [CONFIRM: date] | No |
| Migrations | Migration 0431, `migrations/0431_add_state.py`, runs first (PR 1) | Reversible, per paste | User paste [source: paste] | [CONFIRM: owner] | [CONFIRM: date] | No |
| Migrations | Verification per step (row-count, checksum or data canary) | [CONFIRM: verification method] | Not supplied; TC-7 covers apply then reverse only | [CONFIRM: owner] | [CONFIRM: date] | No |
| Migrations | Automated run of TC-7 | [CONFIRM: CI job] | Test plan paste | [CONFIRM: owner] | [CONFIRM: date] | No |
| Monitoring/alerts | M-3 personal data shown without authentication; threshold 0 | Threshold given; no dashboard or query | User paste; threshold given by Rina Shah | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Monitoring/alerts | Alert that fires on M-3 | [CONFIRM: alert] | Not supplied ("No dashboard or alert given") | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Rollback | Steps copied from design §Rollback: 1. Flag `order_status_self_serve` off. 2. Reverse migration 0431. 3. Purge the status cache (`[CONFIRM: cache name]`). It does **not** undo: status emails already sent. | Copied; step 3 cache name open | User paste (design §Rollback) | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Rollback | Abort caller and last safe abort moment | [CONFIRM: name]; [CONFIRM: last safe abort moment] | Not named or supplied | [CONFIRM: name] | [CONFIRM: date] | Yes |
| Support runbook | Runbook entry (RB-n), status and on-call source | [CONFIRM: RB-n from runbook] | Support runbook not given | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Support runbook | Who staffs the launch window | [CONFIRM: staffing] | Not given | [CONFIRM: owner] | [CONFIRM: date] | No |
| Comms | What guests are told, when, and who sends it | [CONFIRM: customer comms] | Not given | [CONFIRM: owner] | [CONFIRM: date] | No |
| Sign-offs | Required signers: PMT, SDM, SDE, SRE, SEC (see Sign-offs table) | None recorded as written | User paste: no dates given; none recorded as written | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Verification | Smoke rows TC-6, TC-7, TC-10, TC-11 (see Verification table) | Test rows pasted; automation and expected results partly open | Test plan paste | [CONFIRM: owner] | [CONFIRM: date] | No |

## Sign-offs

| Name | Role | Signs for | By | Written? |
|---|---|---|---|---|
| Rina Shah | PMT | [CONFIRM: scope of sign-off] | [CONFIRM: date] | No (none recorded as written) |
| Morgan Diaz | SDM | [CONFIRM: scope of sign-off] | [CONFIRM: date] | No (none recorded as written) |
| [CONFIRM: name] | SDE | [CONFIRM: scope of sign-off] | [CONFIRM: date] | No (none recorded as written) |
| [CONFIRM: name] | SRE | SLOs, support runbook, on-call ([CONFIRM: SLO doc and runbook not pasted]) | [CONFIRM: date] | No (none recorded as written) |
| [CONFIRM: name] | SEC | Threat model and privacy review ([CONFIRM: threat model and privacy review not pasted]) | [CONFIRM: date] | No (none recorded as written) |

## Verification

| ID | Smoke check | Expected | Verification |
|---|---|---|---|
| TC-6 | Integration, flag off: `order_status_self_serve` off; same request as TC-5 | [CONFIRM: flag-off behavior]; `get_status` not called | Integration (TC-6); automated: [CONFIRM: CI job] |
| TC-7 | Integration, migration 0431 applied, then reversed | Applies; reverse returns the schema to its pre-0431 state | Integration (TC-7); automated: [CONFIRM: CI job] |
| TC-10 | End-to-end / smoke: guest opens a status link; flag on; order inside the window | Status shown without login; no personal data | Automated: [CONFIRM: framework] in [CONFIRM: environment] |
| TC-11 | End-to-end / smoke: guest opens a link with an unrecognised ref; flag on | [CONFIRM: response for an unrecognised ref]; no personal data | Automated: [CONFIRM: framework] in [CONFIRM: environment] |

Recommendation: NO-GO

MS-3 (launch, target 2026-12-18) is at risk. DEP-2, the email template slot owned by Notifications (Lee Park), blocks MS-3, has not started, and was needed by 2026-12-14; source: the pasted program note from Lee Park. Further blocking rows are open: the deploy plan, the flip plan, the rollback abort caller and last safe abort moment, the rollback cache name, the M-3 monitoring alert, the support runbook, and the SRE, SEC and SDE signer names with written sign-offs. The user ratifies the decision.

## Handoff

To: sde/deploy-plan-and-release for the blocking gates (deploy plan not pasted); sre/write-runbook-and-handoff for the support runbook row; sec/threat-model-and-security-review for the SEC sign-off row · Carries: MS-3, DEP-2, M-3, TC-6, TC-7, TC-10, TC-11 (verbatim) · Open: blocking first: DEP-2 ready date and status (Lee Park, Notifications); deploy plan with flip plan and rollback triggers; rollback abort caller and last safe abort moment; cache name for rollback step 3; M-3 dashboard or query and alert; support runbook (RB-n); SRE, SEC and SDE signer names; written sign-offs with dates from Rina Shah and Morgan Diaz; flag-off expected behavior (TC-6); expected response for an unrecognised ref (TC-11); automated framework, environment and CI job for TC-6, TC-7, TC-10 and TC-11; flag removal date; migration verification method; launch-window staffing; customer comms; launch owner; date of the DEP-2 note (dated 2026-12-16, later than today, 2026-11-29).

## Import target

Confluence — the launch doc.
Also: the decision line and open blockers are copied to the Jira release ticket.
