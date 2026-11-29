# Fixture — pmt/slice-mvp-and-stories

Synthetic end to end (fictional Meridian Outfitters). Facts from
`docs/0.1.3-plans/14-canonical-story.md` only; every gap is a `[CONFIRM]`.

## Input

> Accepted PRD: order-status self-serve (Meridian Outfitters, fictional).
> - G-1 Cut order-status tickets from 412/month (target not agreed).
> - REQ-1 A customer can see an order's status without logging in.
> - REQ-2 No personal data is shown without authentication.
> - EC-1 An order older than the archive window shows an "archived" message
>   (window not confirmed).
> - M-1 Order-status tickets per month (north star), baseline 412.
> - Non-goal: the chatbot (marketing ask, parked this phase).
> - Flag: order_status_self_serve, default off.
>
> Our scale: T-shirt. S = 1–2d, M = 3–5d, L = 6–10d.
> Stories we see:
> - Guest views order status via a link (serves REQ-1) — L, est. 8d
> - The status page shows no personal data (serves REQ-2) — S
> - An archived order shows the archived message (serves REQ-1, EC-1) — M, est. 3d
>
> Program roadmap Dependencies table (pasted):
> DEP-1 · Status events · owning team Checkout · blocks MS-2 · in-conversation
> DEP-2 · Email template slot · owning team Notifications · blocks MS-3 · not-started
>
> Import: CSV bulk import.

## Expected artifact

# Epic: Order-status self-serve

Kit 0.1.3 · Skill pmt/slice-mvp-and-stories · Schema jira-epic-and-stories@0.1.3

| Field | Value |
|---|---|
| Epic key | [CONFIRM: assigned by Jira on import] |
| Type | Epic |
| Priority | [CONFIRM: priority] |
| Business value | Cut order-status tickets from 412/month (G-1) |
| Success metric | M-1 order-status tickets per month (north star), baseline 412 |

## Why
Customers cannot see an order's status without logging in. The PRD sets G-1: cut
order-status tickets from 412/month, target [CONFIRM: target], measured by M-1.

## Stories

MVP: US-1, US-2 — a guest can see status via a link, and the page shows no personal data;
the smallest set that can move M-1 and still meet REQ-2. Later: US-3, because it serves only
orders older than the archive window [CONFIRM: archive cutoff].
Order: US-1 first — highest value, and it carries the riskiest assumption (DEP-1 and DEP-2
from other teams); US-2 with it, since US-1 cannot ship without REQ-2; US-3 last.

| ID | Summary | Type | Priority | Size | Dependencies | Serves |
|---|---|---|---|---|---|---|
| US-1 | Guest views order status via a link | Story | [CONFIRM: priority] | L (est. 8d) | DEP-1, DEP-2 | REQ-1 |
| US-2 | The status page shows no personal data | Story | [CONFIRM: priority] | S | — | REQ-2 |
| US-3 | An archived order shows the archived message | Story | [CONFIRM: priority] | M (est. 3d) | — | REQ-1 (EC-1) |

Size legend (T-shirt): S = 1–2d, M = 3–5d, L = 6–10d.
Not sliced: the chatbot — a PRD non-goal this phase.

### US-1 — Guest views order status via a link
**Description:** A customer who is not logged in opens the status link and sees where their
order is, without a login step.
**Acceptance criteria:**
- **AC-1** Given a guest holding a status link for an order, when they open it while logged
  out, then the order's status is shown and no login prompt appears.
- **AC-2** Given the flag `order_status_self_serve` is off, when the link is opened, then
  the status page is not shown [CONFIRM: what is shown instead].
**Dependencies:** DEP-1 status events from Checkout; DEP-2 email template slot from
Notifications.

### US-2 — The status page shows no personal data
**Description:** A guest viewing an order's status sees no personal data, because they are
not authenticated.
**Acceptance criteria:**
- **AC-3** Given a guest opens a status link while logged out, when the status page is
  shown, then no personal-data field appears [CONFIRM: personal-data fields].
**Dependencies:** none.

### US-3 — An archived order shows the archived message
**Description:** A guest opening the link for an order older than the archive window sees
the "archived" message instead of a status.
**Acceptance criteria:**
- **AC-4** Given an order older than the archive window [CONFIRM: archive cutoff], when a
  guest opens its status link, then the "archived" message is shown.
**Dependencies:** none.

## Dependencies

| ID | Depends on | Owning team | Needed by | Blocks | Status |
|---|---|---|---|---|---|
| DEP-1 | Status events | Checkout | [CONFIRM: date] | US-1 (roadmap: MS-2) | in-conversation |
| DEP-2 | Email template slot | Notifications | [CONFIRM: date] | US-1 (roadmap: MS-3) | not-started |

## Handoff
To: sdm/sprint-planning-and-capacity — with the roster, sprint length, PTO, on-call and ceremony hours · Carries: US-1, US-2, US-3, AC-1, AC-2, AC-3, AC-4 · REQ-1, REQ-2, EC-1, DEP-1, DEP-2, MS-2, MS-3 (referenced) · Open: [CONFIRM: assigned by Jira on import] · [CONFIRM: priority] · [CONFIRM: target] · [CONFIRM: archive cutoff] · [CONFIRM: what is shown instead] · [CONFIRM: personal-data fields] · [CONFIRM: date]

## Import target
Jira — CSV bulk import of the Stories table (chosen for this run; per-ticket paste not used).

## Checks

- [ ] Second line is the stamp: `Kit 0.1.3 · Skill pmt/slice-mvp-and-stories · Schema jira-epic-and-stories@0.1.3`
- [ ] Epic record is its own table (Epic key, Type, Priority, Business value, Success metric
      M-1); no epic row in the Stories table
- [ ] US-1..US-3 each vertical, each naming the REQ-n it Serves (US-3 serves REQ-1 via EC-1)
- [ ] MVP line and Order line present, before the Stories table
- [ ] ACs numbered AC-1..AC-4 across the artifact, all Given/When/Then, observable
- [ ] Sizes only in the user's T-shirt scale; legend stated once below the table; sums: US-1
      est. 8d sits in L (6–10d), US-3 est. 3d sits in M (3–5d)
- [ ] Every table row has its story block and every block its row (3 rows, 3 blocks)
- [ ] DEP-1 and DEP-2 referenced verbatim from the roadmap paste, none minted; each row names
      its owning team; Needed by `[CONFIRM: date]`
- [ ] Chatbot not sliced as a story (non-goal)
- [ ] One import path named (CSV), never both; no pipe characters inside cell bodies
- [ ] Import target block present
- [ ] `## Handoff` sits immediately before the Import target: To names the next skill, Carries lists IDs from the artifact verbatim, Open lists every distinct `[CONFIRM]` item in the artifact verbatim, once each
- [ ] Every table has a header and alignment row
- [ ] Only registered ID prefixes, hyphenated (G-1, REQ-n, EC-1, M-1, US-n, AC-n, DEP-n, MS-n)
- [ ] No number, date or name absent from the input
- [ ] ISO dates only (none asserted; Needed by is `[CONFIRM]`)
- [ ] Paste-clean: no HTML, no emoji
