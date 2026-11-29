# Epic: Order-status self-serve

| Field | Value |
|---|---|
| Epic key | [CONFIRM: assigned by Jira on import] |
| Type | Epic |
| Priority | [CONFIRM: priority] |
| Business value | Customers check an order's status themselves instead of filing an order-status ticket (G-1). |
| Success metric | M-1 Order-status tickets per month (north star), baseline 412; target [CONFIRM: target — G-1 says not agreed] |

## Why

Meridian Outfitters receives 412 order-status tickets a month (M-1 baseline), and G-1 is to cut that number; the target is not agreed. The accepted PRD lets a customer see an order's status without logging in (REQ-1), while no personal data is shown without authentication (REQ-2). Orders older than the archive window show an "archived" message (EC-1). The chatbot is a non-goal this phase (marketing ask, parked).

## Stories

MVP: US-1, US-2 — a guest can see an order's status, and the page shows no personal data; REQ-2 must hold the moment REQ-1 ships, so the two go together. Later: US-3, because the archive window behind EC-1 is not confirmed ([CONFIRM: archive window]).
Order: US-1 first — it carries the scariest assumption (status can reach a customer who is not logged in) and the most value; US-2 next, because a guest page without it breaches REQ-2; US-3 last, as an edge case waiting on the archive window.

| ID | Summary | Type | Priority | Size | Dependencies | Serves |
|---|---|---|---|---|---|---|
| US-1 | Guest views order status via a link | Story | [CONFIRM: priority] | L (est. 8d) | [CONFIRM: DEP-n from the program roadmap — the input does not map DEP-1 or DEP-2 to stories] | REQ-1 |
| US-2 | The status page shows no personal data | Story | [CONFIRM: priority] | S | [CONFIRM: DEP-n from the program roadmap] | REQ-2 |
| US-3 | An archived order shows the archived message | Story | [CONFIRM: priority] | M (est. 3d) | [CONFIRM: DEP-n from the program roadmap] | REQ-1, EC-1 |

Size legend (team's T-shirt scale): S = 1–2d, M = 3–5d, L = 6–10d. Day estimates are the team's own; US-2 has none given ([CONFIRM: estimate]).

### US-1 — Guest views order status via a link
**Description:** A customer who is not logged in opens a link for their order and sees that order's current status, without signing in. How the customer gets the link (for example, which message carries it) is not stated in the PRD: [CONFIRM: not in the PRD — propose to pmt/draft-prd]. Which order statuses are shown is not stated: [CONFIRM: status list].
**Acceptance criteria:**
- **AC-1** Given a customer who is not logged in and has the order-status link for an order, when they open the link, then they see that order's status without being asked to log in.
**Dependencies:** [CONFIRM: DEP-n from the program roadmap — DEP-1 (status events, Checkout) or DEP-2 (email template slot, Notifications) if either applies to this story]

### US-2 — The status page shows no personal data
**Description:** When a customer views an order's status without authenticating, the page shows the status and no personal data. Which data elements count as personal data is not listed in the PRD: [CONFIRM: personal-data elements — PD-n from sec/privacy-review]. Whether opening the link counts as authentication is not stated: [CONFIRM: not in the PRD — propose to pmt/draft-prd].
**Acceptance criteria:**
- **AC-2** Given a customer who is not authenticated, when they view an order's status page, then the page shows no personal data.
**Dependencies:** [CONFIRM: DEP-n from the program roadmap]

### US-3 — An archived order shows the archived message
**Description:** A customer who opens the status of an order older than the archive window sees an "archived" message. The archive window is not confirmed: [CONFIRM: archive window]. The message wording is not given: [CONFIRM: archived message text].
**Acceptance criteria:**
- **AC-3** Given an order older than the archive window [CONFIRM: archive window], when a customer views its status, then they see the "archived" message.
**Dependencies:** [CONFIRM: DEP-n from the program roadmap]

## Dependencies

| ID | Depends on | Owning team | Needed by | Blocks | Status |
|---|---|---|---|---|---|
| DEP-1 | Status events | Checkout | [CONFIRM: date] | MS-2 (roadmap); stories [CONFIRM: US-n] | in-conversation |
| DEP-2 | Email template slot | Notifications | [CONFIRM: date] | MS-3 (roadmap); stories [CONFIRM: US-n] | not-started |

## Import target
Jira — CSV bulk import of the Stories table.
