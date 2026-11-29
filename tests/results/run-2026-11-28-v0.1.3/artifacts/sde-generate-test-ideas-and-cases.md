Before you paste further material (fixtures, logs, CI output): remove customer data, credentials and internal hostnames first.

Three inputs are missing. I have drafted anyway and marked each gap `[CONFIRM]`:

1. No `AC-n` were supplied. Cases trace to `REQ-1`, `REQ-2`, `EC-1` and `FM-1`..`FM-6` only. Can you paste the stories' acceptance criteria so I can re-trace?
2. Which test frameworks and CI jobs exist today, for each layer? Every verification below is marked `[CONFIRM: framework]` until you tell me.
3. What cannot run end-to-end here (environment, cost, flake)? I have not assumed a staging environment.

I have not read any code. The paths and symbols below come from your design paste, not from the repository.

---

# Test plan — order-status self-service

> Scope: `GET /status/{order_ref}` (`services/checkout/status/router.py`), `get_status` (`services/checkout/status/handler.py`), migration `migrations/0431_add_state.py`, flag `order_status_self_serve` in both states, the `{state, eta}` response contract, consumption of DEP-1 status events, and detection signals for FM-1..FM-6 · design revision `[CONFIRM: design revision]` · Out of scope: the chatbot (PRD non-goal, parked this phase); clicking the email link end to end (blocked by DEP-2, Email template slot, Notifications, not-started); load and performance (`[CONFIRM: perf environment]`)

