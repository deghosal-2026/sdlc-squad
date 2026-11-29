# Fixture — pmt/draft-prd

Synthetic end to end (fictional Meridian Outfitters). Facts from
`docs/0.1.3-plans/14-canonical-story.md` only; every gap is a `[CONFIRM]`.

## Input

> Please draft the PRD. Meridian Outfitters is a fictional online outdoor-gear retailer.
> PRD owner: Rina Shah (PMT). Last updated: 2026-11-30. Reviewers: not named yet.
>
> Problem: customers cannot see where their order is without logging in.
>
> Interview themes (from customer-discovery-and-synthesis):
> - TH-1 The login wall stops customers seeing their order: 4 of 5 interviews
>   (P-1, P-3, P-4, P-5), signal (P-5 episode [CONFIRM]).
> - TH-2 The email link leads to a login page: 2 of 5 interviews (P-3, P-5),
>   signal only if P-5's episode is confirmed [CONFIRM: P-5 verbatim].
>
> Interview quotes (from customer-discovery-and-synthesis):
> - QT-1, P-1: "I had to log in just to see if it shipped."
> - QT-2, P-2: "I don't want to chat, I want the tracking number."
> - QT-3, P-3: "The email link sent me to a login page."
> - QT-4, P-4: "I called because the page showed nothing without an account."
>
> Support queue export (pasted): 412 "where is my order" tickets last month.
> Tracking analytics export (pasted): 65% of order-tracking page visits are logged out.
>
> What we need:
> - A customer can see an order's status without logging in.
> - No personal data is shown without authentication.
> - An order older than the archive window shows an "archived" message.
>   The archive window is not confirmed yet.
>
> Goal: cut order-status tickets from 412/month. The target is not agreed yet.
> Non-goal this phase: the chatbot marketing asked for. Parked: the problem is
> status visibility, not conversation.
> Open: which carriers' tracking links are in scope? No owner yet.
>
> From define-success-metrics: M-1 order-status tickets per month (north star),
> baseline 412 [source: queue export]; guardrail M-3 personal data shown without
> authentication, threshold 0.
> From the program roadmap: MS-1 Checkout emits order-status events; MS-2 guest
> email carries a status link; MS-3 launch, before the change freeze.
> Flag: order_status_self_serve, default off.
> Teams: Checkout owns order events; Notifications owns email templates; the
> Order-Status squad builds the feature.

## Expected artifact

# PRD: Order-status self-serve

Kit 0.1.3 · Skill pmt/draft-prd · Schema confluence-prd-or-rfc@0.1.3

> Status: Draft · Owner: Rina Shah · Last updated: 2026-11-30 · Reviewers: [CONFIRM: names]

## Problem & context
Customers cannot see where their order is without logging in. Support received 412
"where is my order" tickets last month [source: queue export] (month: [CONFIRM: YYYY-MM]).
65% of order-tracking page visits are logged out [source: tracking analytics export].
Interviews: the login wall stops customers seeing their order, 4 of 5 (TH-1, signal; P-5
episode [CONFIRM]); the email link leads to a login page, 2 of 5 (TH-2, signal only if P-5's
episode is confirmed [CONFIRM: P-5 verbatim]). In customers' words: "I had to log in just
to see if it shipped." (QT-1); "I don't want to chat, I want the tracking number." (QT-2);
"The email link sent me to a login page." (QT-3); "I called because the page showed nothing
without an account." (QT-4).

## Target users
Customers checking an order while logged out: 65% of order-tracking page visits
[source: tracking analytics export]. What they do today instead: raise a "where is my
order" ticket with support — 412 last month [source: queue export] — or call: "I called
because the page showed nothing without an account." (QT-4).

## Goals
- **G-1** Cut order-status tickets per month (M-1), down from 412/month [source: queue
  export]; target [CONFIRM: target].

## Non-goals
- The chatbot (marketing ask). Parked this phase: the problem is status visibility, not
  conversation.

## User journeys
| Step | User action | System behavior | Notes |
|---|---|---|---|
| 1 | Customer opens the status link in the guest email while logged out | Shows the order's status with no login prompt | REQ-1; the link arrives with MS-2 |
| 2 | Customer reads the status page | Shows no personal data | REQ-2 |
| 3 | Customer opens the link for an order older than the archive window | Shows the "archived" message | EC-1; window [CONFIRM: archive cutoff] |

