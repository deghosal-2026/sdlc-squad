# Review — PR [CONFIRM: number]

## Author gate
| Gate | Pass? | Evidence |
|---|---|---|
| One concern | yes | One concern in the pasted description: the guest read path for `GET /status/{order_ref}`. Migration 0431 (PR 1) and flag wiring (PR 3) are split out. |
| Size within team norm | [CONFIRM: size norm] | Team size norm not supplied. Diff is paths only, no line count pasted, so size cannot be read from the paste. |
| Self-review and description | no | Description covers what changes and what is out of scope. Missing: verification commands (`[CONFIRM]`), TC-6 and TC-7 (not cited at all), and any sign the author walked the diff. Review boxes are unticked. |
| Flags and tests | no | Rollback step 1 switches off `order_status_self_serve`, whose wiring is PR 3, so flag-on and flag-off states cannot be shown from this PR. Test evidence and CI output not pasted: [CONFIRM: evidence]. |

## Findings
| # | File:line | Category (design / correctness / security / tests / complexity) | Blocking or nit | Comment |
|---|---|---|---|---|
| 1 | `services/checkout/status/router.py:[CONFIRM: line]` (route `GET /status/{order_ref}`) | correctness | blocking | Rollback step 1 turns off `order_status_self_serve`, but this PR does not wire that flag (PR 3). As written, step 1 has nothing to switch off. Either name a rollback that works with this PR alone, or move the flag wiring into this PR. |
| 2 | `services/checkout/status/handler.py:[CONFIRM: line]` (`get_status`) and `services/checkout/status/router.py:[CONFIRM: line]` | security | blocking | The route is unauthenticated, which REQ-1 allows for `{state, eta}`. REQ-2 forbids personal data without authentication, and `get_status` also returns the EC-1 archived message. The paste does not show what that message contains. If it holds any personal data, it must sit behind authentication. `[CONFIRM: archived message content]` |

Verdict: request changes — rollback step 1 names a flag this PR does not wire, and the unauthenticated EC-1 archived message has no evidence that it carries no personal data.

## Handoff
To: the PR author for the blocking findings; once approved, sde/deploy-plan-and-release · Carries: REQ-1, REQ-2, EC-1, T-2, T-3, T-4, TC-1, TC-2, TC-3, TC-4, TC-5, TC-8, TC-9 · Open: [CONFIRM: archived message content] (blocking); [CONFIRM: line] for `router.py` and `handler.py`; [CONFIRM: evidence] for both flag states and tests; [CONFIRM: TC-6 and TC-7 status]; [CONFIRM: verification commands]; [CONFIRM: cache name] for rollback step 3; [CONFIRM: archive cutoff] for EC-1; [CONFIRM: size norm]; [CONFIRM: turnaround norm]; [CONFIRM: CODEOWNERS]; [CONFIRM: PR number]

## Import target
GitHub — the pull request under review.