## Test matrix
| ID | Layer | Scenario | Preconditions / input | Expected result | Verification | Serves |
|---|---|---|---|---|---|---|
| TC-1 | Unit | `get_status` returns the status of a known order | Synthetic order with a current DEP-1 status event; known `order_ref` | Returns `state` and `eta` for that order and no other key | automated: [CONFIRM: unit framework] | REQ-1 |
| TC-2 | Unit | `get_status` for an `order_ref` that is malformed or unknown | Malformed string; well-formed ref with no order | Rejected with `[CONFIRM: error code]`; no order data returned | automated: [CONFIRM: unit framework] | REQ-1 · FM-1 |
| TC-3 | Unit | The response is built only from `state` and `eta`, even when the order record carries personal data | Synthetic order record that also has name, email and address fields | Output keys are exactly `state`, `eta`; no personal-data value appears | automated: [CONFIRM: unit framework] | REQ-2 · FM-2 |
| TC-4 | Unit | An order older than the archive window gets the archived message | Synthetic order dated beyond `[CONFIRM: archive cutoff]` | Archived message returned as `[CONFIRM: how "archived" is expressed within {state, eta}]`; no extra field | automated: [CONFIRM: unit framework] | FM-4 · EC-1 |
| TC-5 | Unit | An order just inside the archive window still shows its normal status (boundary shadow of TC-4) | Synthetic order dated at, and one unit inside, `[CONFIRM: archive cutoff]` | Normal `state` and `eta`; not archived. Boundary inclusive or exclusive: `[CONFIRM]` | automated: [CONFIRM: unit framework] | FM-4 · EC-1 |
| TC-6 | Unit | Order exists but has no DEP-1 status event yet | Synthetic order with no status event | `[CONFIRM: designed behaviour for missing events]`; response still carries no field beyond `state`, `eta` | automated: [CONFIRM: unit framework] | FM-3 · FM-2 |
| TC-7 | Integration | Router to handler, flag on, no session: status is visible | `order_status_self_serve` on; unauthenticated request for a known `order_ref` | 200 with body `{state, eta}` | automated: [CONFIRM: integration framework] | REQ-1 |
| TC-8 | Integration | Router with the flag off (its default) | `order_status_self_serve` off; unauthenticated request for a known `order_ref` | `[CONFIRM: flag-off response]`; no order data; the "requests while flag off" signal increments by one | automated: [CONFIRM: integration framework] | FM-6 |
| TC-9 | Integration | A request with an invalid or expired session is treated as unauthenticated | Flag on; request with a forged or expired session token | Body is `{state, eta}` only; no field that an authenticated view would add | automated: [CONFIRM: integration framework] | REQ-2 · FM-2 |
| TC-10 | Integration | Migration 0431 applies, reverts and re-applies cleanly | Test database at the pre-0431 schema with synthetic orders `[CONFIRM: test database]` | After up: schema has the new state column(s); after down: schema matches pre-0431 and existing rows are intact; after re-up: same as the first up | automated: [CONFIRM: migration test job] | FM-5 |
| TC-11 | Integration | A request for an unrecognised `order_ref` registers in the detection signal | Flag on; request for a ref that was never sent | Rejected as in TC-2; the unrecognised-ref rate signal counts the request | automated: [CONFIRM: integration framework] | FM-1 |
| TC-12 | Integration | The response-field check log catches an extra field | Test double makes the handler return `{state, eta, email}` | Response-field check log records the violation `[CONFIRM: whether the field is also stripped before it reaches the client]` | automated: [CONFIRM: integration framework] | FM-2 |
| TC-13 | Contract / API | The 200 response matches the contract of exactly `{state, eta}` | Contract schema with no additional properties allowed `[CONFIRM: schema location]` | A live or recorded response validates | automated: [CONFIRM: contract test job] | REQ-1 · REQ-2 |
| TC-14 | Contract / API | A response that carries any third field fails the contract (negative shadow of TC-13) | Recorded response with an added field (for example `email`) | Contract test fails | automated: [CONFIRM: contract test job] | REQ-2 · FM-2 |
| TC-15 | Contract / API | The error response for an unrecognised or malformed ref follows its contract and leaks nothing | Unknown ref; malformed ref | Status and body match `[CONFIRM: error contract]`; body carries no order data and no personal data | automated: [CONFIRM: contract test job] | FM-1 · REQ-2 |
| TC-16 | Contract / API | The archived response stays inside `{state, eta}` | Recorded response for an order beyond the archive window | Validates against the TC-13 schema; no archive-specific field | automated: [CONFIRM: contract test job] | FM-4 · EC-1 · FM-2 |
| TC-17 | Contract / API | Consumer contract for DEP-1 status events from Checkout, including a negative case | Sample events in Checkout's format `[CONFIRM: event schema from Checkout]`; one event with a required field missing | Valid events parse into `state`/`eta`; the malformed event is rejected or handled per `[CONFIRM: design]`, never surfaced as a status | automated: [CONFIRM: contract test job] | FM-3 |
| TC-18 | End-to-end / smoke | A customer opens the status URL without logging in and sees the status | Flag on in `[CONFIRM: environment]`; synthetic order with a status event; logged-out browser | Page shows the order's state and eta | automated: [CONFIRM: e2e framework] | REQ-1 |
| TC-19 | End-to-end / smoke | The logged-out status page shows no personal data | As TC-18; inspect the rendered page and the network response | Only `state` and `eta` appear in the response; no name, email or address on the page | automated: [CONFIRM: e2e framework] | REQ-2 · FM-2 |
| TC-20 | End-to-end / smoke | The same URL with the flag off (negative shadow of TC-18) | Flag off in `[CONFIRM: environment]`; same URL as TC-18 | `[CONFIRM: flag-off page]`; no order data | automated: [CONFIRM: e2e framework] | FM-6 |
| TC-21 | End-to-end / smoke | An archived order shows the archived message | Synthetic order beyond `[CONFIRM: archive cutoff]` in `[CONFIRM: environment]` | Page shows the archived message; no state or eta from the old order unless the design says otherwise `[CONFIRM]` | automated: [CONFIRM: e2e framework] | FM-4 · EC-1 |
| TC-22 | Non-functional / failure injection | Fault: DEP-1 status events stop arriving, or arrive late, for one order | In `[CONFIRM: environment]`, hold back that order's events for `[CONFIRM: delay]` | The newest-event age signal for the order rises; response per `[CONFIRM: stale-status behaviour]` with fields still only `state`, `eta` | manual: pause or delay the Checkout event feed for one synthetic order, request its status, read the newest-event age signal | FM-3 |
| TC-23 | Non-functional / failure injection | Fault: migration 0431 partial write (process killed mid-apply) | Test database copy with synthetic orders `[CONFIRM: test database]` | The migration log records the failure; route error rate rises if the route is hit; the down migration returns the schema to pre-0431 `[CONFIRM: down path from a partial state]` | manual: start 0431, kill the process mid-apply, check the migration log, hit the route, run down, compare the schema | FM-5 |
| TC-24 | Non-functional / failure injection | Fault: flag flipped off while status links are already in sent emails | Flag on with traffic replaying known status URLs; flip `order_status_self_serve` off mid-run | The "requests while flag off" signal rises; every request after the flip gets `[CONFIRM: flag-off response]`; no request returns order data after the flip | manual: run a URL replay script, flip the flag, read the signal and sample the responses | FM-6 |
| TC-25 | Non-functional / failure injection | Fault: burst of requests for `order_ref`s the requester was not sent | Replay script sending `[CONFIRM: request count]` unrecognised or other-customer refs | The unrecognised-ref rate signal rises `[CONFIRM: alert threshold from the design]`; no response returns another customer's order data | manual: run the replay script, watch the unrecognised-ref rate, sample the responses | FM-1 · REQ-2 |
| TC-26 | Non-functional / failure injection | Fault: a build whose handler emits an extra response field | Non-production build with a test-only fault switch that adds a field `[CONFIRM: environment]` | The response-field check log records each violating response `[CONFIRM: alert wiring]` | manual: deploy the fault build, request a status, read the response-field check log | FM-2 |

