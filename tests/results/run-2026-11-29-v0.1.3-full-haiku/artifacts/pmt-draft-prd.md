# PRD: order-status self-service
Kit 0.1.3 · Skill pmt/draft-prd · Schema confluence-prd-or-rfc@0.1.3

> Status: Draft · Owner: Rina Shah (PMT) · Last updated: 2026-11-30 · Reviewers: [CONFIRM: reviewers]

## Problem & context

Customers cannot see where their order is without logging in.

- Support volume: 412 "where is my order" tickets last month [source: support queue export, pasted].
- Logged-out share: 65% of order-tracking page visits are logged out [source: tracking analytics export, pasted].
- TH-1, "The login wall stops customers seeing their order": 4 of 5 interviews (P-1, P-3, P-4, P-5). The P-5 episode is [CONFIRM: P-5 episode].
- TH-2, "The email link leads to a login page": 2 of 5 interviews (P-3, P-5). The P-5 part depends on [CONFIRM: P-5 verbatim].

Verbatim quotes:

- QT-1 (P-1): "I had to log in just to see if it shipped."
- QT-2 (P-2): "I don't want to chat, I want the tracking number."
- QT-3 (P-3): "The email link sent me to a login page."
- QT-4 (P-4): "I called because the page showed nothing without an account."

## Target users

Logged-out customers checking an order. They make up 65% of order-tracking page visits [source: tracking analytics export, pasted]. Today they log in to see whether an order shipped (QT-1), call because the page shows nothing without an account (QT-4), or follow the email link to a login page (QT-3, TH-2).

## Goals

- **G-1** Cut order-status tickets from the 412/month baseline [source: support queue export, pasted] to [CONFIRM: target]. Metric M-1, direction down.

## Non-goals

- Chatbot. Marketing asked for one. It is out of scope this phase and parked, because the problem is status visibility, not conversation. P-2 says: "I don't want to chat, I want the tracking number." (QT-2)

## User journeys

| Step | User action | System behavior | Notes |
|---|---|---|---|
| 1 | Opens the order-tracking page or the status link from the guest email, logged out | Shows the order's status with no login prompt (REQ-1) | Today the page requires login (QT-1, QT-4). Guest email status link: MS-2 |
| 2 | Opens the status link for an order older than the archive window, logged out | Shows an "archived" message (REQ-3, EC-1) | Archive window: [CONFIRM: archive window] |

System flow: Checkout emits order-status events (MS-1). The guest email carries the status link (MS-2). Notifications owns the email templates. The Order-Status squad builds the feature. How the status view gets order data: [CONFIRM: order data source].

## Requirements

### Functional
- **REQ-1** A logged-out customer who opens an order's status link sees that order's status, with no login prompt.
- **REQ-3** An order older than [CONFIRM: archive window] opens to an "archived" message.

### Non-functional
- **REQ-2** Logged out, no personal data is shown. Which fields count as personal data: [CONFIRM: personal data fields]. Source: the user need "No personal data is shown without authentication"; guardrail M-3, threshold 0.

## Edge cases

| ID | Trigger | Expected behavior |
|---|---|---|
| EC-1 | Order older than [CONFIRM: archive window] | Shows an "archived" message (REQ-3) |

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Which carriers' tracking links are in scope? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | What is the archive window: how old must an order be before it shows the "archived" message? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | What is the target for order-status tickets (G-1)? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | What is P-5's episode and verbatim? TH-1 and TH-2 depend on it. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | How does a logged-out customer identify their order? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-6 | Which fields count as personal data for REQ-2? | [CONFIRM: owner] | [CONFIRM: date] |

## Rollout & metrics

- Flag: `order_status_self_serve`, default off.
- Milestones (owned by the TPM; no dates asserted here): MS-1 Checkout emits order-status events; MS-2 guest email carries a status link; MS-3 launch, before the change freeze.
- Product metric: M-1 order-status tickets per month (north star), baseline 412 [source: support queue export, pasted]; target [CONFIRM: target].
- Guardrail, must not degrade: M-3 personal data shown without authentication, threshold 0.
- The engineering metric belongs in the design, not here.
- Teams: Checkout owns order events. Notifications owns email templates. The Order-Status squad builds the feature.

## Handoff

To: tpm/program-roadmap-and-deps (milestones) · uxd/design-flows-and-specs (flows) · pmt/slice-mvp-and-stories (stories) · Carries: REQ-1, REQ-2, REQ-3, G-1, EC-1, M-1, M-3 · Open: [CONFIRM: archive window], [CONFIRM: target], [CONFIRM: personal data fields], [CONFIRM: P-5 episode], [CONFIRM: P-5 verbatim], [CONFIRM: order data source], [CONFIRM: owner], [CONFIRM: date], [CONFIRM: reviewers]

## Import target

Confluence — the PRD page for this initiative.
