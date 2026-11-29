Before you paste more material: remove customer names, emails, account IDs and hostnames first. Your paste already uses P-1 to P-5, so I kept those.

This PRD decides one thing: what a logged-out Meridian Outfitters customer can see about their order, and what stays hidden, in this phase.

Your paste answered most of my usual questions. These gaps remain, and I marked each one `[CONFIRM]` in the draft:

1. The G-1 target. The paste says it is not agreed yet.
2. The archive window, and which carriers' tracking links are in scope.
3. Reviewers, owners and needed-by dates for the open questions.

---

# PRD: Order-status self-service without login

> Status: Draft · Owner: Rina Shah · Last updated: 2026-11-30 · Reviewers: [CONFIRM: names]

## Problem & context

Customers cannot see where their order is without logging in [source: problem statement, user paste]. Meridian Outfitters is a fictional online outdoor-gear retailer [source: user paste].

Evidence:

- Support received 412 "where is my order" tickets last month [source: support queue export, pasted].
- 65% of visits to the order-tracking page are logged out [source: tracking analytics export, pasted].
- TH-1: the login wall stops customers from seeing their order. It came up in 4 of 5 interviews (P-1, P-3, P-4, P-5). P-5's episode is unconfirmed [CONFIRM: P-5 episode] [source: customer-discovery-and-synthesis].
- TH-2: the email link leads to a login page. It came up in 2 of 5 interviews (P-3, P-5). It counts as a signal only if P-5's episode is confirmed [CONFIRM: P-5 verbatim] [source: customer-discovery-and-synthesis].
- QT-1, P-1: "I had to log in just to see if it shipped."
- QT-3, P-3: "The email link sent me to a login page."
- QT-4, P-4: "I called because the page showed nothing without an account."
- QT-2, P-2: "I don't want to chat, I want the tracking number."

Not established by the paste: how many of the 412 tickets came from logged-out customers or were caused by the login wall [CONFIRM: source]. The interview sample is 5 people. The themes show direction, not prevalence.

## Target users

Customers who have placed an order and want its status but are not logged in when they look. Logged-out visits are 65% of order-tracking page visits [source: tracking analytics export, pasted].

What they do today, in their words:

- They log in just to check whether the order shipped (QT-1, P-1).
- They follow the email link and land on a login page (QT-3, P-3).
- They phone in because the page shows nothing without an account (QT-4, P-4).
- They file "where is my order" tickets: 412 last month [source: support queue export]. How many of these come from logged-out customers is unknown [CONFIRM: source].

Whether these customers checked out as guests or have accounts they did not log into is not in the paste [CONFIRM: guest vs account-holder split].

## Goals

- **G-1** Cut order-status tickets per month from the baseline of 412 [source: support queue export] to [CONFIRM: target]. Measured as M-1 [source: define-success-metrics].
- **G-2** Show no personal data without authentication while order status becomes visible to logged-out customers. Measured as guardrail M-3, threshold 0 [source: define-success-metrics].

## Non-goals

- **Chatbot (marketing ask). Parked this phase.** The problem is status visibility, not conversation [source: user paste]. QT-2 (P-2) points the same way: "I don't want to chat, I want the tracking number."
- **Showing personal data to logged-out customers.** Delivery address, contact details and payment details stay behind authentication. Status visibility must not widen data exposure (REQ-4, M-3).
- **Tracking links for carriers not yet confirmed in scope.** Carrier coverage beyond the agreed set waits until Q-1 is answered. It is not assumed.
- **Changing the login flow or the account model.** This phase makes status visible without logging in. It does not redesign login [CONFIRM: non-goal, inferred from the scope of "What we need"].

## User journeys

| Step | User action | System behavior | Notes |
|---|---|---|---|
| 1 | Customer wants to know where their order is and opens the status link in their order email | Opens the order's status view, not a login page | Trigger from QT-3 and TH-2. The guest email status link is MS-2. No FL-n yet: no UXD flow spec exists |
| 2 | Customer reads the order status without logging in | Shows the order's status and no personal data | REQ-1, REQ-4. Addresses QT-1 and QT-4 |
| 3 | Customer opens the carrier tracking link for a shipped order | Shows the tracking link when the carrier is in scope | REQ-3. Which carriers are in scope is Q-1 |
| 4 | Customer opens the status of an order older than the archive window | Shows an "archived" message instead of status | REQ-2, EC-1. The archive window is [CONFIRM: archive window] |
| 5 | Customer chooses to log in for the full order details | Shows the full order details after authentication | [CONFIRM: in scope this phase] |

