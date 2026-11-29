# PRD: order-status self-service (Meridian Outfitters)

> Status: Draft · Owner: Rina Shah · Last updated: 2026-11-30 ·
> Reviewers: [CONFIRM: names]

## Problem & context
Customers cannot see where their order is without logging in [source: user problem statement]. Meridian Outfitters is a fictional online outdoor-gear retailer [source: user].

Evidence:

- 412 "where is my order" tickets last month [source: support queue export, pasted].
- 65% of order-tracking page visits are logged out [source: tracking analytics export, pasted].
- TH-1 The login wall stops customers seeing their order: 4 of 5 interviews (P-1, P-3, P-4, P-5), signal (P-5 episode [CONFIRM]) [source: customer-discovery-and-synthesis].
- TH-2 The email link leads to a login page: 2 of 5 interviews (P-3, P-5), signal only if P-5's episode is confirmed [CONFIRM: P-5 verbatim] [source: customer-discovery-and-synthesis].

Quotes [source: customer-discovery-and-synthesis]:

- QT-1, P-1: "I had to log in just to see if it shipped."
- QT-2, P-2: "I don't want to chat, I want the tracking number."
- QT-3, P-3: "The email link sent me to a login page."
- QT-4, P-4: "I called because the page showed nothing without an account."

## Target users
Customers who want to check an order's status while logged out: 65% of order-tracking page visits are logged out [source: tracking analytics export]. What they do today instead: log in just to see whether the order shipped (QT-1), or call support because the page shows nothing without an account (QT-4). Some arrive from the email link and land on a login page (QT-3, TH-2).

## Goals
- **G-1** Cut order-status tickets per month (M-1), down from 412/month [source: support queue export]; target [CONFIRM: target — not agreed yet].

## Non-goals
- **Chatbot (marketing ask).** Parked this phase: the problem is status visibility, not conversation [source: user]. QT-2 ("I don't want to chat, I want the tracking number.") points the same way.

## User journeys
| Step | User action | System behavior | Notes |
|---|---|---|---|
| 1 | Customer, logged out, opens the order-status link in the order email | Shows the order's status with no login prompt and no personal data | REQ-1, REQ-2; QT-3, TH-2; email link per MS-2 |

**System flow.** The status shown comes from the order-status events Checkout emits (MS-1); the guest email carrying the status link is Notifications' template (MS-2) [source: program roadmap]. How a logged-out visitor who lands on the tracking page without the email link identifies their order is not described in the input (Q-4).

## Requirements
### Functional
- **REQ-1** A customer can see an order's status without logging in: opening the order-status view while logged out shows the order's status, with no login prompt [source: user, "What we need"; TH-1, QT-1, QT-4].
- **REQ-3** An order older than the archive window shows an "archived" message instead of its status when viewed logged out. Archive window: [CONFIRM: archive window — not confirmed yet] [source: user, "What we need"].

### Non-functional
- **REQ-2** Privacy: no personal data is shown without authentication; a logged-out view shows zero personal-data elements (guardrail M-3, threshold 0) [source: user, "What we need"; define-success-metrics]. Which fields count as personal data: [CONFIRM: personal-data elements] (Q-5).

## Edge cases
| ID | Trigger | Expected behavior |
|---|---|---|
| EC-1 | Logged-out customer views an order older than the archive window [CONFIRM: archive window] | Shows an "archived" message (REQ-3); no personal data shown (REQ-2) |

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Which carriers' tracking links are in scope? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | What is the archive window for REQ-3 and EC-1? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | What is the agreed G-1 target for order-status tickets per month? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | How does a logged-out visitor who reaches the tracking page without the email link identify their order? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | Which data elements count as personal data for REQ-2 and guardrail M-3? Candidate input for `sec/privacy-review`. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-6 | Is P-5's episode confirmed (verbatim) for TH-1 and TH-2? Until then TH-2 rests on P-3 alone. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-7 | Who are the reviewers for this PRD? | Rina Shah | [CONFIRM: date] |
| Q-8 | Are there edge cases beyond EC-1 (for example an order with no carrier tracking yet, or a cancelled order)? Proposals only; none are in the input. | [CONFIRM: owner] | [CONFIRM: date] |

## Rollout & metrics
**Flag.** `order_status_self_serve`, default off [source: user]. Ramp plan: [CONFIRM: ramp plan].

**Phasing** (milestones owned by the TPM; referenced from the program roadmap, no dates asserted here):

- MS-1 Checkout emits order-status events (Checkout owns order events).
- MS-2 guest email carries a status link (Notifications owns email templates).
- MS-3 launch, before the change freeze. Change-freeze date: [CONFIRM: date from the program roadmap].

The Order-Status squad builds the feature [source: user].

**Product metric** [source: define-success-metrics]:

- M-1 order-status tickets per month (north star), baseline 412 [source: queue export]; target [CONFIRM: target] (G-1).

**Guardrail that must not degrade** [source: define-success-metrics]:

- M-3 personal data shown without authentication, threshold 0.

The engineering metric belongs in the design (`sde/technical-design-and-breakdown`), not here.

## Import target
Confluence — the PRD page for this initiative.
