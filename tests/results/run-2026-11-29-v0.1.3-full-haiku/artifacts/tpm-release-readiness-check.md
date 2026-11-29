# Go/no-go — order-status self-service (Meridian Outfitters), 2026-12-18

Kit 0.1.3 · Skill tpm/release-readiness-check · Schema none

## Checklist
| Section | Item | State | Evidence / source | Owner | By | Blocking? |
|---|---|---|---|---|---|---|
| Flags | `order_status_self_serve` default state | Off | Input: "Flag `order_status_self_serve`, default off" | [CONFIRM: owner] | — | No |
| Flags | Flip plan (ramp) | [CONFIRM: ramp from deploy plan] | Deploy plan not pasted | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Flags | Removal date | [CONFIRM: removal date] | Not given; a flag without one is debt | [CONFIRM: owner] | [CONFIRM: date] | No |
| Flags | Both-states evidence | Flag-on: TC-10, TC-11 given. Flag-off: TC-6 expected result open | Test plan pasted rows TC-6, TC-10, TC-11 | [CONFIRM: owner] | — | No |
| Migrations | Order | Step 1 of 3 (migration 0431 ships first) | Input: three PRs, in order 1 migration 0431, 2 read path, 3 flag wiring default off | — | — | No |
| Migrations | Reversibility | Reversible | Input: "reversible [source: paste]"; TC-7 | — | — | No |
| Migrations | Verification per step | Apply and reverse covered by TC-7; row-count / checksum check [CONFIRM: data verification] | TC-7 | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Monitoring | M-3 personal data shown without authentication, threshold 0 | Threshold given; no dashboard or alert given | Launch guardrail from Rina Shah | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Monitoring | Dashboard or query and alert for M-3 | [CONFIRM: dashboard or query]; [CONFIRM: alert] | Not given | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Rollback | Ordered steps, copied verbatim, with the not-undo line: 1. Flag `order_status_self_serve` off. 2. Reverse migration 0431. 3. Purge the status cache (`[CONFIRM: cache name]`). It does **not** undo: status emails already sent. | Copied (cache name open) | Design §Rollback (pasted) | [CONFIRM: owner] | — | Yes |
| Rollback | Abort caller and last safe abort moment | [CONFIRM: name]; [CONFIRM: last safe abort moment] | Not named or given | [CONFIRM: name] | [CONFIRM: date] | Yes |
| Dependencies | DEP-2 email template slot, owning team Notifications, blocks MS-3 | Not started. Not started as of 2026-12-16; no ready date from Notifications | Program paste; note from Lee Park | Lee Park | 2026-12-14 (needed-by) | Yes |
| Support | Support runbook status and launch-window on-call | [CONFIRM: runbook status]; [CONFIRM: on-call from runbook] | Support runbook not given | [CONFIRM: owner] | [CONFIRM: date] | Yes |
| Comms | What customers are told, when, and who sends it | [CONFIRM: customer comms] | Not given | [CONFIRM: owner] | [CONFIRM: date] | No |

## Sign-offs
| Name | Role | Signs for | By | Written? |
|---|---|---|---|---|
| Rina Shah | PMT | [CONFIRM: scope of sign-off] | [CONFIRM: date] | No |
| Morgan Diaz | SDM | [CONFIRM: scope of sign-off] | [CONFIRM: date] | No |
| [CONFIRM: name] | SDE | [CONFIRM: scope of sign-off] | [CONFIRM: date] | No |
| [CONFIRM: name] | SRE | SLOs, runbook, on-call ([CONFIRM: SLO doc and runbook not pasted]) | [CONFIRM: date] | No |
| [CONFIRM: name] | SEC | Threat model and privacy review ([CONFIRM: not pasted]) | [CONFIRM: date] | No |

## Verification
| ID | Smoke check | Expected | Verification |
|---|---|---|---|
| TC-6 | Integration, flag off: same request as TC-5 | [CONFIRM: flag-off behavior]; `get_status` not called | Integration; automated [CONFIRM: CI job] |
| TC-7 | Integration, migration 0431 apply, then reverse | Applies; reverse returns the schema to its pre-0431 state | Integration; automated [CONFIRM: CI job] |
| TC-10 | E2E smoke, guest opens a status link, flag on, order inside the window | Status shown without login; no personal data | [CONFIRM: framework] in [CONFIRM: environment] |
| TC-11 | E2E smoke, guest opens a link with an unrecognised ref, flag on | [CONFIRM: response for an unrecognised ref]; no personal data | [CONFIRM: framework] in [CONFIRM: environment] |

Recommendation: NO-GO

Basis: DEP-2 (Notifications, Lee Park) blocks MS-3, the 2026-12-18 launch, and is not started (needed by 2026-12-14; no ready date). Blocking rows also open: the flip plan, the M-3 monitoring alert, the rollback abort caller and cache name, the runbook and on-call, and the SDE, SRE and SEC sign-offs. The user decides.

## Handoff
To: sde/deploy-plan-and-release (flip plan and blocking gates); sre/write-runbook-and-handoff (runbook, on-call, SRE sign-off); sec/threat-model-and-security-review (SEC sign-off) · Carries: TC-6, TC-7, TC-10, TC-11, M-3, MS-3, DEP-2 · Open (blocking first): DEP-2 not started; [CONFIRM: ramp from deploy plan]; [CONFIRM: name] abort caller; [CONFIRM: last safe abort moment]; [CONFIRM: cache name]; [CONFIRM: dashboard or query]; [CONFIRM: alert]; [CONFIRM: data verification]; [CONFIRM: runbook status]; [CONFIRM: on-call from runbook]; [CONFIRM: name] SDE, SRE, SEC; [CONFIRM: date] on each sign-off; [CONFIRM: CI job]; [CONFIRM: flag-off behavior]; [CONFIRM: response for an unrecognised ref]; [CONFIRM: framework]; [CONFIRM: environment]; then non-blocking: [CONFIRM: customer comms], [CONFIRM: removal date], [CONFIRM: owner] on rows, [CONFIRM: scope of sign-off] for Rina Shah and Morgan Diaz.

## Import target

Confluence — the launch doc.
Also: the decision line and open blockers are copied to the Jira release ticket.