## Coverage notes

- No `AC-n` were supplied. The matrix traces to `REQ-1`, `REQ-2`, `EC-1` and `FM-1`..`FM-6`. Each `AC-n` should map to a `TC-n` once the stories are pasted.
- Every requirement and failure mode from the input has at least one case: REQ-1 (TC-1, TC-2, TC-7, TC-13, TC-18); REQ-2 (TC-3, TC-9, TC-13, TC-14, TC-15, TC-19, TC-25); EC-1 / FM-4 (TC-4, TC-5, TC-16, TC-21); FM-1 (TC-2, TC-11, TC-15, TC-25); FM-2 (TC-3, TC-6, TC-9, TC-12, TC-14, TC-16, TC-19, TC-26); FM-3 (TC-6, TC-17, TC-22); FM-5 (TC-10, TC-23); FM-6 (TC-8, TC-20, TC-24).
- Automation surface was not supplied, so every `automated:` framework or job is `[CONFIRM]`. If a layer has no framework today, its cases become `manual:` steps, not gaps.
- Environment constraints were not supplied. End-to-end and failure-injection cases run in `[CONFIRM: environment]`. No production end-to-end case is planned.
- The real email-to-status path is not covered end to end. It depends on DEP-2 (Email template slot, owning team Notifications, status not-started, blocks MS-3). TC-18 and TC-24 use the URL directly. Add a case once DEP-2 lands.
- Load and performance are not covered: no perf environment or target was supplied `[CONFIRM: perf environment and target]`. No latency or throughput number is asserted anywhere.
- No thresholds are asserted. The archive cutoff, error codes, alert thresholds and event delay are all `[CONFIRM]`, because the inputs do not give them.
- Security testing beyond FM-1 and FM-2 (rate limiting, ref guessability) is not covered because no threat model (`TM-n`) was supplied. The accessibility of the status page is not covered because no `A11Y-n` were supplied.
- The chatbot is a PRD non-goal and is not tested.
- The code was not read. Expected behaviour for missing events, the flag-off response, the archived state and the error contract come from the design or are `[CONFIRM]`. Nothing here describes the code from memory.

Proposals for the design (not numbered here; `FM-n` are minted in `sde/technical-design-and-breakdown`):

- Candidate failure mode: the flag flips during a single in-flight request (a read half-served under each flag state). TC-24 partly exercises it.
- Design question: the response is fixed to `{state, eta}`, so "archived" (EC-1), "stale" (FM-3) and "no events yet" must each be expressed as a `state` value. Please name those values so TC-4, TC-6, TC-16 and TC-22 can assert them.
- Candidate failure mode: error responses as a personal-data path (an error body that echoes order details). TC-15 covers it as a contract case today.

## Import target
Jira — the QA / test checklist.
Also: the Test matrix pastes into the PR's test-plan section.