**System flow.** Checkout emits order-status events, and the status view reads them (MS-1). Notifications puts the status link into the guest order email (MS-2). Both are cross-team dependencies: [CONFIRM: DEP-n from the program roadmap].

## Requirements

### Functional

- **REQ-1** A customer who is not logged in can see an order's current status [source: "What we need", user paste].
- **REQ-2** When an order is older than the archive window, the customer sees an "archived" message instead of its status. Archive window: [CONFIRM: archive window] [source: "What we need", user paste].
- **REQ-3** The status view shows the carrier's tracking link for orders shipped with a carrier in scope. Carriers in scope: [CONFIRM: carrier list, Q-1] [source: open question in user paste; QT-2].
- **REQ-5** The status link in the order email opens the order's status view, not a login page [CONFIRM: in scope. Derived from TH-2, QT-3 and MS-2; not in your list of needs].

### Non-functional

- **REQ-4** Privacy: no personal data is shown without authentication. Measured by guardrail M-3, threshold 0 [source: "What we need", user paste; define-success-metrics]. Which fields count as personal data: [CONFIRM: personal-data list, for the SEC privacy review].
- Performance, cost and compliance: none supplied. No requirement is minted until they are [CONFIRM: performance, cost and compliance constraints].

## Edge cases

| ID | Trigger | Expected behavior |
|---|---|---|
| EC-1 | Customer opens the status of an order older than the archive window ([CONFIRM: archive window]) | Shows an "archived" message instead of status (REQ-2) |
| EC-2 | The order shipped with a carrier that is not in scope (Q-1) | [CONFIRM: expected behavior, for example status without a tracking link] |
| EC-3 | A logged-out customer opens a status view for an order with personal data on it | Status shows. No personal data shows (REQ-4, M-3 = 0) |
| EC-4 | The order has no status event yet, for example right after checkout (MS-1 dependency) | [CONFIRM: expected behavior] |

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Which carriers' tracking links are in scope? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | What is the archive window for REQ-2 and EC-1? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | What is the G-1 target for M-1, down from 412 per month? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | Can P-5's episode be confirmed with a verbatim quote? TH-1's count and TH-2's signal depend on it. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | Feasibility, for SDE: how does a logged-out customer reach the right order's status without the system exposing personal data? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-6 | Is REQ-5 (the email link opens status, not login) in scope this phase, or only covered by MS-2? | Rina Shah | [CONFIRM: date] |
| Q-7 | Who reviews this PRD? | Rina Shah | [CONFIRM: date] |

## Rollout & metrics

- **Flag:** `order_status_self_serve`, default off [source: user paste]. Ramp steps and audience: [CONFIRM: phasing].
- **Milestones (TPM-owned, referenced and not asserted):** MS-1 Checkout emits order-status events. MS-2 the guest email carries a status link. MS-3 launch, before the change freeze. This PRD asserts no dates. The change-freeze date comes from the program roadmap [CONFIRM: MS-3 date from the program roadmap].
- **Teams:** Checkout owns order events. Notifications owns email templates. The Order-Status squad builds the feature [source: user paste]. Dependency IDs: [CONFIRM: DEP-n from the program roadmap].
- **Product metric (north star):** M-1, order-status tickets per month. Baseline 412 [source: queue export]. Target [CONFIRM: target].
- **Guardrail that must not degrade:** M-3, personal data shown without authentication. Threshold 0 [source: define-success-metrics].
- The engineering metrics (latency, error rate) belong in the technical design's Observability section, not here.

## Import target

Confluence: the PRD page for the order-status self-service initiative.

---

Read-back notes:

- I did not verify any figure beyond your paste.
- REQ-5 and the login-flow non-goal are my inferences from your evidence, and both are marked `[CONFIRM]`. Delete them if you don't want them.
- REQ-5 is listed under Functional, but its number comes after REQ-4 so the IDs stay stable.
- When you're ready, the next step is the TPM's program roadmap with this PRD attached. I have not started it.
