# PRD: order status without login

Kit 0.1.3 · Skill pmt/draft-prd · Schema confluence-prd-or-rfc@0.1.3

> Status: Draft · Owner: Rina Shah · Last updated: 2026-11-30 · Reviewers: [CONFIRM: names]

## Problem & context

Customers cannot see where their order is without logging in.

- 412 "where is my order" tickets last month [source: support queue export, pasted].
- 65% of order-tracking page visits are logged out [source: tracking analytics export, pasted].
- TH-1: The login wall stops customers seeing their order. 4 of 5 interviews (P-1, P-3, P-4, P-5). P-5's episode is [CONFIRM: P-5 episode].
- TH-2: The email link leads to a login page. 2 of 5 interviews (P-3, P-5). It counts as signal only if P-5's episode is confirmed [CONFIRM: P-5 verbatim].

Verbatim quotes:

- QT-1 (P-1): "I had to log in just to see if it shipped."
- QT-2 (P-2): "I don't want to chat, I want the tracking number."
- QT-3 (P-3): "The email link sent me to a login page."
- QT-4 (P-4): "I called because the page showed nothing without an account."

## Target users

Customers who want to know where an order is while logged out. Today they log in just to see whether it shipped (QT-1), call because the page shows nothing without an account (QT-4), or follow the email link and land on a login page (QT-3). 65% of order-tracking visits are logged out [source: tracking analytics export, pasted].

## Goals

- **G-1** Cut order-status tickets from 412 per month [source: support queue export, pasted], measured by M-1 (order-status tickets per month, north star). Direction: down. Target: [CONFIRM: target].

## Non-goals

- Chatbot, the conversational assistant marketing asked for. Parked for this phase: the problem is status visibility, not conversation (QT-2).

## User journeys

| Step | User action | System behavior | Notes |
|---|---|---|---|
| 1 | Opens the order-status link from the order email, logged out | Shows the order's status with no login prompt | REQ-1; the status link comes from guest email (MS-2) |
| 2 | Opens the status link for an order older than the archive window | Shows an "archived" message | EC-1 |

System flow: Checkout emits the order-status events (MS-1). The status view shows no personal data without authentication (REQ-2).

## Requirements

### Functional
- **REQ-1** A customer who opens the order-status link while logged out sees the order's status, with no login prompt. [source: PRD owner input]

### Non-functional
- **REQ-2** No personal data is shown without authentication. [source: PRD owner input; guardrail M-3, threshold 0]

## Edge cases

| ID | Trigger | Expected behavior |
|---|---|---|
| EC-1 | Order older than [CONFIRM: archive window] | Shows an "archived" message |

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Which carriers' tracking links are in scope? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | What is the archive window for EC-1? Not confirmed yet. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | Is P-5's episode confirmed, with its verbatim quote? This decides whether TH-2 counts as signal. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | What is the G-1 target? Not agreed yet. | [CONFIRM: owner] | [CONFIRM: date] |

## Rollout & metrics

- Feature flag: `order_status_self_serve`, default off.
- Phasing (milestones are TPM-owned; no dates asserted here):
  - MS-1: Checkout emits order-status events (Checkout owns order events).
  - MS-2: Guest email carries a status link (Notifications owns email templates).
  - MS-3: Launch, before the change freeze.
- Build: the Order-Status squad.
- Product metric: M-1, order-status tickets per month (north star). Baseline 412 [source: support queue export, pasted]. Target: [CONFIRM: target] (G-1).
- Guardrail: M-3, personal data shown without authentication. Threshold 0.
- The engineering metric belongs in the design, not in this PRD.

## Handoff

To: pmt/slice-mvp-and-stories · Carries: REQ-1, REQ-2, G-1, EC-1, M-1, M-3 · Open: [CONFIRM: target], [CONFIRM: archive window], [CONFIRM: P-5 episode], [CONFIRM: P-5 verbatim], [CONFIRM: owner], [CONFIRM: date], [CONFIRM: names]

## Import target

Confluence — the PRD page for this initiative.
