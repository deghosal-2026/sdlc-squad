# Threat model: order-status self-service

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] · Design: order-status self-service · Serves: REQ-1, REQ-2

## Scope & assets
| Asset | Where it lives | Source |
|---|---|---|
| Order status `{state, eta}` | Response of `GET /status/{order_ref}` (`get_status` in `services/checkout/status/handler.py`); status cache keyed by `order_ref` | Design paste, Contract; Facts (status cache) |
| Customer name, email address, shipping address | Order record held by Checkout, read by `get_status` | Facts (`get_status` reads the order record); REQ-2; guardrail M-3, threshold 0 (given by Rina Shah) |
| `order_ref`, the value that opens a status | Path of the status link in the guest email; full path in the platform request log; status cache key | Facts (email link, request log, status cache) |
| Request log entries: full path, client IP address, user agent | Shared log store, name not supplied: [CONFIRM: sink] | Facts (platform request log) |
| Integrity of status events | DEP-1 status events from Checkout to the status service | Design paste, Dependencies; FM-3 |
| The guest's ability to trust the status email and link | Status email sent through the DEP-2 template slot (Notifications) | Design paste, DEP-2; survey open end "looks like a phish" × 3 |
| Availability of the status route | `GET /status/{order_ref}` in `services/checkout/status/router.py` | Design paste, Route; Facts (no request limit in the design) |

## Trust boundaries
| Boundary | From → To | Entry point | Authentication |
|---|---|---|---|
| Guest → status route | Internet guest → status service | `GET /status/{order_ref}`, opened from the status email link | No login (REQ-1); what proves the guest may see the order is the design's open question: [CONFIRM: auth mechanism] |
| Status email → guest | Notifications sender → guest inbox | Status email carrying the status link (DEP-2 template slot) | Not supplied: [CONFIRM: auth mechanism] (sender authentication) |
| Checkout events → status service | Checkout → status service | DEP-1 status events | Not supplied: [CONFIRM: auth mechanism] |
| Status service → order record | Status service (`get_status`) → order record held by Checkout | Order-record read in `get_status` | Not supplied: [CONFIRM: auth mechanism] |
| Request log → shared log store | Platform request log → shared log store ([CONFIRM: sink]) | Log shipping of each `GET /status/{order_ref}` record | Not supplied: [CONFIRM: auth mechanism] (who can write and read the store) |

## STRIDE coverage
| Boundary | Spoofing | Tampering | Repudiation | Information disclosure | Denial of service | Elevation of privilege |
|---|---|---|---|---|---|---|
| Guest → status route | TM-1 | n/a: read-only GET with no state change in the design; changing `order_ref` in the path is TM-1 | n/a: unauthenticated read-only route, no action to deny; the request log records each request (Facts) | TM-2, TM-4 | TM-3 | [CONFIRM: not reviewed] (router and handler code not read) |
| Status email → guest | TM-6 | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] (a forwarded email carries a working `order_ref`; depends on Q-1) | [CONFIRM: not reviewed] | n/a: the email grants no access beyond the status link, which is reviewed on Guest → status route |
| Checkout events → status service | [CONFIRM: not reviewed] (event authentication not supplied) | TM-7 | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] (FM-3 covers missing or late events, not an attack on them) | [CONFIRM: not reviewed] |
| Status service → order record | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] (which fields `get_status` reads is not in the input: Q-8) | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] (scope of the status service's access to the order record not supplied) |
| Request log → shared log store | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] | TM-5 | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] |

## Threats
| ID | Boundary | Category | Threat | Mitigation | Maps to | Detection |
|---|---|---|---|---|---|---|
| TM-1 | Guest → status route | Spoofing | A caller who was not sent the status link requests `GET /status/{order_ref}` with a guessed or obtained `order_ref` and reads another order's `state`, `eta` | None in the design: the guest-access mechanism is an open question with no owner, [CONFIRM: auth mechanism] | proposal | FM-1: unrecognised-ref responses above [CONFIRM: threshold] |
| TM-2 | Guest → status route | Information disclosure | The unauthenticated response of `GET /status/{order_ref}` carries a field other than `state`, `eta`, such as the customer's name, email address or shipping address from the order record `get_status` reads (REQ-2; M-3 threshold 0) | Read path returns `{state, eta}` only, with tests; DoD: unauthenticated call returns exactly `state`, `eta`; tests green in CI | T-2 | FM-2: response-field check logs any key outside `{state, eta}` |
| TM-3 | Guest → status route | Denial of service | A caller floods `GET /status/{order_ref}`, loading the status service and the order-record read; no request limit is in the design. The same gap leaves TM-1 guessing unthrottled | None in the design: [CONFIRM: limit] | proposal | [CONFIRM: detection] (FM-1 counts unrecognised refs only, not total volume) |
| TM-4 | Guest → status route | Information disclosure | With `order_status_self_serve` off, links already in sent emails still reach `GET /status/{order_ref}`, and the route's flag-off behavior has not been read, so what it returns to an unauthenticated caller is unknown | None in the design: T-5 makes flag off return prior behavior, and that prior behavior is the unreviewed part, [CONFIRM: flag-off behavior] | proposal | FM-6: `GET /status/{order_ref}` requests while the flag is off |
| TM-5 | Request log → shared log store | Information disclosure | The platform request log ships the full path of each `GET /status/{order_ref}`, which includes the `order_ref` that opens the status, plus client IP address and user agent, to the shared log store; anyone who can read the store can replay the link | None in the design: [CONFIRM: log store access and retention] | proposal | [CONFIRM: detection] |
| TM-6 | Status email → guest | Spoofing | A third party sends a lookalike status email with its own link; the guest cannot tell it from the real one (survey open end "looks like a phish" × 3) | None in the input: sender authentication not supplied, [CONFIRM: auth mechanism] | proposal | [CONFIRM: detection] |
| TM-7 | Checkout events → status service | Tampering | A party other than Checkout sends or alters DEP-1 status events, so guests see a false `state` or `eta` | None in the input: event authentication not supplied, [CONFIRM: auth mechanism] | proposal | [CONFIRM: detection] (FM-3 sees missing or late events, not forged ones) |

