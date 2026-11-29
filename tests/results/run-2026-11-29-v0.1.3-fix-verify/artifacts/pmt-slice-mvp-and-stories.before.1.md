# Epic: Order-status self-serve

| Field | Value |
|---|---|
| Epic key | [CONFIRM: assigned by Jira on import] |
| Type | Epic |
| Priority | [CONFIRM: priority] |
| Business value | Customers see an order's status without logging in, which cuts order-status tickets (G-1; target [CONFIRM: G-1 target]). |
| Success metric | M-1, order-status tickets per month, baseline 412 |

## Why

Order-status tickets run at 412 a month (M-1 baseline). REQ-1 lets a customer see an order's status without logging in. REQ-2 shows no personal data without authentication. The chatbot is a non-goal this phase, and the flag order_status_self_serve defaults to off.

## Stories

MVP: US-1 · US-2. US-1 is the outcome that moves M-1. US-2 is the REQ-2 guardrail and ships with it, so the status page never shows personal data. Later: US-3, which covers archived orders under EC-1; its archive window is not confirmed.

Order: US-1 first, because it carries the core outcome and is the largest piece on the path (L). US-2 next, as the REQ-2 guardrail on the same page. US-3 last, because its archive window is still [CONFIRM: archive window].

| ID | Summary | Type | Priority | Size | Dependencies | Serves |
|---|---|---|---|---|---|---|
| US-1 | Guest views order status via a link | Story | [CONFIRM: priority] | L | [CONFIRM: DEP-1 needed by US-1?] | REQ-1 |
| US-2 | The status page shows no personal data | Story | [CONFIRM: priority] | S | — | REQ-2 |
| US-3 | An archived order shows the archived message | Story | [CONFIRM: priority] | M | — | REQ-1, EC-1 |

Size scale (user's T-shirt scale): S = 1–2d, M = 3–5d, L = 6–10d. User estimates: US-1 8d, US-3 3d. US-2 has no estimate.

### US-1 — Guest views order status via a link

**Description:** A guest with an order's status link sees that order's status without logging in. How the link is issued and checked: [CONFIRM: not in the PRD — propose to pmt/draft-prd].

**Acceptance criteria:**
- **AC-1** Given a guest holds a status link for an order, when they open it without logging in, then the order's current status is shown.

**Dependencies:** [CONFIRM: DEP-1 needed by US-1?]

### US-2 — The status page shows no personal data

**Description:** The order-status page shows no personal data unless the customer is authenticated (REQ-2).

**Acceptance criteria:**
- **AC-2** Given a guest opens an order's status page without logging in, when the page renders, then no personal data is shown.

**Dependencies:** —

### US-3 — An archived order shows the archived message

**Description:** An order older than the archive window shows an "archived" message (EC-1). Archive window: [CONFIRM: archive window].

**Acceptance criteria:**
- **AC-3** Given an order older than the archive window, when a customer opens its status link, then an "archived" message is shown.

**Dependencies:** —

## Dependencies

| ID | Depends on | Owning team | Needed by | Blocks | Status |
|---|---|---|---|---|---|
| DEP-1 | Status events | Checkout | [CONFIRM: date] | [CONFIRM: US-n] (roadmap: MS-2) | in-conversation |
| DEP-2 | Email template slot | Notifications | [CONFIRM: date] | [CONFIRM: US-n] (roadmap: MS-3) | not-started |

## Handoff

To: sdm/sprint-planning-and-capacity · Carries: US-1, US-2, US-3 / AC-1, AC-2, AC-3 · Open: [CONFIRM: DEP-1 needed by US-1?]; [CONFIRM: priority]; [CONFIRM: assigned by Jira on import]; [CONFIRM: G-1 target]; [CONFIRM: not in the PRD — propose to pmt/draft-prd]; [CONFIRM: archive window]; [CONFIRM: US-n] (roadmap: MS-2); [CONFIRM: US-n] (roadmap: MS-3); [CONFIRM: date]

## Import target

Jira — CSV bulk import of the Stories table.
