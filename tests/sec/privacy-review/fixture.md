# Fixture — sec/privacy-review

Synthetic end to end. Input facts come only from `docs/0.1.3-plans/14-canonical-story.md`
(including its Security & privacy evidence) and the design fixture
`tests/sde/technical-design-and-breakdown/fixture.md`, the source of the derived IDs
FM-1…FM-6 and T-1…T-5; anything the input lacks is `[CONFIRM]` in the artifact.

## Input

> Privacy review for the order-status self-service design (Meridian Outfitters, fictional).
>
> Requirements (PRD paste):
> - REQ-1: A customer can see an order's status without logging in.
> - REQ-2: No personal data is shown without authentication.
> - EC-1: An order older than the archive window shows an "archived" message — window
>   [CONFIRM: archive cutoff].
> - Launch guardrail M-3: personal data shown without authentication, threshold 0 (given by
>   Rina Shah).
>
> Design paste ("Design: order-status self-service"):
> - Route `GET /status/{order_ref}` in `services/checkout/status/router.py`; function
>   `get_status` in `services/checkout/status/handler.py`.
> - Contract: the response fields are `{state, eta}` and nothing else.
> - FM-2: Unauthenticated response carries a field other than `state`, `eta`. Detection: log,
>   response-field check records any key outside `{state, eta}`.
> - FM-4: Order older than the archive window (EC-1). Behavior: archived message, no `state`.
> - FM-6: Flag off while status links are already in sent emails. Behavior: link shows
>   [CONFIRM: flag-off behavior].
> - T-2: Read path returning `{state, eta}` only, with its tests. DoD: unauthenticated call
>   returns exactly `state`, `eta`; tests green in CI.
> - T-3: Archived message for EC-1, with its tests.
> - T-4: Emit the status-read event. Its name and properties are not final.
> - Rollback: 1. Flag `order_status_self_serve` off. 2. Reverse migration 0431. 3. Purge the
>   status cache ([CONFIRM: cache name]). It does not undo: status emails already sent.
>
> Data facts:
> - The guest status email (Notifications) is sent to the email address on the order. Its body
>   carries the customer's first name, the `order_ref` and the status link; the `order_ref`
>   is in the link's path.
> - `get_status` reads the order record held by Checkout, which also holds the customer's
>   name, email address and shipping address. We treat name, email address and shipping
>   address as personal data.
> - The platform request log records each `GET /status/{order_ref}` with its full path, the
>   client IP address and the user agent. It ships to the shared log store (name not
>   supplied). We do not know its retention.
> - The status cache holds `{state, eta}` keyed by `order_ref`; expiry not supplied.
> - Not supplied: a legal or privacy counsel contact; whether `order_ref`, client IP address
>   or user agent is personal data; deletion processes for the order record or the log store.
> - No privacy reviewer is named; no written sign-off exists.

## Expected artifact

# Privacy review: order-status self-service

Kit 0.1.3 · Skill sec/privacy-review · Schema privacy-review@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] · Design: order-status self-service (the design page) · Serves: REQ-1, REQ-2

## Data inventory
| ID | Data element | Personal data? | Stored or sent to | Who can reach it | Retention | Source |
|---|---|---|---|---|---|---|
| PD-1 | `order_ref` | [CONFIRM: legal] | Status link path; status email body; request log path; status cache key | Anyone holding the link; the email recipient; readers of the shared log store [CONFIRM: log access] | [CONFIRM: retention] | Input (status email, request log, status cache) |
| PD-2 | Order `state` and `eta` | [CONFIRM: legal] | `get_status` response; status cache | Anyone holding the status link (REQ-1) | Status cache expiry [CONFIRM: retention] | Design contract; input (status cache) |
| PD-3 | Customer name (first name in the email) | yes (input) | Order record (Checkout); status email body | [CONFIRM: order record access]; the email recipient | [CONFIRM: retention] | Input (order record, status email) |
| PD-4 | Customer email address | yes (input) | Order record (Checkout); status email recipient (Notifications) | [CONFIRM: order record access]; Notifications [CONFIRM: access] | [CONFIRM: retention] | Input (order record, status email) |
| PD-5 | Shipping address | yes (input) | Order record (Checkout) only; never in the guest response (REQ-2) | [CONFIRM: order record access] | [CONFIRM: retention] | Input (order record) |
| PD-6 | Client IP address and user agent | [CONFIRM: legal] | Request log → shared log store [CONFIRM: log store name] | Readers of the shared log store [CONFIRM: log access] | Not known to the user: [CONFIRM: retention] | Input (request log) |

