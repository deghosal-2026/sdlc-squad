# Privacy review: order-status self-service

Kit 0.1.3 · Skill sec/privacy-review · Schema privacy-review@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] · Design: order-status self-service · Serves: REQ-1, REQ-2, EC-1, M-3

## Data inventory
| ID | Data element | Personal data? | Stored or sent to | Who can reach it | Retention | Source |
|---|---|---|---|---|---|---|
| PD-1 | Customer name: first name in the guest status email body; full name on the order record | yes (input: name treated as personal data) | Guest status email (Notifications), sent to the address on the order; Checkout order record, read by get_status | Email recipient; readers of the Checkout order record [CONFIRM: access] | [CONFIRM: retention] | Data facts |
| PD-2 | Customer email address | yes (input: treated as personal data) | Checkout order record; guest status email recipient (Notifications) | Checkout order record readers [CONFIRM: access]; email recipient | [CONFIRM: retention] | Data facts |
| PD-3 | Shipping address | yes (input: treated as personal data) | Checkout order record | Checkout order record readers [CONFIRM: access] | [CONFIRM: retention] | Data facts |
| PD-4 | order_ref: in the status link path (email), the route path GET /status/{order_ref}, the request log, and the status cache key | [CONFIRM: legal] | Status link in the guest email (Notifications); platform request log, shared log store [CONFIRM: sink]; status cache | Anyone holding the link or the path; the route is unauthenticated | [CONFIRM: retention] | Design; Data facts |
| PD-5 | Client IP address | [CONFIRM: legal] | Platform request log, shared log store [CONFIRM: sink] | Log store readers [CONFIRM: access] | [CONFIRM: retention] | Data facts |
| PD-6 | User agent | [CONFIRM: legal] | Platform request log, shared log store [CONFIRM: sink] | Log store readers [CONFIRM: access] | [CONFIRM: retention] | Data facts |
| PD-7 | Order status: state and eta | [CONFIRM: legal] | Status cache, keyed by order_ref; response of GET /status/{order_ref} | Anyone who calls the unauthenticated route | [CONFIRM: retention] | Design (contract); Data facts |

## Purpose & lawful basis
| ID | Purpose (from the input) | Lawful basis |
|---|---|---|
| PD-1 | Guest status email to the address on the order. Purpose of the first name in the body: [CONFIRM: purpose] | [CONFIRM: legal] |
| PD-2 | Send the guest status email to the address on the order | [CONFIRM: legal] |
| PD-3 | [CONFIRM: purpose] (held in the Checkout order record; no purpose given for the status feature) | [CONFIRM: legal] |
| PD-4 | Identifies the order in the status link (REQ-1) | [CONFIRM: legal] |
| PD-5 | [CONFIRM: purpose] | [CONFIRM: legal] |
| PD-6 | [CONFIRM: purpose] | [CONFIRM: legal] |
| PD-7 | Show the order's status without login (REQ-1) | [CONFIRM: legal] |

## Exposure without authentication
| Surface | What a holder sees | PD-n exposed | Allowed by | Check |
|---|---|---|---|---|
| GET /status/{order_ref} (services/checkout/status/router.py; get_status in services/checkout/status/handler.py) | {state, eta} for a valid order_ref (contract: those fields and nothing else) | PD-4 (in the path); PD-7 (state, eta) | REQ-1 allows status without login; REQ-2 forbids personal data without login | FM-2 detection (response-field check for any key outside {state, eta}); T-2 DoD (unauthenticated call returns exactly state, eta); M-3 guardrail, threshold 0 |
| GET /status/{order_ref} for an order past the archive window | "archived" message; no state | none (FM-4 behavior) | EC-1; FM-4 | T-3 tests; archive cutoff [CONFIRM: archive cutoff] |
| Status link in the guest status email (Notifications) | Opens GET /status/{order_ref} | PD-4 (in the link); PD-1 (first name in the email body, not on the status response) | REQ-1 | Email body content check [CONFIRM: fields] |

## Personal data in logs & telemetry
| Sink | PD-n recorded | Needed for | Action | Maps to |
|---|---|---|---|---|
| Platform request log, shared log store [CONFIRM: sink]: each GET /status/{order_ref} with its full path | PD-4 (path), PD-5 (client IP), PD-6 (user agent) | [CONFIRM: purpose] | [CONFIRM: log action] | proposal |
| FM-2 response-field check log | [CONFIRM: fields] | Detecting FM-2 (design) | [CONFIRM: log action] | FM-2 |
| Status cache keyed by order_ref | PD-4 (key), PD-7 (value) | [CONFIRM: purpose] | [CONFIRM: log action] | proposal |
| Status-read event (T-4): name and properties not final | [CONFIRM: event properties] | Emitting the status-read event (T-4) | [CONFIRM: log action] | T-4 |

