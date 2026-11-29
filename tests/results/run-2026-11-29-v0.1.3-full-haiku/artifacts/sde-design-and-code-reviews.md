# Review — PR [CONFIRM: number]

Kit 0.1.3 · Skill sde/design-and-code-reviews · Schema none

## Author gate
| Gate | Pass? | Evidence |
|---|---|---|
| One concern | yes | Description scopes the PR to the guest read path for `GET /status/{order_ref}`. Migration 0431 (PR 1) and flag wiring for `order_status_self_serve` (PR 3) are out of scope. Diff paths: `services/checkout/status/router.py`, `services/checkout/status/handler.py`. |
| Size within team norm | [CONFIRM: size norm] | Line count not in the paste; diff given as paths only. Size norm not supplied. |
| Self-review and description | no | Description names what changes, why (REQ-1, REQ-2) and what is out of scope. "How verified" names TC-1..TC-5, TC-8, TC-9 but the commands are `[CONFIRM]`, so no verification evidence is given. Review checkboxes are unticked. Author self-review not evidenced. |
| Both flag states verified | no | Rollback step 1 turns off `order_status_self_serve`, but the description puts flag wiring in PR 3, which is out of scope here. The flag's state in this PR is `[CONFIRM: flag wiring]`. Flag-on and flag-off results not pasted. |
| Tests green | [CONFIRM: evidence] | No CI output or test run pasted. |

## Findings
| # | File:line | Category (design / correctness / security / tests / complexity) | Blocking or nit | Comment |
|---|---|---|---|---|
| 1 | `services/checkout/status/router.py:[CONFIRM: line]` (route `GET /status/{order_ref}`) | security | blocking | REQ-2 says no personal data without authentication. I don't see what proves the caller owns `order_ref` on this route, or that `{state, eta}` is not personal data for a guest. Show the check in code, or cite the REQ-2 decision that allows an unauthenticated read. |
| 2 | `services/checkout/status/handler.py:[CONFIRM: line]` (`get_status`) | correctness | blocking | EC-1 archive window is `[CONFIRM: archive cutoff]`, so the archived-message branch cannot be checked against its requirement. I can't tell from the paste which orders take that branch. |
| 3 | `[CONFIRM: path]` (tests for the status-read event, EC-1 and the guest read path) | tests | blocking | No test file is in the paste. The verification list skips TC-6 and TC-7 with no reason given. Nothing shows the status-read event or the EC-1 branch is tested. |

Verdict: request changes — the unauthenticated order-status read (REQ-2) and the archived branch (EC-1) cannot be checked from the paste, and no test evidence is attached.

## Handoff
To: the PR author for the blocking findings; once approved, sde/deploy-plan-and-release · Carries: REQ-1, REQ-2, EC-1, TC-1, TC-2, TC-3, TC-4, TC-5, TC-8, TC-9 · Open: [CONFIRM: number]; [CONFIRM: size norm]; [CONFIRM: evidence]; [CONFIRM: flag wiring]; [CONFIRM: line]; [CONFIRM: path]; [CONFIRM: archive cutoff]; [CONFIRM: cache name]; [CONFIRM: turnaround norm]; CODEOWNERS not supplied; commands for TC-1..TC-5, TC-8, TC-9 not supplied

## Import target

GitHub — the pull request under review.
