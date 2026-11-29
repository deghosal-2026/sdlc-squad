# Review — PR [CONFIRM: number]

Kit 0.1.3 · Skill sde/design-and-code-reviews · Schema none

## Author gate
| Gate | Pass? | Evidence |
|---|---|---|
| One concern | yes | The description states one concern: the guest read path for `GET /status/{order_ref}`. Migration 0431 (PR 1) and flag wiring for `order_status_self_serve` (PR 3) are named out of scope. |
| Size within team norm | [CONFIRM: size norm] | Size norm not supplied. Diff is paths only; line count not pasted. [CONFIRM: diff line count] |
| Self-review and description | no | Four parts checked: what changes (present); why (Serves REQ-1, REQ-2 · T-2, T-3, T-4); how verified (TC-1..TC-5, TC-8, TC-9 listed, commands `[CONFIRM]`, no results pasted); out of scope (present). Missing: verification commands and results; author self-review not evidenced (review boxes unticked). TC-6 and TC-7 are neither listed as verification nor stated as out of scope. |
| Both flag states verified | no | Not in the paste. [CONFIRM: evidence] |
| Tests green | no | Not in the paste. [CONFIRM: evidence] |

## Findings
| # | File:line | Category (design / correctness / security / tests / complexity) | Blocking or nit | Comment |
|---|---|---|---|---|
| 1 | `services/checkout/status/handler.py:[CONFIRM: line]` (`get_status`) | security | blocking | REQ-2 requires no personal data without authentication. This guest path returns the archived message for EC-1, with archive window `[CONFIRM: archive cutoff]`. Confirm the archived message carries no personal data before it is returned without a session. |
| 2 | `services/checkout/status/router.py:[CONFIRM: line]` (route `GET /status/{order_ref}`) | security | blocking | The route is unauthenticated and keyed on `order_ref`. State whether `order_ref` is unguessable and works as a bearer credential, and how enumeration is prevented. Not evidenced in the paste. |
| 3 | `[CONFIRM: path]` (migration 0431, PR 1) | design | blocking | Rollback step 2 reverses migration 0431, which the description places in PR 1, not this PR. Reverting this PR alone would reverse a migration this PR does not own. State the rollback order across PR 1 and this PR before merge. |
| 4 | `[CONFIRM: path]` (tests for TC-1..TC-5, TC-8, TC-9) | tests | blocking | No test file is pasted and the verification commands are `[CONFIRM]`. Verification of the listed TCs is unevidenced. TC-6 and TC-7 are not covered by the stated verification. |

Verdict: request changes — an unevidenced personal-data path on the unauthenticated read, an unexplained `order_ref` access model, a rollback step that reverses another PR's migration, and no test evidence for the stated TCs.

## Handoff
To: the PR author for the blocking findings; once approved, sde/deploy-plan-and-release · Carries: REQ-1, REQ-2, EC-1, T-2, T-3, T-4, TC-1, TC-2, TC-3, TC-4, TC-5, TC-8, TC-9 · Open: [CONFIRM: line] `handler.py` `get_status` (blocking); [CONFIRM: line] `router.py` route (blocking); [CONFIRM: path] migration 0431 (blocking); [CONFIRM: path] tests (blocking); [CONFIRM: evidence] both flag states verified; [CONFIRM: evidence] tests green; [CONFIRM: archive cutoff]; [CONFIRM: commands] for TC verification; [CONFIRM: cache name]; [CONFIRM: size norm]; [CONFIRM: diff line count]; [CONFIRM: turnaround norm]; [CONFIRM: CODEOWNERS]; [CONFIRM: number]

## Import target

GitHub — the pull request under review.