## Deletion & retention path
| ID | Deleted by | Trigger | Copies covered | Gap |
|---|---|---|---|---|
| PD-1 | [CONFIRM: deletion path] for the Checkout order record | [CONFIRM: deletion path] | Checkout order record | No deletion process supplied for the order record. Status emails already sent are not undone by rollback (design: "It does not undo: status emails already sent"). |
| PD-2 | [CONFIRM: deletion path] | [CONFIRM: deletion path] | Checkout order record | No deletion process supplied; sent emails not covered. |
| PD-3 | [CONFIRM: deletion path] | [CONFIRM: deletion path] | Checkout order record | No deletion process supplied. |
| PD-4 | Rollback step 3 purges the status cache ([CONFIRM: cache name]) | Rollback step 3 only | Status cache | Request log, sent emails and the Checkout record are not covered by any named step. |
| PD-5 | [CONFIRM: deletion path] | [CONFIRM: deletion path] | Shared log store [CONFIRM: sink] | No retention or deletion supplied for the log store. |
| PD-6 | [CONFIRM: deletion path] | [CONFIRM: deletion path] | Shared log store [CONFIRM: sink] | No retention or deletion supplied for the log store. |
| PD-7 | Rollback step 3 purges the status cache ([CONFIRM: cache name]) | Rollback step 3 only | Status cache | Expiry not supplied. |

## Proposals for the design
| For | Gap | Outcome needed | Owner |
|---|---|---|---|
| PD-5, PD-6 | The request log records client IP and user agent on every status read; no purpose or retention given | Decide whether IP and user agent are needed. If not, drop them from the log. If yes, state the purpose and retention. | [CONFIRM: owner] |
| PD-4 | The full order_ref path is logged, and order_ref is in the email link | A log action for the path (keep, truncate or drop), once the personal-data status of order_ref is decided (Q-1) | [CONFIRM: owner] |
| PD-1, PD-2, PD-3 | No deletion process supplied for the Checkout order record | A stated deletion path and trigger for the order record, including copies in sent emails | [CONFIRM: owner] |
| PD-7 | Status cache expiry not supplied | A stated expiry from the owner | [CONFIRM: owner] |
| FM-6 | Flag-off behavior for links already in sent emails is not supplied | A stated behavior, and whether it exposes PD-1 to PD-4 | [CONFIRM: owner] |
| T-4 | Event name and properties not final | A property list with personal-data classification before the event ships | [CONFIRM: owner] |

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Is order_ref personal data? The input leaves it open. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | Are client IP address and user agent personal data (lawful basis [CONFIRM: legal]), and why does the request log record them? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | What is the retention of the shared log store [CONFIRM: sink], and the expiry of the status cache? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | What deletion processes exist for the Checkout order record and for the log store? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | Name of the status cache for rollback step 3: [CONFIRM: cache name] | [CONFIRM: owner] | [CONFIRM: date] |
| Q-6 | Does get_status read PD-1 to PD-3 from the Checkout order record, or only state and eta? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-7 | Is the archive window (EC-1, [CONFIRM: archive cutoff]) a retention period for the order record? Does an archived order keep PD-1 to PD-3? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-8 | Flag-off behavior for FM-6: [CONFIRM: flag-off behavior] | [CONFIRM: owner] | [CONFIRM: date] |
| Q-9 | Which threat (TM-n) covers guessing of order_ref on the unauthenticated route? The input carries no TM-n: [CONFIRM: TM-n] | [CONFIRM: owner] | [CONFIRM: date] |
| Q-10 | Which counsel or privacy contact answers the lawful basis for PD-1 to PD-7? Not supplied: [CONFIRM: legal] | [CONFIRM: owner] | [CONFIRM: date] |
| Q-11 | Which fields does the FM-2 response-field check log record? [CONFIRM: fields] | [CONFIRM: owner] | [CONFIRM: date] |
| Q-12 | What are the T-4 event name and properties? [CONFIRM: event properties] | [CONFIRM: owner] | [CONFIRM: date] |
| Q-13 | Who is the privacy reviewer, and will they sign? No reviewer is named and no written sign-off exists: [CONFIRM: name] | [CONFIRM: owner] | [CONFIRM: date] |

## Sign-off
| Reviewer | Signs for | State | Date |
|---|---|---|---|
| [CONFIRM: name] | Privacy & data-protection review: order-status self-service | not signed | [CONFIRM: date] |

Recommendation: not ready to sign. Open items: PD-4, PD-5 and PD-6 (personal-data status and log retention; Q-1, Q-2, Q-3); PD-1 to PD-3 (no deletion path; Q-4); PD-7 (cache expiry; Q-3); FM-6 flag-off behavior (Q-8). Legal and regulatory compliance: not assessed by this review — [CONFIRM: legal].

## Handoff
To: sde/technical-design-and-breakdown (proposals for the design, FM-6 and log actions); dat/instrumentation-and-dashboard-spec (T-4 event properties); tpm/release-readiness-check for the sign-off state · Carries: PD-1, PD-2, PD-3, PD-4, PD-5, PD-6, PD-7 · Open: [CONFIRM: legal], [CONFIRM: TM-n], [CONFIRM: retention], [CONFIRM: deletion path], [CONFIRM: purpose], [CONFIRM: access], [CONFIRM: sink], [CONFIRM: fields], [CONFIRM: log action], [CONFIRM: flag-off behavior], [CONFIRM: cache name], [CONFIRM: archive cutoff], [CONFIRM: event properties], [CONFIRM: owner], [CONFIRM: name], [CONFIRM: date]

## Import target
Confluence — the privacy review page, a child of the design / RFC page.
Also: link this page from the design's §Security & privacy.
