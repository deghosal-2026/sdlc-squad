# Decision: Guest order-status self-service via GET /status/{order_ref}

Kit 0.1.3 · Skill sde/record-decision · Schema decision-record@0.1.3

> Status: Proposed · Date: [CONFIRM: date] · Owner: [CONFIRM: name] · Deciders: [CONFIRM: names]

## Context

- REQ-1 (PRD paste): A customer can see an order's status without logging in. This is the requirement the decision serves.
- REQ-2 (PRD paste): No personal data is shown without authentication. The route returns only `{state, eta}`, so no personal data is in the response.
- Non-goal (PRD paste): the chatbot, parked this phase (marketing ask).
- Flag (PRD paste): `order_status_self_serve`, default off.
- Why now: support received 412 "where is my order" tickets last month [source: queue export]. 65% of order-tracking page visits are logged out [source: tracking analytics export].
- Open (design's open question): how the status link proves the guest may see the order is not agreed. [CONFIRM: guest-access mechanism]

## Decision

Guests see an order's status without logging in, through `GET /status/{order_ref}`, which returns `{state, eta}` and nothing else, behind the flag `order_status_self_serve`, default off.

## Consequences

Easier:
- A logged-out customer can see an order's status without an account (REQ-1).
- The route returns only `{state, eta}`, so no personal data is shown without authentication (REQ-2).

Harder and follow-ups:
- The guest-access mechanism is not agreed: [CONFIRM: guest-access mechanism].
- Rollback, design §Rollback (verbatim):
  1. Flag `order_status_self_serve` off.
  2. Reverse migration 0431.
  3. Purge the status cache ([CONFIRM: cache name]).
- Rollback does not undo status emails already sent.

## Alternatives considered

| Option | Why not |
|---|---|
| Show status only after login | Fails REQ-1. |
| The chatbot | Non-goal (PRD paste): parked this phase. |

## Handoff

To: [CONFIRM: role/skill that acts on the choice] · Carries: REQ-1, REQ-2 · Open: [CONFIRM: guest-access mechanism], [CONFIRM: cache name], [CONFIRM: date], [CONFIRM: name], [CONFIRM: names]

## Import target

Confluence — the decision log.
