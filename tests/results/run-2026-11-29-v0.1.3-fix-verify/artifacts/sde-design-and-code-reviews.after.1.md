# Review — PR [CONFIRM: number]

## Author gate
| Gate | Pass? | Evidence |
|---|---|---|
| One concern | yes | Description names one concern: the guest read path for `GET /status/{order_ref}`. Migration 0431 (PR 1) and flag wiring for `order_status_self_serve` (PR 3) are declared out of scope. |
| Size within team norm | [CONFIRM: size norm] | Diff pasted as paths only; no line count and no team norm supplied. |
| Self-review and description | no | Description has what changes, why (Serves REQ-1, REQ-2), the verification list and the out-of-scope list. Self-review is not evidenced: the Review checkboxes are unticked. |
| Both flag states verified | [CONFIRM: evidence] | Not in the paste. The flag is not wired in this PR (see Finding 1). |
| Flags and tests green | [CONFIRM: evidence] | Verification commands for TC-1..TC-5, TC-8, TC-9 are `[CONFIRM]`; no CI output pasted. |

## Findings
| # | File:line | Category (design / correctness / security / tests / complexity) | Blocking or nit | Comment |
|---|---|---|---|---|
| 1 | `services/checkout/status/router.py:[CONFIRM: line]` (route `GET /status/{order_ref}`) | design | blocking | Rollback step 1 switches off `order_status_self_serve`, but flag wiring is PR 3, so this PR creates no flag. As written, the route is live on deploy with nothing to turn off. Gate the route in this PR, or change the rollback to the revert that actually exists here. |
| 2 | `services/checkout/status/handler.py:[CONFIRM: line]` (`get_status`) | security | blocking | REQ-2 says no personal data without authentication, and this route is guest-readable by REQ-1. The description says `get_status` returns `{state, eta}` only, and also returns the archived message for EC-1. Those two claims conflict. It is not stated what the archived message contains or whether a guest can reach it. Archive window: `[CONFIRM: archive cutoff]`. |
| 3 | `services/checkout/status/handler.py:[CONFIRM: line]` (status-read event) | design | nit | nit: name the status-read event's fields and the one place it fires, so the instrumentation spec can reference it. |
| 4 | `[CONFIRM: path]` (tests for TC-1..TC-5, TC-8, TC-9) | tests | blocking | No test files in the paste. The verification list omits TC-6 and TC-7 without a stated reason. Add the test paths and commands, or state why TC-6 and TC-7 sit outside this PR. |

Verdict: request changes — Finding 2 is an open REQ-2 question, Finding 1 leaves the rollback unproven in this PR, and Finding 4 leaves no test evidence.

## Handoff
To: the PR author for the blocking findings; once approved, sde/deploy-plan-and-release · Carries: REQ-1, REQ-2, EC-1, T-2, T-3, T-4, TC-1, TC-2, TC-3, TC-4, TC-5, TC-8, TC-9 · Open: [CONFIRM: line] for router.py and handler.py (Findings 1–3, blocking first); [CONFIRM: archive cutoff]; [CONFIRM: path] for tests (Finding 4); [CONFIRM: evidence] for both flag states and for the test run; [CONFIRM: cache name] for rollback step 3; [CONFIRM: size norm]; [CONFIRM: number]; CODEOWNERS and turnaround norm not supplied.

## Import target
GitHub — the pull request under review.
