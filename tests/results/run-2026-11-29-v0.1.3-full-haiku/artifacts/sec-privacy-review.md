# Privacy review: order-status self-service

Kit 0.1.3 · Skill sec/privacy-review · Schema privacy-review@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] · Design: order-status self-service · Serves: REQ-1, REQ-2, EC-1

## Data inventory
| ID | Data element | Personal data? | Stored or sent to | Who can reach it | Retention | Source |
|---|---|---|---|---|---|---|
| PD-1 | Customer first name | yes (input treats name as personal data) | Guest status email body (Notifications); Checkout order record | Email recipient (address on the order); Checkout service | [CONFIRM: retention] | Data facts |
| PD-2 | Customer name | yes (input treats name as personal data) | Checkout order record | Checkout service; `get_status` reads the record on the unauthenticated route | [CONFIRM: retention] | Data facts |
| PD-3 | Customer email address | yes (input treats email address as personal data) | Checkout order record; guest status email (sent to) | Checkout service; Notifications | [CONFIRM: retention] | Data facts |
| PD-4 | Shipping address | yes (input treats shipping address as personal data) | Checkout order record | Checkout service; `get_status` reads the record on the unauthenticated route | [CONFIRM: retention] | Data facts |
| PD-5 | order_ref | [CONFIRM: legal] | Route path `GET /status/{order_ref}`; status link in guest email; platform request log (full path); status cache key | Anyone holding the status link; readers of the request log store and the status cache | [CONFIRM: retention] | Design; Data facts |
| PD-6 | Client IP address | [CONFIRM: legal] | Platform request log; shared log store (name not supplied) | [CONFIRM: access] | [CONFIRM: retention] | Data facts |
| PD-7 | User agent | [CONFIRM: legal] | Platform request log; shared log store (name not supplied) | [CONFIRM: access] | [CONFIRM: retention] | Data facts |
| PD-8 | Order status `{state, eta}` | [CONFIRM: legal] | Status cache (keyed by order_ref); response of `GET /status/{order_ref}` | Unauthenticated route callers; cache readers | [CONFIRM: retention] | Design; Data facts |
| PD-9 | Status-read event properties (T-4) | [CONFIRM: legal] | Analytics event sink | [CONFIRM: access] | [CONFIRM: retention] | Design (T-4; name and properties not final) |

## Purpose & lawful basis
| ID | Purpose (from the input) | Lawful basis |
|---|---|---|
| PD-1 | Guest status email to the order address (Notifications) | [CONFIRM: legal] |
| PD-2 | [CONFIRM: purpose] (input gives no purpose for the order record) | [CONFIRM: legal] |
| PD-3 | Address for the guest status email; purpose of the order record copy [CONFIRM: purpose] | [CONFIRM: legal] |
| PD-4 | [CONFIRM: purpose] | [CONFIRM: legal] |
| PD-5 | Identifies the order in the status link and the cache key (design) | [CONFIRM: legal] |
| PD-6 | [CONFIRM: purpose] (request log; no reason in input) | [CONFIRM: legal] |
| PD-7 | [CONFIRM: purpose] (request log; no reason in input) | [CONFIRM: legal] |
| PD-8 | Shows order state and ETA through the self-service route (REQ-1; design contract) | [CONFIRM: legal] |
| PD-9 | [CONFIRM: purpose] | [CONFIRM: legal] |

## Exposure without authentication
| Surface | What a holder sees | PD-n exposed | Allowed by | Check |
|---|---|---|---|---|
| `GET /status/{order_ref}` (`services/checkout/status/router.py`, `get_status` in `handler.py`), normal case | `{state, eta}` only, per the design contract | none in the response; PD-5 is in the request path; PD-8 is returned | REQ-1 allows the status view; REQ-2 forbids personal data | FM-2 detection (response-field check against `{state, eta}`); T-2 DoD; M-3 guardrail, threshold 0 |
| Same route, order older than the archive window (EC-1, FM-4) | "archived" message, no `state` | none stated | EC-1 | T-3 tests; [CONFIRM: archive cutoff] |
| Status link in the guest status email, opened outside login | Email body: first name (PD-1) and order_ref (PD-5) | PD-1, PD-5 | [CONFIRM: requirement] (REQ-2 read against the email body) | [CONFIRM: check] (no T-n or FM-n covers the email body) |
| Same route with the flag off while links are in sent emails (FM-6) | [CONFIRM: flag-off behavior] | [CONFIRM: flag-off behavior] | none | no FM-n or T-n covers flag-off |

## Personal data in logs & telemetry
| Sink | PD-n recorded | Needed for | Action | Maps to |
|---|---|---|---|---|
| Platform request log: each `GET /status/{order_ref}` with full path, client IP and user agent; ships to the shared log store | PD-5, PD-6, PD-7 | [CONFIRM: purpose] | [CONFIRM: action] | proposal |
| Status cache | PD-5 (key), PD-8 | [CONFIRM: purpose] | [CONFIRM: action] | proposal |
| Status-read event (T-4) | PD-9 | [CONFIRM: purpose] | [CONFIRM: action] | T-4 |

