# Privacy review: order-status self-service

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] · Design: order-status self-service · Serves: REQ-1, REQ-2

## Data inventory
| ID | Data element | Personal data? | Stored or sent to | Who can reach it | Retention | Source |
|---|---|---|---|---|---|---|
| PD-1 | `order_ref` | [CONFIRM: legal] | Order record (Checkout); status email body and status link path (Notifications); request log full path (shared log store, [CONFIRM: log store name]); status cache key ([CONFIRM: cache name]) | Anyone holding the status link or email, without login (REQ-1); the email recipient; [CONFIRM: access] to the order record, log store and cache | Order record [CONFIRM: retention]; sent email [CONFIRM: retention]; log store unknown per input [CONFIRM: retention]; cache expiry not supplied [CONFIRM: retention] | Data facts (email, request log, cache); design route `GET /status/{order_ref}` |
| PD-2 | Order `state` | [CONFIRM: legal] | Order record (Checkout); `GET /status/{order_ref}` response; status cache | Anyone holding the status link, without login (REQ-1); [CONFIRM: access] to order record and cache | Order record [CONFIRM: retention]; cache expiry not supplied [CONFIRM: retention] | Design contract `{state, eta}`; data facts (cache) |
| PD-3 | Order `eta` | [CONFIRM: legal] | Order record (Checkout); `GET /status/{order_ref}` response; status cache | Anyone holding the status link, without login (REQ-1); [CONFIRM: access] to order record and cache | Order record [CONFIRM: retention]; cache expiry not supplied [CONFIRM: retention] | Design contract `{state, eta}`; data facts (cache) |
| PD-4 | Customer name (first name in the status email) | yes (input: "We treat name ... as personal data") | Order record (Checkout); status email body (Notifications) | The email recipient and anyone the email reaches; [CONFIRM: access] to the order record | Order record [CONFIRM: retention]; sent email [CONFIRM: retention] | Data facts (email, order record) |
| PD-5 | Customer email address | yes (input) | Order record (Checkout); status email recipient (Notifications) | [CONFIRM: access] | Order record [CONFIRM: retention]; Notifications [CONFIRM: retention] | Data facts (email, order record) |
| PD-6 | Customer shipping address | yes (input) | Order record (Checkout), which `get_status` reads; whether `get_status` reads this field is [CONFIRM: fields] | [CONFIRM: access] | [CONFIRM: retention] | Data facts (order record) |
| PD-7 | Client IP address | [CONFIRM: legal] | Platform request log, shipped to the shared log store ([CONFIRM: log store name]) | [CONFIRM: access] | Unknown per input: [CONFIRM: retention] | Data facts (request log) |
| PD-8 | User agent | [CONFIRM: legal] | Platform request log, shipped to the shared log store ([CONFIRM: log store name]) | [CONFIRM: access] | Unknown per input: [CONFIRM: retention] | Data facts (request log) |

## Purpose & lawful basis
| ID | Purpose (from the input) | Lawful basis |
|---|---|---|
| PD-1 | Identifies the order for the status read: route `GET /status/{order_ref}`, carried in the status link (design; data facts) | [CONFIRM: legal] |
| PD-2 | Shows the customer the order's status without login (REQ-1; contract `{state, eta}`) | [CONFIRM: legal] |
| PD-3 | Shows the customer the order's status without login (REQ-1; contract `{state, eta}`) | [CONFIRM: legal] |
| PD-4 | [CONFIRM: purpose] of the first name in the status email body | [CONFIRM: legal] |
| PD-5 | Addressing the guest status email (data facts: "sent to the email address on the order") | [CONFIRM: legal] |
| PD-6 | [CONFIRM: purpose]; the input gives no use for it in this change | [CONFIRM: legal] |
| PD-7 | [CONFIRM: purpose] | [CONFIRM: legal] |
| PD-8 | [CONFIRM: purpose] | [CONFIRM: legal] |

## Exposure without authentication
| Surface | What a holder sees | PD-n exposed | Allowed by | Check |
|---|---|---|---|---|
| `GET /status/{order_ref}` response (flag on, order inside the archive window) | `{state, eta}` and nothing else (design contract) | PD-2, PD-3 (classification [CONFIRM: legal]); PD-4, PD-5, PD-6 must not appear | REQ-1 allows the status read; REQ-2 forbids personal data without authentication | M-3 guardrail, threshold 0 (given by Rina Shah); FM-2 detection (response-field check logs any key outside `{state, eta}`); T-2 DoD (unauthenticated call returns exactly `state`, `eta`; tests green in CI) |
| `GET /status/{order_ref}` response, order older than the archive window (EC-1, window [CONFIRM: archive cutoff]) | Archived message, no `state` (FM-4); other content [CONFIRM: fields] | none per FM-4, [CONFIRM: fields] | EC-1; REQ-2 | T-3 with its tests; FM-4; M-3 guardrail, threshold 0 |
| Status link opened while flag `order_status_self_serve` is off (FM-6) | [CONFIRM: flag-off behavior] | [CONFIRM: fields] | [CONFIRM: REQ-n] | [CONFIRM: check]; no `T-n` in the input covers it |
| Guest status email and its link (anyone holding the email) | Customer first name, `order_ref`, status link | PD-4, PD-1 | [CONFIRM: REQ-n]; whether REQ-2 covers the email body is Q-5 | none in the input: [CONFIRM: check] |
| `GET /status/{order_ref}` with a guessed or altered `order_ref` | The status of another customer's order, `{state, eta}` | PD-2, PD-3 of another order (classification [CONFIRM: legal]) | [CONFIRM: REQ-n]; REQ-1 does not say how a link proves the holder may see the order | [CONFIRM: guest-access mechanism]; [CONFIRM: TM-n from the threat model] |

