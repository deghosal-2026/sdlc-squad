# Fixture — sde/generate-test-ideas-and-cases

Synthetic end to end. Input facts come only from `docs/0.1.3-plans/14-canonical-story.md`
and the design fixture's FM rows, pasted here so the fixture stands alone.

## Input

> Feature: order-status self-service. Requirements (paste):
> - REQ-1: A customer can see an order's status without logging in.
> - REQ-2: No personal data is shown without authentication.
> - EC-1: An order older than the archive window shows an "archived" message — window
>   `[CONFIRM: archive cutoff]`.
> - Non-goal: the chatbot (parked this phase).
>
> Design (paste): route `GET /status/{order_ref}` in `services/checkout/status/router.py`;
> function `get_status` in `services/checkout/status/handler.py`; migration
> `migrations/0431_add_state.py`, reversible; flag `order_status_self_serve`, default off.
> Response fields: `{state, eta}` and nothing else. Status events come from Checkout (DEP-1).
>
> Program roadmap row (paste): DEP-2 Email template slot · owning team Notifications · blocks
> MS-3 · status not-started.
>
> Failure modes (paste from the design):
> - FM-1 request for an `order_ref` the requester was not sent · detection: unrecognised-ref rate
> - FM-2 unauthenticated response carries a field other than `state`, `eta` · detection: response-field check log
> - FM-3 DEP-1 status events missing or late · detection: newest-event age per order
> - FM-4 order older than the archive window (EC-1) · detection: archived-message count
> - FM-5 migration 0431 fails or applies partially · detection: migration log, route error rate
> - FM-6 flag off while status links are already in sent emails · detection: requests while flag off
>
> Automation surface: not supplied. Environment constraints: not supplied. No AC-n supplied.

## Expected artifact

# Test plan — order-status self-service

Kit 0.1.3 · Skill sde/generate-test-ideas-and-cases · Schema test-plan-and-cases@0.1.3

> Scope: `GET /status/{order_ref}`, `get_status`, migration 0431, flag `order_status_self_serve` both states, FM-1..FM-6 · Out of scope: the chatbot (non-goal, parked this phase); load and latency ([CONFIRM: perf environment])

## Test matrix
| ID | Layer | Scenario | Preconditions / input | Expected result | Verification | Serves |
|---|---|---|---|---|---|---|
| TC-1 | Unit | `get_status` for a known order | Order inside the archive window | Returns `{state, eta}`, no other field | automated: [CONFIRM: framework] | REQ-1, REQ-2 |
| TC-2 | Unit | `get_status` for an unrecognised `order_ref` | Ref not issued in any link | [CONFIRM: response for an unrecognised ref]; no order data | automated: [CONFIRM: framework] | FM-1 |
| TC-3 | Unit | `get_status` for an archived order | Order older than [CONFIRM: archive cutoff] | Archived message, no `state` | automated: [CONFIRM: framework] | EC-1, FM-4 |
| TC-4 | Unit | `get_status` for an order inside the window | Order younger than [CONFIRM: archive cutoff] | `{state, eta}`, not the archived message | automated: [CONFIRM: framework] | EC-1 |
| TC-5 | Integration | Route to handler without login | `GET /status/{order_ref}`, no session | `router.py` calls `get_status`; response `{state, eta}` | automated: [CONFIRM: framework] | REQ-1 |
| TC-6 | Integration | Flag off | `order_status_self_serve` off; same request as TC-5 | [CONFIRM: flag-off behavior]; `get_status` not called | automated: [CONFIRM: framework] | REQ-1, FM-6 |
| TC-7 | Integration | Migration 0431 apply, then reverse | Empty test database | Applies; reverse returns the schema to its pre-0431 state | automated: [CONFIRM: CI job] | FM-5 |
| TC-8 | Contract / API | Unauthenticated response shape | `GET /status/{order_ref}`, no session | Keys are exactly `state`, `eta` | automated: [CONFIRM: CI job] | REQ-2 |
| TC-9 | Contract / API | Response with an extra field | Handler stub adds one field outside `{state, eta}` | Contract check fails | automated: [CONFIRM: CI job] | REQ-2, FM-2 |
| TC-10 | End-to-end / smoke | Guest opens a status link | Flag on; order inside the window | Status shown without login; no personal data | automated: [CONFIRM: framework] in [CONFIRM: environment] | REQ-1, REQ-2 |
| TC-11 | End-to-end / smoke | Guest opens a link with an unrecognised ref | Flag on | [CONFIRM: response for an unrecognised ref]; no personal data | automated: [CONFIRM: framework] in [CONFIRM: environment] | FM-1, REQ-2 |
| TC-12 | Non-functional / failure injection | Fault: DEP-1 status events paused | Feed stopped in [CONFIRM: environment] | Newest-event age metric crosses [CONFIRM: tolerance] | manual: pause the feed, read the metric, resume | FM-3 |
| TC-13 | Non-functional / failure injection | Fault: partial write, migration 0431 killed mid-run | Test database | Migration log shows the failure; reverse restores pre-0431 state | manual: kill the run, read the log, reverse 0431 | FM-5 |
| TC-14 | Non-functional / failure injection | Fault: flag flipped mid-read | Requests in flight while `order_status_self_serve` goes off | Each response is `{state, eta}` or [CONFIRM: flag-off behavior]; none carries other fields | manual: flip the flag during a request loop, check responses | FM-6, REQ-2 |
| TC-15 | Non-functional / failure injection | Fault: burst of unrecognised refs | Scripted requests with refs never issued | Unrecognised-ref metric crosses [CONFIRM: threshold] | manual: run the burst, read the metric | FM-1 |

