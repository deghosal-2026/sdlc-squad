# Test plan — order-status self-service

Kit 0.1.3 · Skill sde/generate-test-ideas-and-cases · Schema test-plan-and-cases@0.1.3

> Scope: order-status self-service — `GET /status/{order_ref}` (router `services/checkout/status/router.py`, function `get_status` in `services/checkout/status/handler.py`), REQ-1, REQ-2, EC-1, FM-1 to FM-6, flag `order_status_self_serve`, migration `migrations/0431_add_state.py` · Out of scope: the chatbot (non-goal, parked this phase); the email template slot (DEP-2, owned by Notifications, not part of this design); load and performance testing [CONFIRM: perf environment]

## Test matrix
| ID | Layer | Scenario | Preconditions / input | Expected result | Verification | Serves |
|---|---|---|---|---|---|---|
| TC-1 | Unit | `get_status` returns the status for an `order_ref` the requester was sent | Valid `order_ref` the requester was sent; handler as named in the design | Response has `state` and `eta`, and no other field | automated: [CONFIRM: framework or job] | REQ-1 |
| TC-2 | Unit | `get_status` for an `order_ref` the requester was not sent | `order_ref` not sent to the requester | Request rejected with [CONFIRM: status code]; no `state` or `eta` returned | automated: [CONFIRM: framework or job] | FM-1 |
| TC-3 | Unit | Order older than the archive window | Order past [CONFIRM: archive cutoff] | Archived message [CONFIRM: archived message text] | automated: [CONFIRM: framework or job] | EC-1, FM-4 |
| TC-4 | Integration | `GET /status/{order_ref}` through router to handler, no session, valid sent ref | Router as named in the design; flag `order_status_self_serve` on | HTTP [CONFIRM: status code] with `state` and `eta` | automated: [CONFIRM: framework or job] | REQ-1 |
| TC-5 | Integration | Unauthenticated request: response carries no field other than `state` and `eta` | No session; order record that holds personal data | Response has only `state` and `eta` | automated: [CONFIRM: framework or job] | REQ-2, FM-2 |
| TC-6 | Integration | Flag `order_status_self_serve` off | Flag at its default (off); valid sent ref | Route returns [CONFIRM: status code]; no status shown | automated: [CONFIRM: framework or job] | FM-6 |
| TC-7 | Integration | Migration 0431 applies and then reverses on a copy of the schema | Schema before 0431 | Applies cleanly; reversal restores the prior schema | automated: [CONFIRM: framework or job] | FM-5 |
| TC-8 | Contract / API | `GET /status/{order_ref}` response matches its schema | Valid sent ref | Body has exactly `state` and `eta` | automated: [CONFIRM: framework or job] | REQ-2, FM-2 |
| TC-9 | Contract / API | Response with any extra field fails the schema test | Fixture with an extra personal-data field added | Schema test fails | automated: [CONFIRM: framework or job] | FM-2 |
| TC-10 | End-to-end / smoke | Guest opens a status link from a sent email and sees `state` and `eta` without logging in | Staging [CONFIRM: environment]; flag on; sent link | Status shown; no login prompt | automated: [CONFIRM: framework or job] | REQ-1 |
| TC-11 | End-to-end / smoke | Link carrying an `order_ref` not sent to the browser shows no status | Staging [CONFIRM: environment]; altered ref in the link | Request rejected with [CONFIRM: status code]; no status shown | automated: [CONFIRM: framework or job] | FM-1 |
| TC-12 | End-to-end / smoke | Link for an order past the archive window | Staging [CONFIRM: environment]; order older than [CONFIRM: archive cutoff] | Archived message [CONFIRM: archived message text] | automated: [CONFIRM: framework or job] | EC-1 |
| TC-13 | Non-functional / failure injection | DEP-1 status events missing for one order (inject: withhold Checkout events for that order) | Order with no events from Checkout | [CONFIRM: missing-event response]; detection: newest-event age per order, threshold [CONFIRM: threshold] | manual: [CONFIRM: steps] | FM-3 |
| TC-14 | Non-functional / failure injection | Migration 0431 fails partway (inject: stop the migration at [CONFIRM: kill point]) | Staging copy before 0431 | Migration log records the failure; reversal restores the prior schema; route error rate observed | manual: [CONFIRM: steps] | FM-5 |
| TC-15 | Non-functional / failure injection | Flag `order_status_self_serve` flipped off mid-read (inject: flip the flag during an in-flight request) | Flag on; request in flight | [CONFIRM: flag-flip response] | manual: [CONFIRM: steps] | FM-6 |

## Coverage notes

- Code not read: the router and handler are named only in the pasted design. No code was pasted, so every expected result follows the design text, not the code. [CONFIRM: framework or job] applies to every automated cell because no automation surface was supplied.
- No AC-n was supplied, so no case traces to an acceptance criterion. [CONFIRM: AC-n from pmt/slice-mvp-and-stories]
- Not covered: load and performance. Not in the input. [CONFIRM: perf environment]
- Not covered: the chatbot. Non-goal, parked this phase (per the input).
- Not covered: the email template slot (DEP-2, Notifications, status not-started, blocks MS-3). Another team owns it and the design does not depend on it for these cases.
- DEP-1 scope: TC-13 tests only the missing or late case on our side. The Checkout event contract itself is not verified. [CONFIRM: DEP-1 event contract]
- The "sent to requester" check behind FM-1 is not described in the design. TC-2 and TC-11 assume it exists. [CONFIRM: ref binding to requester]
- Environment for TC-10, TC-11, TC-12 and TC-14 (staging or other) is not supplied. [CONFIRM: environment]
- Negative shadows (happy path to failure path): TC-1 to TC-2; TC-4 to TC-6; TC-8 to TC-9; TC-10 to TC-11; TC-7 to TC-14. TC-3 (archived) shadows the normal path TC-1; TC-12 shadows the normal path TC-10.
- Expected results carry no numbers the input does not give. Status codes, the archive cutoff, the alert threshold and the archived message wording are all [CONFIRM].
- The input holds no customer personal data, so no redaction question is needed.
- Questions for the user (up to 3, before running anything):
  1. Which test frameworks and CI jobs exist today, per layer?
  2. What cannot run end-to-end here (environment, cost, flake), so it goes to coverage notes rather than being guessed?
  3. Is there an AC-n list to trace to, from pmt/slice-mvp-and-stories?

## Handoff
To: sde/pr-plan-and-rollback-notes · Carries: TC-1, TC-2, TC-3, TC-4, TC-5, TC-6, TC-7, TC-8, TC-9, TC-10, TC-11, TC-12, TC-13, TC-14, TC-15 · Open: [CONFIRM: framework or job]; [CONFIRM: status code]; [CONFIRM: archive cutoff]; [CONFIRM: archived message text]; [CONFIRM: missing-event response]; [CONFIRM: flag-flip response]; [CONFIRM: steps]; [CONFIRM: kill point]; [CONFIRM: threshold]; [CONFIRM: ref binding to requester]; [CONFIRM: DEP-1 event contract]; [CONFIRM: environment]; [CONFIRM: AC-n from pmt/slice-mvp-and-stories]; [CONFIRM: perf environment]

## Import target
Jira — the QA / test checklist.
Also: the Test matrix pastes into the PR's test-plan section.
