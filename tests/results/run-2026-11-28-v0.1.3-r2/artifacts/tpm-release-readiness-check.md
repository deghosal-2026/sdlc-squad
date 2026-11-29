# Go/no-go — order-status self-service (Meridian Outfitters, MS-3), 2026-12-18

## Checklist
| Section | Item | State | Evidence / source | Owner | By | Blocking? |
|---|---|---|---|---|---|---|
| Flags | `order_status_self_serve` — default state | off | Release paste: "Flag `order_status_self_serve`, default off"; PR 3 "flag wiring, default off" | [CONFIRM: owner] | 2026-12-18 | Yes |
| Flags | `order_status_self_serve` — flip plan | [CONFIRM: ramp from deploy plan] | Deploy plan: not pasted | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Flags | `order_status_self_serve` — removal date | [CONFIRM: removal date] — flag debt: no removal date given | Not in input | [CONFIRM: owner] | [CONFIRM: date] | No |
| Flags | `order_status_self_serve` — both-states evidence | Flag off: TC-6 (expected behavior `[CONFIRM: flag-off behavior]`); flag on: TC-10, TC-11 | Test plan (pasted rows) | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Migrations/backfill | Order | 1. migration 0431 (PR 1); 2. read path with its tests (PR 2); 3. flag wiring, default off (PR 3) | Release paste: "Ships as three PRs, in this order" | [CONFIRM: owner] | [CONFIRM: date] | No |
| Migrations/backfill | `migrations/0431_add_state.py` — reversibility | Reversible | Release paste: "reversible [source: paste]"; TC-7 apply then reverse | [CONFIRM: owner] | [CONFIRM: date] | No |
| Migrations/backfill | `migrations/0431_add_state.py` — verification | Schema check: TC-7, automated: [CONFIRM: CI job]; data verification (row-count / checksum / canary): [CONFIRM: verification per step] | Test plan TC-7; no data verification given | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Monitoring/alerts | M-3 personal data shown without authentication — threshold | 0 | Launch guardrail, given by Rina Shah | Rina Shah | [CONFIRM: date] | No |
| Monitoring/alerts | M-3 — dashboard or query, and the alert that fires | Named gap: [CONFIRM: dashboard or query]; [CONFIRM: alert] | Input: "No dashboard or alert given" | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Monitoring/alerts | SLOs (`SLO-n`) | [CONFIRM: SLO-n from the SRE SLO doc] | SLO doc: not pasted | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Rollback | Ordered steps (copied from design §Rollback) | 1. Flag `order_status_self_serve` off. 2. Reverse migration 0431. 3. Purge the status cache (`[CONFIRM: cache name]`). It does **not** undo: status emails already sent. | Design §Rollback (pasted) | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Rollback | Last safe abort moment | [CONFIRM: last safe abort moment] | Deploy plan: not pasted | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Rollback | Abort caller | [CONFIRM: name] | Input: "Abort caller: not named" | [CONFIRM: name] | [CONFIRM: date] | Yes |
| Support runbook | Runbook (`RB-n`) link and status | [CONFIRM: RB-n from the SRE runbook] | Input: "Support runbook: not given"; runbook not pasted | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Support runbook | Who staffs the launch window (on call) | [CONFIRM: name] | On-call rota: not given | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Comms | What customers are told, when, and who sends it | [CONFIRM: message]; [CONFIRM: send date]; [CONFIRM: sender] | Input: "Customer comms: not given" | [CONFIRM: owner] | [CONFIRM: date] | No |
| Sign-offs | Required sign-offs (see Sign-offs) | None written; no dates; SDE, SRE and SEC signers not named | Input: "No dates given; none recorded as written" | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Verification | Smoke and launch test cases (see Verification) | TC-6, TC-7, TC-10, TC-11 listed; expected results and automation partly `[CONFIRM]` | Test plan (pasted rows) | [CONFIRM: owner] | [CONFIRM: date] | Yes |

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
| TC-6 | Integration, flag off: `order_status_self_serve` off; same request as TC-5 | [CONFIRM: flag-off behavior]; `get_status` not called | [CONFIRM: how verified] |
| TC-7 | Integration, migration 0431 apply, then reverse | Applies; reverse returns the schema to its pre-0431 state | Automated: [CONFIRM: CI job] |
| TC-10 | End-to-end / smoke, guest opens a status link: flag on, order inside the window | Status shown without login; no personal data | Automated: [CONFIRM: framework] in [CONFIRM: environment] |
| TC-11 | End-to-end / smoke, guest opens a link with an unrecognised ref: flag on | [CONFIRM: response for an unrecognised ref]; no personal data | Automated: [CONFIRM: framework] in [CONFIRM: environment] |

Recommendation: NO-GO

Blocking rows still `[CONFIRM]` or a named gap: the abort caller and the last safe abort moment; rollback step 3's cache name; the M-3 dashboard/query and alert; the SLO-n rows; the flip plan (deploy plan not pasted); migration 0431 data verification; the runbook and launch-window on-call; every sign-off (none written, no dates, SDE, SRE and SEC signers not named); TC-6 and TC-11 expected results and the automation for TC-6, TC-7, TC-10 and TC-11.

MS-3 at risk: DEP-2 email template slot (owning team Notifications, Lee Park) blocks MS-3 and was needed by 2026-12-14; Notifications has given no ready date, and DEP-2 is still not started as of 2026-12-16 (note from Lee Park). The target is 2026-12-18, before the change freeze from 2026-12-21.

The user decides.

## Import target

Confluence — the launch doc.
Also: the decision line and open blockers are copied to the Jira release ticket.
