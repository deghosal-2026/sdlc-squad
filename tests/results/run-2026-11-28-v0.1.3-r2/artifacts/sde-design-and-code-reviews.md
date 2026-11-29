# Review — PR [CONFIRM: number]

## Author gate
| Gate | Pass? | Evidence |
|---|---|---|
| One concern | yes | Guest read path for `GET /status/{order_ref}` only (serves REQ-1, REQ-2 · T-2, T-3, T-4); migration 0431 split to PR 1 and flag wiring for `order_status_self_serve` split to PR 3, per the pasted description. Merge order: PR 1 → this PR → PR 3 `[CONFIRM: merge order]` |
| Size within team norm | [CONFIRM: size norm] | Line count not in the paste `[CONFIRM: line count]`; diff paths pasted: `services/checkout/status/router.py`, `services/checkout/status/handler.py` |
| Self-review (diff walked line by line) | no | PR template Review boxes: "unticked" in the pasted description |
| Description a stranger can follow (what, why, how verified, out of scope) | no | What: present (`get_status` returns `{state, eta}` only, EC-1 archived message, status-read event). Why: present as REQ-1, REQ-2. Out of scope: present (migration 0431, flag wiring). How verified: missing — TC-1..TC-5, TC-8, TC-9 are named but their commands and results are `[CONFIRM]` in the description. Rollback step 3 cache name is `[CONFIRM: cache name]` and step 2 reverses a migration from PR 1, reversibility `[CONFIRM: evidence]` |
| Design doc linked (enables design-fit check) | [CONFIRM: evidence] | No design doc pasted; T-2, T-3, T-4 cited without a link; design fit not checked in this review |
| Both flag states verified | [CONFIRM: evidence] | Flag `order_status_self_serve` is wired in PR 3, so neither flag state can be verified in this PR; no evidence pasted |
| Tests green | [CONFIRM: evidence] | CI output not pasted; no test-file paths in the pasted diff |
| Required reviewers (CODEOWNERS) | [CONFIRM: owner] | CODEOWNERS not supplied |

## Findings
| # | File:line | Category (design / correctness / security / tests / complexity) | Blocking or nit | Comment |
|---|---|---|---|---|
| 1 | `router.py:[CONFIRM: line]` (route `GET /status/{order_ref}`) | security | blocking | This route serves unauthenticated reads, but the flag `order_status_self_serve` arrives in PR 3. If this PR merges first, the guest path is live with no kill switch, and rollback step 1 ("Flag `order_status_self_serve` off") cannot run until PR 3 lands. Gate the route behind the flag here, or confirm the merge and deploy order keeps the route unreachable until PR 3. |
| 2 | `handler.py:[CONFIRM: line]` (`get_status`) | security | blocking | REQ-2 (no personal data without authentication) depends on `get_status` returning `{state, eta}` only. The code was not pasted, so this was not verified. Please paste the response construction, plus any serializer or model it reuses, so the reviewer can confirm no other field reaches a guest response. |
| 3 | `handler.py:[CONFIRM: line]` (`get_status`, EC-1 archived message) | correctness | blocking | I don't understand which cutoff decides "archived". EC-1's archive window is `[CONFIRM: archive cutoff]` in the requirements, so which value does the code use, where is it defined, and what happens to an order exactly at the boundary? |
| 4 | `handler.py:[CONFIRM: line]` (`get_status`) | tests | blocking | The pasted diff contains only `router.py` and `handler.py`, with no test file. The description claims TC-1..TC-5, TC-8, TC-9. Please show which test files cover `get_status` (`[CONFIRM: path]`) and paste their results. |
| 5 | `handler.py:[CONFIRM: line]` (status-read event) | security | blocking | Where does the status-read event fire, and which properties does it carry? On a guest read, confirm that no property carries personal data (REQ-2), that `order_ref` handling is intended (`[CONFIRM: event properties]`), and that the event fires once per read. |

Verdict: request changes — the unauthenticated route lands before its flag (PR 3), so rollback step 1 cannot run, and the REQ-2 personal-data boundary in `get_status` and the status-read event was not in the paste to verify. Turnaround: `[CONFIRM: turnaround norm]`.

## Import target
GitHub — the pull request under review.
