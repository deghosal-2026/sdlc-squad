# Test plan — order-status self-service

> Scope: `GET /status/{order_ref}` (`services/checkout/status/router.py`), `get_status` (`services/checkout/status/handler.py`), migration `migrations/0431_add_state.py`, flag `order_status_self_serve` (default off), consumption of Checkout status events (DEP-1); design revision `[CONFIRM: design revision]` · Out of scope: the chatbot (non-goal, parked this phase); status links delivered by email end to end (DEP-2 Email template slot, Notifications, status not-started); load and performance `[CONFIRM: perf environment]`

## Test matrix
| ID | Layer | Scenario | Preconditions / input | Expected result | Verification | Serves |
|---|---|---|---|---|---|---|
| TC-1 | Unit | Known `order_ref` returns status | Order exists with a DEP-1 status event; input: its `order_ref` | `get_status` returns `state` and `eta`, and no other field | automated: `[CONFIRM: unit test framework]` | REQ-1 |
| TC-2 | Unit | Unrecognised `order_ref` | Input: an `order_ref` that matches no order | `[CONFIRM: status code]`; no `state` or `eta` returned; request counted in the unrecognised-ref rate | automated: `[CONFIRM: unit test framework]` | FM-1 |
| TC-3 | Unit | Malformed `order_ref` | Input: an `order_ref` that breaks `[CONFIRM: order_ref format]` (for example empty) | `[CONFIRM: status code]`; no order data returned | automated: `[CONFIRM: unit test framework]` | FM-1 |
| TC-4 | Unit | Order record carries personal data | Synthetic order record with customer personal-data fields populated | Output holds only `state` and `eta`; no personal-data field present | automated: `[CONFIRM: unit test framework]` | REQ-2 / FM-2 |
| TC-5 | Unit | Order older than the archive window | Order dated before `[CONFIRM: archive cutoff]` | "archived" message returned; archived-message count increments; `[CONFIRM: whether state / eta are also shown]` | automated: `[CONFIRM: unit test framework]` | EC-1 / FM-4 |
| TC-6 | Unit | Order exactly at the archive cutoff | Order dated exactly at `[CONFIRM: archive cutoff]` | `[CONFIRM: boundary inclusive or exclusive]` — archived or live status, as the design states | automated: `[CONFIRM: unit test framework]` | EC-1 / FM-4 |
| TC-7 | Unit | No DEP-1 status event for the order | Order exists; no status event received from Checkout | `[CONFIRM: response when no status event exists]`; no `state` invented | automated: `[CONFIRM: unit test framework]` | FM-3 |
| TC-8 | Integration | Flag on, no session: router reaches `get_status` | `order_status_self_serve` on; no authenticated session; `GET /status/{order_ref}` for a known order | `[CONFIRM: status code]`; body `{state, eta}` | automated: `[CONFIRM: integration test framework]` | REQ-1 |
| TC-9 | Integration | Flag off (default) | `order_status_self_serve` at default off; same request as TC-8 | `[CONFIRM: flag-off response]`; no `state` or `eta`; request counted in requests while flag off | automated: `[CONFIRM: integration test framework]` | FM-6 |
| TC-10 | Integration | Migration 0431 forward, then backward | Test database at the pre-0431 schema | Forward apply succeeds and TC-8 passes; reverse restores the pre-0431 schema; migration log records both runs | automated: `[CONFIRM: integration test framework / CI job]` | FM-5 |
| TC-11 | Contract / API | Unauthenticated response shape | Flag on; no session; `GET /status/{order_ref}` for a known order | Body keys are exactly `state`, `eta`; contract check passes | automated: `[CONFIRM: contract / schema test job]` | REQ-1 / REQ-2 |
| TC-12 | Contract / API | Response with an extra field fails the check | Fixture response with one field beyond `state`, `eta` | Contract check fails; response-field check log records the extra field | automated: `[CONFIRM: contract / schema test job]` | REQ-2 / FM-2 |
| TC-13 | Contract / API | DEP-1 status event matches the consumed format | Sample Checkout status event per `[CONFIRM: DEP-1 event schema]` | Event parses into the values behind `state` and `eta` | automated: `[CONFIRM: contract / schema test job]` | REQ-1 |
| TC-14 | Contract / API | DEP-1 status event missing a required field | Sample Checkout status event with one required field removed | Event rejected per `[CONFIRM: handling of malformed DEP-1 events]`; no `state` shown from it | automated: `[CONFIRM: contract / schema test job]` | FM-3 |
| TC-15 | End-to-end / smoke | Guest sees order status without logging in | `[CONFIRM: environment]`; flag on; migration 0431 applied; synthetic test order | Page shows `state` and `eta`; no login prompt; no personal data on the page | manual: open `/status/{order_ref}` in a signed-out browser, read the page | REQ-1 / REQ-2 |
| TC-16 | End-to-end / smoke | Guest opens an archived order | As TC-15; synthetic order dated before `[CONFIRM: archive cutoff]` | "archived" message shown | manual: open `/status/{order_ref}` for the archived order in a signed-out browser | EC-1 / FM-4 |
| TC-17 | End-to-end / smoke | Flag off | As TC-15 with `order_status_self_serve` off | `[CONFIRM: flag-off page]`; no order data shown | manual: turn the flag off, reload the TC-15 URL | FM-6 |
| TC-18 | End-to-end / smoke | Unrecognised `order_ref` | As TC-15; `order_ref` that matches no order | `[CONFIRM: not-found page]`; no order data shown | manual: open `/status/{order_ref}` with an unknown ref in a signed-out browser | FM-1 |
| TC-19 | Non-functional / failure injection | Fault: DEP-1 status events delayed | `[CONFIRM: environment]`; hold Checkout event delivery for `[CONFIRM: duration]` | Newest-event age per order rises by the delay; response shows `[CONFIRM: stale-state behaviour]` | manual: pause event delivery from Checkout, request the status, read the newest-event age | FM-3 |
| TC-20 | Non-functional / failure injection | Fault: DEP-1 status events dropped for one order | `[CONFIRM: environment]`; discard Checkout events for one test order | Newest-event age for that order keeps growing; response matches TC-7 | manual: filter out that order's events, request the status, read the newest-event age | FM-3 |
| TC-21 | Non-functional / failure injection | Fault: migration 0431 partially applied | Copy of `[CONFIRM: environment]` database; kill the migration process mid-run | Migration log records the failure; route error rate rises `[CONFIRM: threshold]`; reverse migration returns the schema to pre-0431 | manual: start 0431, kill it mid-run, read the migration log and route error rate, run the reverse | FM-5 |
| TC-22 | Non-functional / failure injection | Fault: flag flipped off mid-traffic while status links are already issued | Flag on; repeated requests to known status URLs | After the flip, responses match TC-9; requests-while-flag-off count rises | manual: run repeated requests, flip `order_status_self_serve` off, read the count | FM-6 |
| TC-23 | Non-functional / failure injection | Fault: burst of unrecognised `order_ref` requests | `[CONFIRM: environment]`; `[CONFIRM: request rate]` of refs that match no order | Unrecognised-ref rate rises; `[CONFIRM: alert and threshold from the design]` | manual: replay the burst, watch the unrecognised-ref rate | FM-1 |
| TC-24 | Non-functional / failure injection | Fault: handler returns an extra field | `[CONFIRM: environment]`; build where the response adds one field beyond `state`, `eta` | Response-field check log records the extra field | manual: deploy the faulty build to the test environment, request a status, read the response-field check log | FM-2 |