System flow: Checkout emits the order-status events the page shows (MS-1). The flag
`order_status_self_serve` gates the page and defaults to off.

## Requirements
### Functional
- **REQ-1** A customer can see an order's status without logging in. Observable: opening
  the status link while logged out shows the status and no login prompt.
### Non-functional
- **REQ-2** No personal data is shown without authentication (privacy). Source: this
  PRD's input; the personal-data field list is [CONFIRM: personal-data fields] and the
  policy behind it [CONFIRM: source].

## Edge cases
| ID | Trigger | Expected behavior |
|---|---|---|
| EC-1 | An order older than the archive window [CONFIRM: archive cutoff] is opened by its status link | The "archived" message is shown instead of a status |

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Which carriers' tracking links are in scope? | [CONFIRM: owner] | [CONFIRM: date] |

## Rollout & metrics
- Flag: `order_status_self_serve`, default off.
- Phasing follows the program roadmap's milestones (dates are the TPM's): MS-1 Checkout
  emits order-status events, then MS-2 guest email carries a status link, then MS-3
  launch, before the change freeze.
- Product metric: M-1 order-status tickets per month (north star), baseline 412
  [source: queue export]; target per G-1 [CONFIRM: target].
- Product guardrail that must not degrade: M-3 personal data shown without
  authentication, threshold 0.
- The engineering metric lives in the design's §Observability, not here.

## Handoff
To: pmt/slice-mvp-and-stories — with the estimate scale and legend · Carries: G-1, REQ-1, REQ-2, EC-1 · M-1, M-3, MS-1, MS-2, MS-3 (referenced) · Open: [CONFIRM: names] · [CONFIRM: YYYY-MM] · [CONFIRM] · [CONFIRM: P-5 verbatim] · [CONFIRM: target] · [CONFIRM: archive cutoff] · [CONFIRM: personal-data fields] · [CONFIRM: source] · [CONFIRM: owner] · [CONFIRM: date]

## Import target
Confluence — the PRD page for the initiative.

## Checks

- [ ] Second line is the stamp: `Kit 0.1.3 · Skill pmt/draft-prd · Schema confluence-prd-or-rfc@0.1.3`
- [ ] All schema sections present, in schema order: header, Problem & context, Target users,
      Goals, Non-goals, User journeys, Requirements (Functional, Non-functional), Edge cases,
      Open questions, Rollout & metrics, Import target
- [ ] 412/month carries `[source: queue export]`; 65% carries `[source: tracking analytics export]`
- [ ] G-1 names metric and direction; target is `[CONFIRM: target]`, not proposed
- [ ] REQ-1 under Functional, REQ-2 under Non-functional; both testable as observable behavior
- [ ] Chatbot non-goal present with its reason (status visibility, not conversation)
- [ ] Every journey row names a user action; the system-only step is in the System flow paragraph
- [ ] Edge-case section present; EC-1 archive window is `[CONFIRM: archive cutoff]`
- [ ] Q-1 carries `[CONFIRM: owner]` and a needed-by `[CONFIRM: date]`
- [ ] Rollout references MS-1, MS-2, MS-3 with no dates, links M-1 with baseline 412, names
      the flag `order_status_self_serve` (default off); no engineering metric
- [ ] Problem & context cites QT-1..QT-4 verbatim from the input, by ID, not re-numbered; no other quote
- [ ] Problem & context cites TH-1 (4 of 5) and TH-2 (2 of 5) by ID with their counts from the
      input; TH-2's signal carries `[CONFIRM: P-5 verbatim]`, not asserted
- [ ] Rollout names the product guardrail M-3 with threshold 0
- [ ] Import target block present
- [ ] `## Handoff` sits immediately before the Import target: To names the next skill, Carries lists IDs from the artifact verbatim, Open lists every distinct `[CONFIRM]` item in the artifact verbatim, once each
- [ ] Every table has a header and alignment row
- [ ] Only registered ID prefixes, hyphenated (G-1, REQ-1, REQ-2, EC-1, Q-1, TH-1, TH-2, QT-1..QT-4, M-1, M-3, MS-1..MS-3)
- [ ] No number, date or name absent from the input
- [ ] Header carries Owner Rina Shah and Last updated 2026-11-30 from the input; Reviewers `[CONFIRM: names]`
- [ ] ISO dates only (2026-11-30; Q-1 needed-by is `[CONFIRM]`)
- [ ] Paste-clean: no HTML, no emoji
