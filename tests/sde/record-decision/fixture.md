# Fixture — sde/record-decision

Synthetic end to end. Input facts come only from `docs/0.1.3-plans/14-canonical-story.md`
(PRD facts, design facts, the SEC evidence's status link); anything the input lacks is
`[CONFIRM]` in the artifact.

## Input

> Record this decision: guests see an order's status without logging in, through the route
> `GET /status/{order_ref}`, which returns `{state, eta}` and nothing else, behind the flag
> `order_status_self_serve`, default off. The choice is taken.
>
> Requirement (PRD paste):
> - REQ-1: A customer can see an order's status without logging in.
> - REQ-2: No personal data is shown without authentication.
> - Non-goal: the chatbot (marketing ask, parked this phase).
> - Flag: `order_status_self_serve`, default off.
>
> Why now: support received 412 "where is my order" tickets last month [source: queue
> export]; 65% of order-tracking page visits are logged out [source: tracking analytics
> export].
>
> Alternatives from the design: show status only after login (fails REQ-1); the chatbot
> (non-goal, parked this phase).
>
> Design §Rollback (verbatim):
> 1. Flag `order_status_self_serve` off.
> 2. Reverse migration 0431.
> 3. Purge the status cache (`[CONFIRM: cache name]`).
>
> It does **not** undo: status emails already sent.
>
> Open: how the status link proves the guest may see the order is not agreed (the design's
> open question on the guest-access mechanism).
>
> Owner, deciders and date: not supplied. ADRs live in the Confluence decision log.

## Expected artifact

# Decision: guest order status without login, `{state, eta}` only, behind a default-off flag

Kit 0.1.3 · Skill sde/record-decision · Schema decision-record@0.1.3

> Status: Proposed · Date: [CONFIRM: date] · Owner: [CONFIRM: name] · Deciders: [CONFIRM: names]

## Context
- Why now: support received 412 "where is my order" tickets last month [source: queue
  export], and 65% of order-tracking page visits are logged out [source: tracking analytics
  export].
- REQ-1 requires that a customer can see an order's status without logging in (PRD).
- REQ-2 requires that no personal data is shown without authentication (PRD).
- The chatbot is a non-goal, parked this phase (PRD).
- The PRD names the flag `order_status_self_serve`, default off.

## Decision
Guests see an order's status without logging in through `GET /status/{order_ref}`, which
returns `{state, eta}` and nothing else, behind the flag `order_status_self_serve`, default
off.

## Consequences
- Easier: the design's §Rollback undoes the guest path, starting with the flag:
  1. Flag `order_status_self_serve` off.
  2. Reverse migration 0431.
  3. Purge the status cache (`[CONFIRM: cache name]`).

  It does **not** undo: status emails already sent.
- Harder: every guest response must carry `{state, eta}` and no other field (REQ-2).
- Follow-up: how the status link proves the guest may see the order is not agreed
  ([CONFIRM: guest-access mechanism]); it is a separate decision and a separate record.

## Alternatives considered
| Option | Why not |
|---|---|
| Show status only after login | Fails REQ-1 |
| The chatbot | Non-goal, parked this phase |

## Handoff
To: sde/technical-design-and-breakdown — this record · Carries: REQ-1, REQ-2 (referenced) · Open: [CONFIRM: date], [CONFIRM: name], [CONFIRM: names], [CONFIRM: cache name], [CONFIRM: guest-access mechanism]

## Import target
Confluence — the decision log.

## Checks

- [ ] Second line is the stamp: `Kit 0.1.3 · Skill sde/record-decision · Schema decision-record@0.1.3`
- [ ] One decision only; the guest-access mechanism is a follow-up, not decided here
- [ ] Headings in schema order, verbatim: Context · Decision · Consequences · Alternatives considered · Import target
- [ ] No Options table (not a costed scope cut)
- [ ] Status `Proposed`; Date, Owner and Deciders `[CONFIRM]` (none supplied)
- [ ] Decision is one or two sentences and states the choice the input names
- [ ] Every Context force names its source (REQ-1, REQ-2, PRD, queue export, tracking analytics export)
- [ ] Response fields are `{state, eta}` only
- [ ] Rollback copied verbatim from the input: three ordered steps, then what it does **not** undo (status emails already sent)
- [ ] Every alternative is from the input, each with its reason; none added
- [ ] Sum: none (412 and 65% are quoted, not computed)
- [ ] `## Handoff` line before the Import target; Open lists every `[CONFIRM]` marker verbatim
- [ ] Paste-clean: no HTML, no emoji
- [ ] Import target block present, verbatim, one destination
- [ ] Every table has a header and alignment row, columns per the Output skeleton
- [ ] Only registered ID prefixes, hyphenated (REQ-1, REQ-2)
- [ ] No number, date or name absent from the input; no consequence the input does not support
- [ ] ISO dates only