## Coverage notes

- **Automation surface not supplied.** Every `automated:` case names `[CONFIRM: framework / CI job]`; End-to-end / smoke and failure-injection cases are written as manual steps until an E2E framework and an injection tool are named.
- **Environment constraints not supplied.** Which environment runs TC-15 to TC-24, and whether any production smoke is allowed, is `[CONFIRM: environment]`.
- **No AC-n supplied.** No case traces to an `AC-n`; cases trace to REQ-1, REQ-2, EC-1 and FM-1 to FM-6 only.
- **Status links from sent emails not tested end to end.** DEP-2 (Email template slot, Notifications) is not-started and blocks MS-3; TC-22 checks the flag-off path with direct requests instead.
- **Chatbot not tested.** Non-goal, parked this phase.
- **Load and performance not covered.** `[CONFIRM: perf environment]`; no latency or throughput target was supplied.
- **Archive cutoff unknown.** TC-5, TC-6 and TC-16 cannot be fixed until `[CONFIRM: archive cutoff]` is given.
- **Status codes, flag-off and not-found responses unknown.** Left `[CONFIRM]` in TC-2, TC-3, TC-8, TC-9, TC-17, TC-18.
- **FM-1 is covered for refs that match no order only.** The pasted design has no mechanism that ties a valid `order_ref` to the person it was sent to, so a valid ref used by someone it was not sent to cannot be told apart from a legitimate request. Proposal for the design (not numbered here): name that mechanism, or state that FM-1 detection covers unrecognised refs only.
- **Proposed failure mode for the design (not numbered here):** flag on while migration 0431 is not yet applied, or reversed — route behaviour `[CONFIRM]`.
- **Requirement trace:** REQ-1 → TC-1, TC-8, TC-11, TC-13, TC-15 · REQ-2 → TC-4, TC-11, TC-12, TC-15 · EC-1 → TC-5, TC-6, TC-16 · FM-1 → TC-2, TC-3, TC-18, TC-23 · FM-2 → TC-4, TC-12, TC-24 · FM-3 → TC-7, TC-14, TC-19, TC-20 · FM-4 → TC-5, TC-6, TC-16 · FM-5 → TC-10, TC-21 · FM-6 → TC-9, TC-17, TC-22.
- **Negative shadows:** TC-1 → TC-2, TC-3, TC-7 · TC-5 → TC-6 · TC-8 → TC-9 · TC-10 → TC-21 · TC-11 → TC-12 · TC-13 → TC-14 · TC-15 → TC-17, TC-18 · TC-16 → TC-6 (boundary checked at unit level) · TC-4 has no separate shadow: it is itself the negative check for REQ-2.

## Import target
Jira — the QA / test checklist.
Also: the Test matrix pastes into the PR's test-plan section.
