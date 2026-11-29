Before you paste any more of this PR: remove customer data, credentials and internal hostnames from the diff, logs and CI output first.

Three inputs were missing, so I drafted with `[CONFIRM]` in their place:

1. The diff itself (line numbers, test-file paths) and the full PR description. Only paths and an abridged description were pasted.
2. The team's size norm, turnaround norm and CODEOWNERS.
3. The design doc this PR implements.

So this is the default PR-review run. I checked only what the paste shows. I could not read the diff, so every finding asks for a line or a piece of evidence, and nothing is described from code I have not seen.

---

# Review — PR [CONFIRM: number]

## Author gate

| Gate | Pass? | Evidence |
|---|---|---|
| One concern | yes, per the description | Guest read path for `GET /status/{order_ref}` (T-2, T-3, T-4). Migration 0431 is split into PR 1 and flag wiring for `order_status_self_serve` into PR 3. Diff contents were not pasted, so `[CONFIRM: diff holds only the read path]` |
| Size within team norm | [CONFIRM: size norm] | Line count was not in the paste: `[CONFIRM: lines changed]`. Two paths listed: `services/checkout/status/router.py`, `services/checkout/status/handler.py` |
| Author self-review done | no | The description says "Review boxes: unticked" |
| Description a stranger can follow | partly | What changes, why (REQ-1, REQ-2, EC-1), out of scope and rollback are all stated. Missing: verification commands (`[CONFIRM]` in the description) and the cache name (`[CONFIRM: cache name]`) |
| Both flag states verified | no | Flag wiring for `order_status_self_serve` is out of scope (PR 3), so neither flag state can be verified in this PR. `[CONFIRM: evidence]` |
| Tests green | [CONFIRM: evidence] | TC-1..TC-5, TC-8 and TC-9 are named, but no commands, test-file paths or CI output were pasted |
| Required reviewers (CODEOWNERS) requested | [CONFIRM: CODEOWNERS] | Not supplied |

## Findings

| # | File:line | Category (design / correctness / security / tests / complexity) | Blocking or nit | Comment |
|---|---|---|---|---|
| 1 | `services/checkout/status/router.py`:[CONFIRM: line] (route `GET /status/{order_ref}`) | security | blocking | The flag `order_status_self_serve` is wired in PR 3, not here. If this PR merges first, is the unauthenticated route reachable with no flag guarding it? Please state the merge order (PR 1 → this PR → PR 3?) and how the route stays unreachable until PR 3 lands. Rollback step 1 ("flag off") does nothing until the flag exists. |
| 2 | `services/checkout/status/handler.py`:[CONFIRM: line] (`get_status`) | security | blocking | REQ-2 says no personal data without authentication. The description says the response is `{state, eta}` only, but I could not read the serializer or response construction to confirm that no other field reaches the response. Please paste those lines and name the test case that asserts it: `[CONFIRM: which of TC-1..TC-5, TC-8, TC-9]`. |
| 3 | `services/checkout/status/handler.py`:[CONFIRM: line] (`get_status`, lookup by `order_ref`) | security | blocking | `order_ref` is the only key on an unauthenticated route. I don't understand what stops someone from guessing or enumerating refs: how they are formed and whether a rate limit applies. Both are `[CONFIRM]`. The next owner needs that answer in the code or the description. |
| 4 | `services/checkout/status/handler.py`:[CONFIRM: line] (archived message, EC-1) | correctness | blocking | The EC-1 archive window is `[CONFIRM: archive cutoff]` in the requirement itself. Where does the handler take the cutoff from (a constant, config, or something else), and which test covers an order exactly at the cutoff? With no agreed value, the boundary cannot be checked. Confirm the cutoff with the requirement owner `[CONFIRM: owner]` before merge. |
| 5 | PR description, §Rollback | correctness | blocking | Two of the three rollback steps act on other PRs: step 1 depends on the flag from PR 3, and step 2 reverses migration 0431 from PR 1. Which steps roll back **this** PR on its own? If `get_status` reads anything 0431 adds (`[CONFIRM]`), reversing 0431 while this code is still deployed breaks the read path. The order has to say when the code is reverted relative to step 2. Is 0431 reversible? `[CONFIRM]`. "Does not undo: status emails already sent" is stated, which is good. |
| 6 | tests ([CONFIRM: path]) | tests | blocking | There are no test-file paths, commands or CI output for TC-1..TC-5, TC-8 and TC-9. Please paste the commands and a green run before review continues. |
| 7 | [CONFIRM: path:line] (status-read event) | complexity | nit | nit: the description says this PR emits the status-read event, but neither listed path names where it fires. Name the file and function in the description so a reviewer can check it fires from one place. |
| 8 | PR description | design | nit | Praise: a clear out-of-scope line (PR 1, PR 3), requirement and task references (REQ-1, REQ-2, T-2, T-3, T-4), and an honest "does not undo" line in the rollback. That is what makes the PR reviewable at all. |

Design fit was not checked: no design doc was pasted (`[CONFIRM: design doc]`).

Verdict: request changes. There are six blocking findings. Four are on the unauthenticated and personal-data path (route reachable before the flag, the REQ-2 response shape, `order_ref` enumeration, the EC-1 cutoff), one is a rollback that depends on PR 1 and PR 3, and one is that there is no test evidence. Turnaround: [CONFIRM: turnaround norm].

## Import target

GitHub — the pull request under review ([CONFIRM: number]). Findings 1–7 go in as review comments on their file:line once the lines are confirmed. The verdict goes in as the review summary.

---

This is a recommended verdict. You approve, request changes or post. To tighten it, paste the diff with line numbers, the test paths and CI output, and the team's size norm, turnaround norm and CODEOWNERS. I'll replace the `[CONFIRM]` cells and re-check the verdict.