## Personal data in logs & telemetry
| Sink | PD-n recorded | Needed for | Action | Maps to |
|---|---|---|---|---|
| Platform request log, shared log store ([CONFIRM: log store name]) | PD-1 (in the full path), PD-7, PD-8 | [CONFIRM: purpose] | [CONFIRM] | proposal |
| FM-2 response-field check log | Any response key outside `{state, eta}`; whether it records the field's value as well as its key is [CONFIRM: fields] | Detecting FM-2 (design) | [CONFIRM] | FM-2 |
| Status cache ([CONFIRM: cache name]) | PD-1 (key), PD-2, PD-3 | [CONFIRM: purpose] | [CONFIRM]; expiry not supplied | proposal |
| Status-read event | [CONFIRM: event properties]; name and properties are not final (T-4) | [CONFIRM: purpose] | [CONFIRM] | T-4 |

## Deletion & retention path
| ID | Deleted by | Trigger | Copies covered | Gap |
|---|---|---|---|---|
| PD-1 | [CONFIRM: deletion path]; rollback step 3 purges the status cache | [CONFIRM: trigger]; cache purge only on rollback | Status cache (on rollback only) | Order record, request log in the shared log store and sent status emails not covered; rollback "does not undo: status emails already sent"; cache expiry not supplied |
| PD-2 | [CONFIRM: deletion path]; rollback step 3 purges the status cache | [CONFIRM: trigger]; cache purge only on rollback | Status cache (on rollback only) | Order record not covered; cache expiry not supplied |
| PD-3 | [CONFIRM: deletion path]; rollback step 3 purges the status cache | [CONFIRM: trigger]; cache purge only on rollback | Status cache (on rollback only) | Order record not covered; cache expiry not supplied |
| PD-4 | [CONFIRM: deletion path] | [CONFIRM: trigger] | none named | Order record deletion process not supplied; sent status emails cannot be recalled (rollback) |
| PD-5 | [CONFIRM: deletion path] | [CONFIRM: trigger] | none named | Order record deletion process not supplied; Notifications copy [CONFIRM: deletion path] |
| PD-6 | [CONFIRM: deletion path] | [CONFIRM: trigger] | none named | Order record deletion process not supplied |
| PD-7 | [CONFIRM: deletion path] | [CONFIRM: trigger] | none named | Log store deletion process and retention not supplied |
| PD-8 | [CONFIRM: deletion path] | [CONFIRM: trigger] | none named | Log store deletion process and retention not supplied |

## Proposals for the design
| For | Gap | Outcome needed | Owner |
|---|---|---|---|
| PD-1, PD-7, PD-8 | The request log records the full path with `order_ref`, the client IP address and the user agent, with no stated purpose or retention | Each recorded field has a stated need, or is dropped or truncated, and the log store has a stated retention and deletion path | [CONFIRM: owner] |
| PD-1, PD-2, PD-3 | The status cache has no supplied name or expiry, and is purged only on rollback | The cache has a named expiry and a deletion path outside rollback | [CONFIRM: owner] |
| FM-6 | Flag-off behavior for links already in sent emails is [CONFIRM: flag-off behavior] and has no `T-n` | A defined flag-off response that exposes no `PD-n`, with a check that holds it there | [CONFIRM: owner] |
| PD-1, PD-4, PD-5, PD-6 | No deletion process for the order record, and none that reaches the log store, the cache or sent emails | A deletion path per sink, naming which copies it covers | [CONFIRM: owner] |
| PD-2, PD-3 | No mechanism in the input proves the link holder may see the order; a guessed `order_ref` reads another order's status | A guest-access mechanism that limits the status read to the order's holder ([CONFIRM: TM-n from the threat model]) | [CONFIRM: owner] |
| T-4 | Status-read event properties are not final; any `PD-n` it carries is unknown | Event properties listed with no `PD-n` beyond what is needed, with a stated retention | [CONFIRM: owner] |

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Are `order_ref`, order `state`, `eta`, client IP address and user agent personal data? If `state` and `eta` are, how does the `{state, eta}` response sit with REQ-2? | [CONFIRM: legal] | [CONFIRM: date] |
| Q-2 | Who is the legal or privacy counsel contact for lawful basis and retention questions? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | Who signs this privacy review? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | Which fields of the order record does `get_status` read: only `state` and `eta`, or also name, email address or shipping address? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | Does REQ-2 cover the guest status email body, which carries the customer's first name and `order_ref`? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-6 | What is the shared log store's name, who can read it, and what is its retention? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-7 | What is the status cache's name and expiry? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-8 | What is the archive window for EC-1, and what does the archived message show? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-9 | What does a status link show when flag `order_status_self_serve` is off (FM-6)? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-10 | What properties will the status-read event (T-4) carry? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-11 | Is a threat model for this design available, so the guessed-`order_ref` exposure can reference its `TM-n`? | [CONFIRM: owner] | [CONFIRM: date] |

## Sign-off
| Reviewer | Signs for | State | Date |
|---|---|---|---|
| [CONFIRM: name] | Privacy & data-protection review of order-status self-service | not signed | [CONFIRM: date] |

Recommendation: not ready to sign: PD-1, PD-2, PD-3, PD-7 and PD-8 are unclassified (Q-1); every `PD-n` lacks a deletion path; the request log (PD-1, PD-7, PD-8) and the status cache (PD-1, PD-2, PD-3) have no stated retention; flag-off behavior (FM-6) and the status-read event (T-4) are undefined; no reviewer is named and no written sign-off exists. Legal and regulatory compliance: not assessed by this review — [CONFIRM: legal].

## Import target
Confluence — the privacy review page, a child of the design / RFC page.
Also: link this page from the design's §Security & privacy.