## Coverage notes
- Shadows: TC-1 → TC-2 · TC-4 → TC-3 · TC-5 → TC-6 · TC-7 → TC-13 · TC-8 → TC-9 · TC-10 → TC-11.
- Every input ID maps: REQ-1, REQ-2, EC-1, FM-1..FM-6; DEP-1 through FM-3 (TC-12); DEP-2 is listed as not covered below. No AC-n was supplied; nothing traces to one.
- Frameworks, CI jobs and the E2E environment were not supplied: each is `[CONFIRM]`, not guessed.
- Load and latency: not covered — no perf environment or threshold in the input ([CONFIRM: perf environment]).
- Email delivery of the link (DEP-2, Email template slot, Notifications, not-started): not covered here — owned outside this feature's code.

## Handoff
To: sde/pr-plan-and-rollback-notes, or sde/deploy-plan-and-release · Carries: TC-1, TC-2, TC-3, TC-4, TC-5, TC-6, TC-7, TC-8, TC-9, TC-10, TC-11, TC-12, TC-13, TC-14, TC-15 · Open: [CONFIRM: perf environment] · [CONFIRM: framework] · [CONFIRM: response for an unrecognised ref] · [CONFIRM: archive cutoff] · [CONFIRM: flag-off behavior] · [CONFIRM: CI job] · [CONFIRM: environment] · [CONFIRM: tolerance] · [CONFIRM: threshold] · [CONFIRM]

## Import target
Jira — the QA / test checklist.
Also: the Test matrix pastes into the PR's test-plan section.

## Checks

- [ ] Second line is the stamp: `Kit 0.1.3 · Skill sde/generate-test-ideas-and-cases · Schema test-plan-and-cases@0.1.3`
- [ ] All five layers present and spelled exactly: `Unit`, `Integration`, `Contract / API`, `End-to-end / smoke`, `Non-functional / failure injection`
- [ ] Every happy path has a negative shadow, contract cases included (listed in Coverage notes)
- [ ] Failure-injection cases name the injected fault
- [ ] Every Verification is `automated:`, `manual:` or `review:`
- [ ] Every Serves cell holds only IDs from the input (REQ-1, REQ-2, EC-1, FM-1..FM-6)
- [ ] Every input ID maps to a TC-n or is listed as uncovered with a reason
- [ ] No case asserts a threshold, status code or count the input lacks (`[CONFIRM]`)
- [ ] Response fields are `{state, eta}` only
- [ ] Coverage notes state what is not covered and why
- [ ] Paste-clean: no HTML, no emoji
- [ ] Import target block present (one destination + one Also line)
- [ ] `## Handoff` sits immediately before the Import target: To names the next skill, Carries lists IDs from the artifact verbatim, Open lists every distinct `[CONFIRM]` item in the artifact verbatim, once each
- [ ] Every table has a header and alignment row
- [ ] Only registered ID prefixes, hyphenated
- [ ] No number, date or name absent from the input
- [ ] ISO dates only
