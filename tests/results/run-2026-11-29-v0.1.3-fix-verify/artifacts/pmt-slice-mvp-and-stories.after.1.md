# Epic: Order-status self-serve

| Field | Value |
|---|---|
| Epic key | [CONFIRM: epic key] |
| Type | Epic |
| Priority | [CONFIRM: priority] |
| Business value | Cut order-status tickets from 412 per month; target [CONFIRM: G-1 target] |
| Success metric | M-1, order-status tickets per month (north star), baseline 412 |

## Why

Order-status tickets run at 412 per month, the baseline for M-1. G-1 aims to cut them; the target is not agreed. REQ-1 lets a customer see an order's status without logging in, and REQ-2 keeps personal data behind authentication. The chatbot is a non-goal this phase, and the feature ships behind the flag order_status_self_serve, default off.

## Stories

MVP: [CONFIRM: smallest set of US-n that moves M-1]. Later: [CONFIRM: later US-n and the reason].
Order: [CONFIRM: order by risk and value]. The input lists US-1, US-2, US-3 in that order and gives no reason.

| ID | Summary | Type | Priority | Size | Dependencies | Serves |
|---|---|---|---|---|---|---|
| US-1 | Guest views order status via a link | Story | [CONFIRM: priority] | L | [CONFIRM: DEP-1 — which story it blocks] | REQ-1 |
| US-2 | The status page shows no personal data | Story | [CONFIRM: priority] | S | [CONFIRM: dependencies] | REQ-2 |
| US-3 | An archived order shows the archived message | Story | [CONFIRM: priority] | M | [CONFIRM: dependencies] | REQ-1, EC-1 |

Size scale (user's own, T-shirt): S = 1–2d, M = 3–5d, L = 6–10d. US-1's estimate of 8d (user's) falls in L.

### US-1 — Guest views order status via a link
**Description:** A guest can see an order's status without logging in, by opening a link.
**Acceptance criteria:**
- **AC-1** Given a guest holds an order-status link [CONFIRM: how links are issued and what makes one valid] when the guest opens it, then the guest sees the order's status without logging in.
- **AC-2** Given the flag order_status_self_serve is off when a guest opens an order-status link, then [CONFIRM: what is shown instead].
**Dependencies:** [CONFIRM: DEP-1 — which story it blocks]

### US-2 — The status page shows no personal data
**Description:** A guest who has not logged in sees the order status page with no personal data on it.
**Acceptance criteria:**
- **AC-3** Given a guest who has not logged in, when the guest views an order's status page, then no personal data is shown.
**Dependencies:** [CONFIRM: dependencies]

### US-3 — An archived order shows the archived message
**Description:** A guest who opens the status of an order past the archive window is shown an "archived" message.
**Acceptance criteria:**
- **AC-4** Given an order older than the archive window [CONFIRM: archive window], when a guest views its order status, then an "archived" message is shown.
**Dependencies:** [CONFIRM: dependencies]

## Dependencies

| ID | Depends on | Owning team | Needed by | Blocks | Status |
|---|---|---|---|---|---|
| DEP-1 | Status events | Checkout | [CONFIRM: needed-by date, DEP-1] | [CONFIRM: DEP-1 — which story it blocks] (roadmap says it blocks MS-2) | in-conversation |
| DEP-2 | Email template slot | Notifications | [CONFIRM: needed-by date, DEP-2] | [CONFIRM: DEP-2 — which story it blocks] (roadmap says it blocks MS-3) | not-started |

## Handoff
To: sdm/sprint-planning-and-capacity · Carries: US-1, US-2, US-3 / AC-1, AC-2, AC-3, AC-4 · Open: [CONFIRM: DEP-1 — which story it blocks]; [CONFIRM: DEP-2 — which story it blocks]; [CONFIRM: needed-by date, DEP-1]; [CONFIRM: needed-by date, DEP-2]; [CONFIRM: smallest set of US-n that moves M-1]; [CONFIRM: order by risk and value]; [CONFIRM: how links are issued and what makes one valid]; [CONFIRM: what is shown instead]; [CONFIRM: archive window]; [CONFIRM: dependencies]; [CONFIRM: priority]; [CONFIRM: epic key]; [CONFIRM: G-1 target]

## Import target
Jira — CSV bulk import of the Stories table.
