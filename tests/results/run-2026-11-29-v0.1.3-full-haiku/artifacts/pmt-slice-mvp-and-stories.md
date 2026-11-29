# Epic: Order-status self-serve

Kit 0.1.3 · Skill pmt/slice-mvp-and-stories · Schema jira-epic-and-stories@0.1.3

| Field | Value |
|---|---|
| Epic key | [CONFIRM: assigned by Jira on import] |
| Type | Epic |
| Priority | [CONFIRM: priority] |
| Business value | Fewer order-status tickets: customers see an order's status without logging in (G-1; target [CONFIRM: G-1 target]). |
| Success metric | M-1: order-status tickets per month (north star), baseline 412. |

## Why

Customers contact support to learn an order's status, and the PRD proposes a status view that needs no login (REQ-1). Personal data stays behind authentication (REQ-2), and an order past the archive window shows an archived message (EC-1). The chatbot is a non-goal this phase.

## Stories

MVP: US-1, US-2. US-1 gives a guest order status without login (REQ-1, the outcome of M-1). US-2 keeps personal data off that page, which REQ-2 requires. Later: US-3, because the archive window for EC-1 is not confirmed [CONFIRM: archive window].

Order: US-1, US-2, US-3 in the order the input lists them. The input gives no risk ranking, so the reason is [CONFIRM: risk order].

| ID | Summary | Type | Priority | Size | Dependencies | Serves |
|---|---|---|---|---|---|---|
| US-1 | Guest views order status via a link | Story | [CONFIRM: priority] | L (est. 8d) | [CONFIRM: which DEP-n this story needs] | REQ-1 |
| US-2 | The status page shows no personal data | Story | [CONFIRM: priority] | S | [CONFIRM: which DEP-n this story needs] | REQ-2 |
| US-3 | An archived order shows the archived message | Story | [CONFIRM: priority] | M (est. 3d) | [CONFIRM: which DEP-n this story needs] | REQ-1, EC-1 |

Size legend (user-supplied, T-shirt): S = 1–2d, M = 3–5d, L = 6–10d.

### US-1 — Guest views order status via a link
**Description:** A customer can see the status of their order without logging in, so they do not need to contact support to learn it (REQ-1).
**Acceptance criteria:**
- **AC-1** Given the flag order_status_self_serve is off, when a guest opens an order-status link, then [CONFIRM: what is shown instead].
- **AC-2** Given the flag order_status_self_serve is on and the order is inside the archive window, when a guest opens its order-status link without logging in, then the order's current status is shown.
**Dependencies:** [CONFIRM: which DEP-n this story needs]

### US-2 — The status page shows no personal data
**Description:** A guest who is not logged in sees order status with no personal data on the page (REQ-2).
**Acceptance criteria:**
- **AC-3** Given a guest who is not logged in, when the order-status page renders, then no personal data is shown [CONFIRM: which fields count as personal data].
**Dependencies:** [CONFIRM: which DEP-n this story needs]

### US-3 — An archived order shows the archived message
**Description:** A guest who opens the status of an order older than the archive window sees an archived message instead of a status (EC-1).
**Acceptance criteria:**
- **AC-4** Given an order older than [CONFIRM: archive window], when a guest opens its order-status link, then an "archived" message is shown.
**Dependencies:** [CONFIRM: which DEP-n this story needs]

## Dependencies

Referenced from the program roadmap's Dependencies table as pasted. No new DEP-n is minted here.

| ID | Depends on | Owning team | Needed by | Blocks | Status |
|---|---|---|---|---|---|
| DEP-1 | Status events | Checkout | [CONFIRM: date] | [CONFIRM: US-n] | in-conversation |
| DEP-2 | Email template slot | Notifications | [CONFIRM: date] | [CONFIRM: US-n] | not-started |

## Handoff
To: sdm/sprint-planning-and-capacity · Carries: US-1, US-2, US-3 / AC-1, AC-2, AC-3, AC-4 · Open: [CONFIRM: archive window]; [CONFIRM: what is shown instead]; [CONFIRM: which fields count as personal data]; [CONFIRM: which DEP-n this story needs]; [CONFIRM: G-1 target]; [CONFIRM: risk order]; [CONFIRM: priority]; [CONFIRM: date]; [CONFIRM: US-n]; [CONFIRM: assigned by Jira on import]

## Import target
Jira: CSV bulk import of the Stories table.