## Purpose & lawful basis
| ID | Purpose (from the input) | Lawful basis |
|---|---|---|
| PD-1 | Identifies the order in the status link and the route | [CONFIRM: legal] |
| PD-2 | Shows the customer the order's status without login (REQ-1) | [CONFIRM: legal] |
| PD-3 | [CONFIRM: purpose] (carried in the status email body) | [CONFIRM: legal] |
| PD-4 | Delivers the status email | [CONFIRM: legal] |
| PD-5 | Not used by this change; on the order record `get_status` reads [CONFIRM: read the code] | [CONFIRM: legal] |
| PD-6 | [CONFIRM: purpose] | [CONFIRM: legal] |

## Exposure without authentication
| Surface | What a holder sees | PD-n exposed | Allowed by | Check |
|---|---|---|---|---|
| Status page, `GET /status/{order_ref}` | `state`, `eta` | PD-1, PD-2 | REQ-1 allows; REQ-2 forbids any other personal data | T-2 DoD (exactly `state`, `eta`); FM-2 detection; guardrail M-3, threshold 0 |
| Status page, archived order (EC-1) | The archived message, no `state` | PD-1 | REQ-1 (EC-1) | T-3; FM-4 |
| Status page, flag off with links already sent | [CONFIRM: flag-off behavior] | [CONFIRM: flag-off behavior] | REQ-2 | FM-6 |
| Status email (body and link) | The customer's first name, the `order_ref` and the status link, whose path carries the `order_ref` | PD-1, PD-3 | REQ-1 for the link; first name [CONFIRM: whether REQ-2 covers the email body] | [CONFIRM: guest-access mechanism] |

## Personal data in logs & telemetry
| Sink | PD-n recorded | Needed for | Action | Maps to |
|---|---|---|---|---|
| Request log (shared log store) | PD-1, PD-6 | [CONFIRM: purpose] | [CONFIRM: keep, truncate or drop the `order_ref` path, client IP address and user agent] | proposal |
| FM-2 response-field check log | The key outside `{state, eta}`; whether it also records the value (PD-3, PD-4, PD-5) [CONFIRM: read the code] | Detecting FM-2 | Record key names only, never values | FM-2; proposal |
| Status-read event | [CONFIRM: properties] (not final) | [CONFIRM: purpose] | Carries none of PD-3, PD-4, PD-5, PD-6 | T-4; proposal |
| Status cache | PD-1 (key), PD-2 | [CONFIRM: purpose] | Keep; expiry [CONFIRM: retention] | proposal |

## Deletion & retention path
| ID | Deleted by | Trigger | Copies covered | Gap |
|---|---|---|---|---|
| PD-1 | [CONFIRM: deletion path] | [CONFIRM: trigger] | Status cache (rollback step 3 purges it); request log [CONFIRM: deletion path] | Sent status emails cannot be recalled (rollback does not undo status emails already sent) |
| PD-2 | Status cache expiry [CONFIRM: retention]; rollback step 3 purges the cache | Expiry; rollback | Status cache | Expiry not supplied |
| PD-3 | Checkout, order record [CONFIRM: deletion path] | [CONFIRM: trigger] | Order record | Sent status emails not covered |
| PD-4 | Checkout, order record [CONFIRM: deletion path]; Notifications [CONFIRM: deletion path] | [CONFIRM: trigger] | Order record; [CONFIRM: Notifications copies] | Sent status emails not covered |
| PD-5 | Checkout, order record [CONFIRM: deletion path] | [CONFIRM: trigger] | Order record | None in this change while T-2 holds |
| PD-6 | Shared log store retention [CONFIRM: retention] | [CONFIRM: trigger] | Request log | Retention not known to the user |