## Deletion & retention path
| ID | Deleted by | Trigger | Copies covered | Gap |
|---|---|---|---|---|
| PD-1 | [CONFIRM: deletion path] | [CONFIRM: deletion path] | Checkout order record; guest status email (already sent) | Rollback does not undo sent emails; no step in the input reaches sent-email copies |
| PD-2 | [CONFIRM: deletion path] (order record deletion not supplied) | [CONFIRM: deletion path] | Checkout order record | Deletion process for the order record not supplied |
| PD-3 | [CONFIRM: deletion path] (order record deletion not supplied) | [CONFIRM: deletion path] | Checkout order record; guest status email (already sent) | Deletion process for the order record not supplied; sent-email copies not reached |
| PD-4 | [CONFIRM: deletion path] (order record deletion not supplied) | [CONFIRM: deletion path] | Checkout order record | Deletion process for the order record not supplied |
| PD-5 | Rollback step 3 purges the status cache ([CONFIRM: cache name]) | Manual rollback only | Status cache | Request log and sent-email copies not covered; log store retention unknown |
| PD-6 | [CONFIRM: deletion path] | [CONFIRM: deletion path] | Platform request log; shared log store | Deletion and retention for the log store not supplied |
| PD-7 | [CONFIRM: deletion path] | [CONFIRM: deletion path] | Platform request log; shared log store | Deletion and retention for the log store not supplied |
| PD-8 | Rollback step 3 purges the status cache ([CONFIRM: cache name]) | Manual rollback only | Status cache | No expiry supplied; the cached status persists until a manual purge |
| PD-9 | [CONFIRM: deletion path] | [CONFIRM: deletion path] | Analytics event sink | No deletion path supplied |

## Proposals for the design
| For | Gap | Outcome needed | Owner |
|---|---|---|---|
| PD-5, PD-6, PD-7 | The request log records the full path (order_ref), client IP and user agent, with no stated purpose or retention | A decision on which of the three is logged, truncated or dropped, and the retention period | [CONFIRM: owner] |
| PD-1 | The guest status email body carries the first name, and the email is read outside login | A decision on whether the first name stays in the email body | [CONFIRM: owner] |
| FM-6 | The flag-off behavior for links already in sent emails is not specified | A specified response for existing links when the flag is off | [CONFIRM: owner] |
| PD-8 | The status cache has no expiry | An expiry for the cached `{state, eta}` | [CONFIRM: owner] |
| PD-9 | The event name and properties are not final (T-4) | Confirmation that the event carries no PD-5, PD-6 or PD-7 before the event spec is fixed | [CONFIRM: owner] |

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Are order_ref, client IP address and user agent personal data? ([CONFIRM: legal]) | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | What is the lawful basis for PD-1 to PD-9? ([CONFIRM: legal]) | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | What is the retention for the platform request log and the shared log store (store name not supplied)? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | What is the retention and expiry for the status cache, and what is its name? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | What is the retention for the Checkout order record, and what is its deletion process? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-6 | Is the first name in the guest status email within REQ-2 (no personal data shown without authentication)? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-7 | What is the purpose for the shipping address, client IP address, user agent and PD-9 event properties? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-8 | What is the archive cutoff for EC-1? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-9 | What is the flag-off behavior for links already in sent emails (FM-6)? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-10 | What proves that a guest may see an order beyond knowing order_ref (REQ-1; guest-access mechanism)? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-11 | Who is the privacy or legal counsel contact? ([CONFIRM: legal]) | [CONFIRM: owner] | [CONFIRM: date] |
| Q-12 | Who is the named privacy reviewer, and does a written sign-off exist? | [CONFIRM: owner] | [CONFIRM: date] |

## Sign-off
| Reviewer | Signs for | State | Date |
|---|---|---|---|
| [CONFIRM: name] | Privacy review of order-status self-service (PD-1 to PD-9) | not signed | [CONFIRM: date] |

Recommendation: not ready to sign. Open items that block sign-off: lawful basis and classification of PD-5, PD-6 and PD-7 (Q-1, Q-2); retention for PD-1 to PD-9 (Q-3 to Q-5); deletion paths for PD-1 to PD-4 and PD-9; the unauthenticated email body (PD-1, PD-5) has no check row (Q-6). Legal and regulatory compliance: not assessed by this review — [CONFIRM: legal].

## Handoff
To: tpm/release-readiness-check for the sign-off; sde/technical-design-and-breakdown for the proposals; dat/instrumentation-and-dashboard-spec for PD-9 · Carries: PD-1 to PD-9 · Open: [CONFIRM: legal], [CONFIRM: purpose], [CONFIRM: retention], [CONFIRM: deletion path], [CONFIRM: access], [CONFIRM: storage], [CONFIRM: action], [CONFIRM: cache name], [CONFIRM: event properties], [CONFIRM: flag-off behavior], [CONFIRM: archive cutoff], [CONFIRM: requirement], [CONFIRM: check], [CONFIRM: owner], [CONFIRM: name], [CONFIRM: date]

## Import target
Confluence — the privacy review page, a child of the design / RFC page.
Also: link this page from the design's §Security & privacy.
