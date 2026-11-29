Here is the epic and story set. Before you import, check these gaps. Each one is also marked `[CONFIRM]` in the artifact.

1. **Priority scale.** You did not give the org's priority scale, so the epic and every story say `[CONFIRM: priority]`.
2. **Which stories each DEP-n blocks.** Your roadmap rows say DEP-1 blocks MS-2 and DEP-2 blocks MS-3. They do not say which stories they block. I linked DEP-1 (status events) to US-1 and US-3 because both show a status. I did not link DEP-2 (email template slot) to any story, because the PRD does not say how the guest gets the link. Please confirm both.
3. **Open PRD facts.** These are still not confirmed: the archive window (EC-1), the G-1 target, the list of fields that count as personal data (REQ-2), and what a guest sees while the flag is off. "Needed by" dates were not supplied either.

One note on Serves: you wrote that the archived-order story serves "REQ-1, EC-1". The Serves column takes requirements only, so it says REQ-1. EC-1 is cited in the story's description and acceptance criterion instead.

Reminder: redact any real customer personal data before pasting order examples into a chat.

---

# Epic: Order-status self-serve

| Field | Value |
|---|---|
| Epic key | [CONFIRM: assigned by Jira on import] |
| Type | Epic |
| Priority | [CONFIRM: priority] |
| Business value | Customers check an order's status themselves instead of filing a ticket (G-1) |
| Success metric | M-1 Order-status tickets per month (north star), baseline 412; target [CONFIRM: G-1 target, not agreed] |

## Why

Meridian Outfitters gets 412 order-status tickets a month (M-1 baseline, from the accepted PRD). The PRD's goal is to cut that number (G-1). It will do this by letting a customer see an order's status without logging in (REQ-1), while showing no personal data without authentication (REQ-2). The chatbot is a non-goal this phase. The feature ships behind the flag `order_status_self_serve`, which is off by default.

## Stories

MVP: US-1, US-2. Together they are the smallest set that moves M-1: guests can see status without logging in, and no personal data is exposed. US-2 is a release gate for US-1, so the flag stays off until US-2's criteria pass. Later: US-3, because the archive window (EC-1) is not confirmed yet. Until US-3 ships, what a guest sees for an archived order is [CONFIRM: behavior before US-3].
Order: US-2 is built and checked alongside US-1, not after it. Exposing personal data without login is the scariest assumption, so it is tested in the earliest slice. US-1 is the highest-value thin slice. US-3 follows once the archive window is confirmed.

| ID | Summary | Type | Priority | Size | Dependencies | Serves |
|---|---|---|---|---|---|---|
| US-1 | Guest views order status via a link | Story | [CONFIRM: priority] | L | DEP-1 [CONFIRM: blocks US-1] | REQ-1 |
| US-2 | The status page shows no personal data | Story | [CONFIRM: priority] | S | — | REQ-2 |
| US-3 | An archived order shows the archived message | Story | [CONFIRM: priority] | M | DEP-1 [CONFIRM: blocks US-3] | REQ-1 |

Size legend (your scale, T-shirt): S = 1–2d, M = 3–5d, L = 6–10d. Your own estimates: US-1 est. 8d (inside L), US-3 est. 3d (inside M). No day estimate was given for US-2.

### US-1 — Guest views order status via a link

**Description:** A customer who is not logged in opens a link for one of their orders and sees that order's current status. They do not need to log in or contact support. How the customer gets the link (email, order confirmation page, or something else) is [CONFIRM: link delivery channel].

**Acceptance criteria:**
- **AC-1** Given the flag `order_status_self_serve` is on and a customer has a link for an order, when they open the link without logging in, then they see that order's current status.
- **AC-2** Given the flag `order_status_self_serve` is off, when a customer opens an order-status link, then the self-serve status page is not shown, and they see [CONFIRM: flag-off behavior].
- **AC-3** Given a customer opens a link for an order, when the page loads, then it shows the status of that order only and no other order.

**Dependencies:** DEP-1, status events from Checkout (in-conversation). [CONFIRM: that DEP-1 blocks US-1.] If the link goes out by email, DEP-2 (email template slot, Notifications, not-started) may also block US-1. [CONFIRM: DEP-2 link to US-1.]

### US-2 — The status page shows no personal data

**Description:** A guest who views an order's status without logging in sees no personal data. This lets status be self-serve without exposing customer details. The fields that count as personal data are [CONFIRM: the PRD's list of personal-data fields].

**Acceptance criteria:**
- **AC-4** Given a customer opens an order-status link without logging in, when the status page loads, then none of the fields listed as personal data [CONFIRM: field list] appear anywhere on the page.
- **AC-5** Given someone who is not authenticated opens an order-status link, when they view the page or its content, then no personal data for that order is returned to them. [CONFIRM: scope of "returned" with SDE/SEC.]
- **AC-6** Given AC-4 and AC-5 have not been verified, when the flag `order_status_self_serve` is considered for turning on, then it stays off.

**Dependencies:** None known.

### US-3 — An archived order shows the archived message

**Description:** A guest who opens the status link for an order older than the archive window sees an "archived" message instead of a status (EC-1). The archive window is [CONFIRM: archive window length, not confirmed in the PRD].

**Acceptance criteria:**
- **AC-7** Given an order is older than the archive window [CONFIRM: window], when a customer opens its status link without logging in, then they see the "archived" message. The wording is [CONFIRM: message copy].
- **AC-8** Given an order is exactly at or just inside the archive window, when a customer opens its status link, then they see the order's current status, not the archived message. [CONFIRM: boundary rule, inclusive or exclusive.]
- **AC-9** Given an order is archived, when the archived message is shown, then no personal data appears on the page (same field list as AC-4).

**Dependencies:** DEP-1, status events from Checkout (in-conversation). [CONFIRM: that DEP-1 blocks US-3.]

## Dependencies

These are referenced from the pasted program roadmap. No new dependency IDs are minted here.

| ID | Depends on | Owning team | Needed by | Blocks | Status |
|---|---|---|---|---|---|
| DEP-1 | Status events | Checkout | [CONFIRM: date] | US-1, US-3 [CONFIRM: story mapping; roadmap says MS-2] | in-conversation |
| DEP-2 | Email template slot | Notifications | [CONFIRM: date] | [CONFIRM: US-1 if the link goes out by email; roadmap says MS-3] | not-started |

## Import target

Jira: CSV bulk import of the Stories table (US-1 to US-3). Cells are kept free of pipe characters. I can export the table as CSV on request. Create the epic first so the stories can be linked to its key on import.