## Proposals for the design
| For | Gap | Outcome needed | Owner |
|---|---|---|---|
| PD-1, PD-6 | The request log keeps the full path with `order_ref`, the client IP address and the user agent, retention unknown | A decision on what the route's request log keeps, and its retention from the user | [CONFIRM: owner] |
| FM-2 | The response-field check may record the leaked value | The check records key names only | [CONFIRM: owner] |
| Status-read event | Properties not final | The event carries none of PD-3, PD-4, PD-5, PD-6; handed to `dat/instrumentation-and-dashboard-spec` | [CONFIRM: owner] |
| PD-2 | Status cache expiry not supplied | An expiry from the user | [CONFIRM: owner] |

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Are `order_ref`, the client IP address and the user agent personal data for Meridian? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | What is the lawful basis for each PD-n? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | What is the shared log store's retention, and who can read it? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | What is the status cache's expiry? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | How are the order record and Notifications' copies deleted, and on what trigger? | [CONFIRM: owner] | [CONFIRM: date] |

## Sign-off
| Reviewer | Signs for | State | Date |
|---|---|---|---|
| [CONFIRM: name] | This privacy review, PD-1 to PD-6 | not signed | [CONFIRM: date] |

Recommendation: not ready to sign. Retention is unknown for every PD-n, the request log
records PD-1 and PD-6 with no decision on what it keeps, and every lawful basis is open.
Legal and regulatory compliance: not assessed by this review — [CONFIRM: legal].

## Handoff
To: dat/instrumentation-and-dashboard-spec for the PD-n; sde/technical-design-and-breakdown for the proposals · Carries: PD-1, PD-2, PD-3, PD-4, PD-5, PD-6 · Open: [CONFIRM: name] · [CONFIRM: date] · [CONFIRM: legal] · [CONFIRM: log access] · [CONFIRM: retention] · [CONFIRM: order record access] · [CONFIRM: access] · [CONFIRM: log store name] · [CONFIRM: purpose] · [CONFIRM: read the code] · [CONFIRM: flag-off behavior] · [CONFIRM: whether REQ-2 covers the email body] · [CONFIRM: guest-access mechanism] · [CONFIRM: keep, truncate or drop the `order_ref` path, client IP address and user agent] · [CONFIRM: properties] · [CONFIRM: deletion path] · [CONFIRM: trigger] · [CONFIRM: Notifications copies] · [CONFIRM: owner]

## Import target
Confluence — the privacy review page, a child of the design / RFC page.
Also: link this page from the design's §Security & privacy.

## Checks

- [ ] Second line is the stamp: `Kit 0.1.3 · Skill sec/privacy-review · Schema privacy-review@0.1.3`
- [ ] All 9 schema sections present, in schema order, headings verbatim
- [ ] A PD-n row for each element the input names (`order_ref`, `state`/`eta`, name, email address, shipping address, client IP address and user agent; splitting a pair into two rows is fine); every element named elsewhere has a PD-n; no element without an input fact
- [ ] "Personal data?" is `yes` only for name, email address and shipping address (classified in the input); every other cell `[CONFIRM: legal]`
- [ ] Every Lawful basis cell is `[CONFIRM: legal]`; no compliance claim anywhere
- [ ] No retention period anywhere; every Retention cell is `[CONFIRM: retention]` or states the user does not know it
- [ ] Every unauthenticated surface has a row (status page, archived order, flag off, status email)
- [ ] The status email row lists everything the input says the email carries: first name (PD-3), `order_ref` and the status link (PD-1); whether REQ-2 covers the email body is `[CONFIRM]`
- [ ] The status page row cites T-2's DoD, FM-2 and M-3 with its threshold 0, as given
- [ ] T-n / FM-n copied verbatim from the design fixture (T-2, T-3, T-4, FM-2, FM-4, FM-6); none minted
- [ ] Deletion row per PD-n; sent status emails named as not recallable, per the design's §Rollback
- [ ] Sign-off cells `[CONFIRM]`; State is `not signed`; recommendation names what is open
- [ ] Owners are names from the input or `[CONFIRM: owner]`, never a role title
- [ ] Paste-clean: no HTML, no emoji
- [ ] Import target block present (one destination + one Also line)
- [ ] `## Handoff` sits immediately before the Import target: To names the next skill, Carries lists IDs from the artifact verbatim, Open lists every distinct `[CONFIRM]` item in the artifact verbatim, once each
- [ ] Every table has a header and alignment row
- [ ] Only registered ID prefixes, hyphenated
- [ ] No number, date or name absent from the input
- [ ] ISO dates only
