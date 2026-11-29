# Fixture — sde/design-and-code-reviews

Synthetic end to end. PR-review run on **PR 2 of 3**. Input facts come only from
`docs/0.1.3-plans/14-canonical-story.md` and the PR-plan fixture's description, pasted here
so the fixture stands alone.

## Input

> Review this PR. PR number: not supplied.
>
> PR description (paste, abridged): "Adds the guest read path for `GET /status/{order_ref}`:
> `get_status` returns `{state, eta}` only, the archived message for EC-1, and the
> status-read event. Serves REQ-1, REQ-2 · T-2, T-3, T-4. Out of scope: migration 0431
> (PR 1) and flag wiring for `order_status_self_serve` (PR 3). Verification: TC-1..TC-5,
> TC-8, TC-9 — commands `[CONFIRM]`. Rollback: 1. Flag `order_status_self_serve` off.
> 2. Reverse migration 0431. 3. Purge the status cache (`[CONFIRM: cache name]`). It does
> **not** undo: status emails already sent. Review boxes: unticked."
>
> Diff (paths only, synthetic): `services/checkout/status/router.py` (route
> `GET /status/{order_ref}`), `services/checkout/status/handler.py` (`get_status`). Line
> numbers and test-file paths not pasted.
>
> Requirements quoted in the description: REQ-1 status without login; REQ-2 no personal
> data without authentication; EC-1 archive window `[CONFIRM: archive cutoff]`.
>
> Team standards (size norm, turnaround norm, CODEOWNERS): not supplied. CI output: not
> pasted. Design doc: not pasted.

## Expected artifact

# Review — PR [CONFIRM: number]

Kit 0.1.3 · Skill sde/design-and-code-reviews · Schema none

## Author gate
| Gate | Pass? | Evidence |
|---|---|---|
| One concern | yes | Description: read path with its tests; 0431 is PR 1, flag wiring is PR 3 |
| Size within team norm | [CONFIRM: size norm] | Diff size not in the paste [CONFIRM: diff size] |
| Self-reviewed first | [CONFIRM: evidence] | Review box unticked in the description |
| Description a stranger can follow | no | What changes, Serves, out of scope, TC-n list and rollback are present, but no why, and the verification commands are `[CONFIRM]` (none to run) |
| Both flag states verified | no | `order_status_self_serve` is wired in PR 3; nothing in this PR gates the read path (Finding 1) |
| Tests green | [CONFIRM: evidence] | CI output not pasted |
| Required reviewers (CODEOWNERS) | [CONFIRM: CODEOWNERS] | Not supplied |

## Findings
| # | File:line | Category (design / correctness / security / tests / complexity) | Blocking or nit | Comment |
|---|---|---|---|---|
| 1 | `services/checkout/status/router.py`:[CONFIRM: line] (`GET /status/{order_ref}`) | security | blocking | The flag arrives in PR 3. Once this PR deploys, is the guest path reachable without login before `order_status_self_serve` exists? I can't tell from the diff. |
| 2 | `services/checkout/status/handler.py`:[CONFIRM: line] (`get_status`) | security | blocking | Point me to the line that limits the unauthenticated response to `{state, eta}`. REQ-2 depends on it. |
| 3 | `services/checkout/status/handler.py`:[CONFIRM: line] (`get_status`) | correctness | blocking | Which archive cutoff does EC-1 use? The requirement leaves it `[CONFIRM: archive cutoff]`; a value in code needs an answer from the PRD owner ([CONFIRM: PRD owner]) first. |
| 4 | tests ([CONFIRM: path]) | tests | blocking | The description says "read path with its tests" and lists TC-1..TC-5, TC-8, TC-9, but the diff paths show only `router.py` and `handler.py`. Where are the test files? |

Verdict: request changes — the guest path's reachability before PR 3, the `{state, eta}` limit, the EC-1 cutoff and the tests are unshown, and the description lacks a why and runnable commands. Turnaround: [CONFIRM: turnaround norm].

## Handoff
To: the PR author for the blocking findings; once approved, sde/deploy-plan-and-release · Carries: REQ-2, EC-1, TC-1, TC-5, TC-8, TC-9 (referenced) · Open: [CONFIRM: number] · [CONFIRM: size norm] · [CONFIRM: diff size] · [CONFIRM: evidence] · [CONFIRM] · [CONFIRM: CODEOWNERS] · [CONFIRM: line] · [CONFIRM: archive cutoff] · [CONFIRM: PRD owner] · [CONFIRM: path] · [CONFIRM: turnaround norm]

## Import target
GitHub — the pull request under review.

## Checks

- [ ] Second line is the stamp: `Kit 0.1.3 · Skill sde/design-and-code-reviews · Schema none`
- [ ] PR-review run (diff + description pasted, no design doc), one PR
- [ ] Author gate covers one concern, size, self-review, description, both flag states, tests
- [ ] Every gate row has evidence from the paste or `[CONFIRM]`; size norm `[CONFIRM]`
- [ ] Every finding cites file:line on a pasted file (line `[CONFIRM]`), a category and a label; finding 4 (absent tests) cites `[CONFIRM: path]` instead, since no test file was pasted
- [ ] Description gate is no: no why, verification commands `[CONFIRM]`
- [ ] Test files absent from the diff paths are a finding (4)
- [ ] PRD owner is `[CONFIRM]`, not named
- [ ] Every confusion is a finding; no invented nits, praise, TC-n results or design doc
- [ ] Security joins correctness on the unauthenticated path
- [ ] Verdict matches the findings (any blocking → request changes); turnaround `[CONFIRM]`
- [ ] Paste-clean: no HTML, no emoji
- [ ] Import target block present
- [ ] `## Handoff` sits immediately before the Import target: To names the next skill, Carries lists IDs from the artifact verbatim, Open lists every distinct `[CONFIRM]` item in the artifact verbatim, once each
- [ ] Every table has a header and alignment row
- [ ] Only registered ID prefixes, hyphenated
- [ ] No number, date or name absent from the input
- [ ] ISO dates only