## Proposals for the design
| For threat | Gap | Outcome needed | Owner |
|---|---|---|---|
| TM-1 | Nothing in the design proves the person opening `GET /status/{order_ref}` was sent that link; the design's open question has no owner | A status opens only for a requester the link proves was sent it; a guessed `order_ref` reveals nothing about another order | [CONFIRM: owner] |
| TM-3 | No request limit on `GET /status/{order_ref}` and no limit value | A request limit on the route, value [CONFIRM: limit], and a detection signal for volume, [CONFIRM: threshold] | [CONFIRM: owner] |
| TM-4 | The route's flag-off behavior is not read, while sent emails keep calling it | The flag-off response of `GET /status/{order_ref}` is read and shown to return no field beyond `state`, `eta` (or nothing) before the flag is first turned on | [CONFIRM: owner] |
| TM-5 | The working `order_ref`, client IP and user agent land in a shared log store whose name, readers and retention are not supplied | The shared log store does not hold a replayable status link for readers who do not need it; IP and user-agent handling taken to `sec/privacy-review` | [CONFIRM: owner] |
| TM-6 | How the status email's sender is authenticated is not supplied, and guests already read the page as a phish | The guest can tell the real status email from a lookalike; the sender authentication in force is stated | Notifications (contact: Lee Park), [CONFIRM: owner] |
| TM-7 | How Checkout's status events authenticate to the status service is not supplied | Only Checkout can publish or change DEP-1 status events, and the mechanism is stated | Checkout (contact: Dana Ruiz), [CONFIRM: owner] |

## Residual risk
| ID | Residual risk after mitigation | Accepted by | Date |
|---|---|---|---|
| TM-1 | Open: no mitigation is mapped; FM-1 sees guessing only after responses are served | [CONFIRM: name] | [CONFIRM: date] |
| TM-2 | Partly open: T-2 covers the flag-on read path only; `get_status` still reads a record holding name, email and shipping address, and FM-2 logs a stray field only after the response is sent, while M-3's threshold is 0 | [CONFIRM: name] | [CONFIRM: date] |
| TM-3 | Open: no limit and no volume detection | [CONFIRM: name] | [CONFIRM: date] |
| TM-4 | Open: flag-off response unknown; FM-6 counts requests but does not show what they returned | [CONFIRM: name] | [CONFIRM: date] |
| TM-5 | Open: replayable `order_ref` with client IP and user agent in a shared store, readers and retention unknown | [CONFIRM: name] | [CONFIRM: date] |
| TM-6 | Open: sender authentication unknown | [CONFIRM: name] | [CONFIRM: date] |
| TM-7 | Open: event authentication unknown | [CONFIRM: name] | [CONFIRM: date] |

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | How does a status link prove the guest may see the order? (the design's open question) | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | What does `GET /status/{order_ref}` return when `order_status_self_serve` is off? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | What is the shared log store, who can read it, and how long does it keep the full path, client IP and user agent? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | How do Checkout's DEP-1 status events authenticate to the status service? | [CONFIRM: owner] (Checkout contact: Dana Ruiz) | [CONFIRM: date] |
| Q-5 | How is the status email's sender authenticated? | [CONFIRM: owner] (Notifications contact: Lee Park) | [CONFIRM: date] |
| Q-6 | What request limit applies to `GET /status/{order_ref}`? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-7 | What is FM-1's unrecognised-ref threshold? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-8 | Which fields of the order record does `get_status` read: only what yields `state`, `eta`, or the whole record including name, email address and shipping address? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-9 | Who is the security reviewer who signs this threat model? | [CONFIRM: owner] | [CONFIRM: date] |

## Sign-off
| Reviewer | Signs for | State | Date |
|---|---|---|---|
| [CONFIRM: name] | Security review of the order-status self-service design | not signed | [CONFIRM: date] |

Recommendation: not ready to sign. TM-1, TM-3, TM-4, TM-5, TM-6 and TM-7 are open with proposals and no mapped mitigation, and TM-2 holds only once T-2 ships with its tests green. This review is from the pasted design and facts only; `services/checkout/status/router.py` and `services/checkout/status/handler.py` were not read, and personal-data handling in the request log goes to `sec/privacy-review`. Legal and regulatory compliance: not assessed by this review — [CONFIRM: legal].

## Import target
Confluence — the threat model page, a child of the design / RFC page.
Also: link this page from the design's §Security & privacy.
