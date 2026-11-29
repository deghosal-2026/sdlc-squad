# Decision: Guest self-serve order status via GET /status/{order_ref}

Kit 0.1.3 · Skill sde/record-decision · Schema decision-record@0.1.3

> Status: Proposed · Date: [CONFIRM: date] · Owner: [CONFIRM: name] · Deciders: [CONFIRM: names]

## Context
- REQ-1 (PRD paste): A customer can see an order's status without logging in.
- REQ-2 (PRD paste): No personal data is shown without authentication.
- Non-goal (PRD paste): The chatbot (marketing ask, parked this phase).
- Why now (input): support received 412 "where is my order" tickets last month [source: queue export]; 65% of order-tracking page visits are logged out [source: tracking analytics export].
- Constraint (PRD paste): Flag `order_status_self_serve`, default off.

## Decision
Guests see an order's status without logging in, through the route `GET /status/{order_ref}`, which returns `{state, eta}` and nothing else, behind the flag `order_status_self_serve`, default off.

## Consequences
- Easier: a logged-out guest can see an order's status (REQ-1). The response carries only `{state, eta}`, so no personal data is shown without authentication (REQ-2).
- Harder: how the status link proves the guest may see the order is not agreed [CONFIRM: guest-access mechanism, the design's open question].
- Follow-ups: Design §Rollback (verbatim):
  1. Flag `order_status_self_serve` off.
  2. Reverse migration 0431.
  3. Purge the status cache (`[CONFIRM: cache name]`).
- Rollback does not undo status emails already sent.

## Alternatives considered
| Option | Why not |
|---|---|
| Show status only after login | Fails REQ-1 (design alternative). |
| The chatbot | Non-goal: parked this phase (PRD paste). |

## Handoff
To: sde/technical-design-and-breakdown (acts on the choice) · Carries: REQ-1, REQ-2 · Open: [CONFIRM: guest-access mechanism, the design's open question] · [CONFIRM: cache name] · [CONFIRM: date] · [CONFIRM: name] · [CONFIRM: names]

## Import target
Confluence — the decision log.
