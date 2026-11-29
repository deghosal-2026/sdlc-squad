# Threat model: order-status self-service
Kit 0.1.3 · Skill sec/threat-model-and-security-review · Schema threat-model@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] · Design: order-status self-service (Meridian Outfitters) · Serves: REQ-1, REQ-2

## Scope & assets
| Asset | Where it lives | Source |
|---|---|---|
| Order state and eta for one order | Status response from GET /status/{order_ref}; status cache keyed by order_ref | Design contract `{state, eta}`; Facts (status cache) |
| Order record: customer name, email address, shipping address | Checkout order record, read by `get_status` | Facts (`get_status` reads the Checkout order record) |
| order_ref | Path of the status link in the guest email; route path; request log; cache key | Facts (status email link; request log; status cache) |
| Request log entries: full path, client IP address, user agent | Platform request log, shipped to the shared log store ([CONFIRM: log store]) | Facts (platform request log) |
| Status events (availability of status data) | DEP-1 status events from Checkout | Design dependencies (DEP-1) |
| Status link in the guest email | DEP-2 email template slot, Notifications | Design dependencies (DEP-2); Facts (status email carries the link) |

## Trust boundaries
| Boundary | From → To | Entry point | Authentication |
|---|---|---|---|
| Guest status route | Internet guest → status route (`services/checkout/status/router.py`, `get_status` in `handler.py`) | GET /status/{order_ref}, linked from the status email | None (REQ-1: no login). Whether the order_ref proves the guest may see the order: [CONFIRM: guest-access mechanism] |
| Status events in | Checkout → status service | DEP-1 status events | [CONFIRM: auth mechanism] (not supplied) |
| Status email out | Notifications → guest mailbox | Status link in the email (DEP-2) | Sender authentication: [CONFIRM: auth mechanism] (not supplied) |
| Request logging | Status route → platform request log → shared log store | Request log write for each GET /status/{order_ref} | [CONFIRM: log access] |
| Order record read | Status handler → Checkout order record | Read in `get_status` | [CONFIRM: auth mechanism] (internal read path not described) |

## STRIDE coverage
| Boundary | Spoofing | Tampering | Repudiation | Information disclosure | Denial of service | Elevation of privilege |
|---|---|---|---|---|---|---|
| Guest status route | TM-1 | [CONFIRM: not reviewed] (no validation rule for order_ref in the input) | n/a: the guest is anonymous; every request is logged (Facts) | TM-4 | TM-2 | TM-8 |
| Status events in | TM-5 | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] | TM-6 | [CONFIRM: not reviewed] |
| Status email out | TM-9 | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] |
| Request logging | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] | TM-3 | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] |
| Order record read | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] | TM-7 | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] |

## Threats
| ID | Boundary | Category | Threat | Mitigation | Maps to | Detection |
|---|---|---|---|---|---|---|
| TM-1 | Guest status route | Spoofing | A guest presents a guessed order_ref and is served another order's state and eta. | None in the design. The open question on how a status link proves the guest may see the order has no owner. | proposal | FM-1 (metric on unrecognised-ref responses above [CONFIRM: threshold]); detects guessing, does not prevent it |
| TM-2 | Guest status route | Denial of service | Unauthenticated requests to GET /status/{order_ref} have no request limit, so request volume can load the status service and the log store. | None in the design. No limit value is given ([CONFIRM: limit]). | proposal | [CONFIRM: detection] (FM-1 counts unrecognised refs, not request volume) |
| TM-3 | Request logging | Information disclosure | Each request is logged with its full path (which contains order_ref), client IP address and user agent in the shared log store, readable by [CONFIRM: log access] and kept for [CONFIRM: retention]. | None in the design. | proposal | [CONFIRM: detection]. Personal-data inventory and retention go to sec/privacy-review. |
| TM-4 | Guest status route | Information disclosure | The unauthenticated response carries a field other than state and eta, for example a field from the Checkout order record (name, email address, shipping address). | T-2: read path returns `{state, eta}` only, with its tests; DoD: unauthenticated call returns exactly state and eta. | T-2 | FM-2 (response-field check logs any key outside `{state, eta}`) |
| TM-5 | Status events in | Spoofing | Status events from Checkout can be forged or replayed, setting a false state or eta for an order. | None in the design. Event authentication is not supplied ([CONFIRM: auth mechanism]). | proposal | [CONFIRM: detection] (FM-3 sees missing or late events, not forged ones) |
| TM-6 | Status events in | Denial of service | DEP-1 status events are missing or late, so the route serves an outdated state and eta. | None in the design. | proposal | FM-3 (metric, age of the newest status event per order); detection only |
| TM-7 | Order record read | Information disclosure | `get_status` reads the Checkout order record, which holds name, email address and shipping address. The read scope is not stated, so personal data enters the request path even though the response is limited. | T-2 limits the response only. The read scope is not stated. | proposal | [CONFIRM: detection] |
| TM-8 | Guest status route | Elevation of privilege | With the flag off, the route may still serve state and eta to unauthenticated callers, because its flag-off behaviour has not been read ([CONFIRM: flag-off behavior]). | T-5: flag wiring, default off; DoD: flag off gives prior behavior, flag on gives the T-2 path, both shown by a second engineer. | T-5 | FM-6 (metric, GET /status/{order_ref} requests while the flag is off); detects, does not prevent |
| TM-9 | Status email out | Spoofing | A look-alike status email, or a status link in a phishing email, cannot be told apart from the real one by the guest. Survey open ends already say the no-login status page "looks like a phish" (3 responses, user-reported). | None in the design. Sender authentication is not supplied ([CONFIRM: auth mechanism]). DEP-2 supplies the template slot only. | proposal | [CONFIRM: detection] |

## Proposals for the design
| For threat | Gap | Outcome needed | Owner |
|---|---|---|---|
| TM-1 | No mechanism proves the guest may see the order; owner not set. | A named guest-access mechanism in the design, with its tests. | Checkout contact Dana Ruiz [CONFIRM: owner] |
| TM-2 | No request limit on the route; no limit value. | A limit value from the user and a named enforcement point. | Checkout contact Dana Ruiz [CONFIRM: owner] |
| TM-3 | Logged fields, log store access and retention are not stated. | A decision on which fields are logged; stated access and retention for the log store. | [CONFIRM: owner] |
| TM-5 | Event authentication is not stated. | A named authentication mechanism for DEP-1 events. | Checkout contact Dana Ruiz [CONFIRM: owner] |
| TM-6 | No stated behaviour when DEP-1 events are late or missing. | A stated behaviour for the route when status is stale. | Checkout contact Dana Ruiz [CONFIRM: owner] |
| TM-7 | Read scope of `get_status` is not stated. | `get_status` reads only the fields `{state, eta}` need, or the design says why it reads more. | Checkout contact Dana Ruiz [CONFIRM: owner] |
| TM-8 | Flag-off behaviour of the route has not been read. | Flag-off response stated and tested. | [CONFIRM: owner] (T-5 owner not named) |
| TM-9 | Sender authentication for the status email is not stated. | A named sender authentication mechanism for the status email. | Notifications contact Lee Park [CONFIRM: owner] |

## Residual risk
| ID | Residual risk after mitigation | Accepted by | Date |
|---|---|---|---|
| TM-1 | Guessing of order_ref remains possible; only detection (FM-1) is mapped. | [CONFIRM: name] | [CONFIRM: date] |
| TM-2 | Unlimited requests remain possible; no mapped control. | [CONFIRM: name] | [CONFIRM: date] |
| TM-3 | Full path, client IP address and user agent stay in the log store. | [CONFIRM: name] | [CONFIRM: date] |
| TM-5 | Forged or replayed events are not prevented. | [CONFIRM: name] | [CONFIRM: date] |
| TM-6 | Stale state can be served until detected. | [CONFIRM: name] | [CONFIRM: date] |
| TM-7 | Personal data is read into the request path; T-2 does not limit the read. | [CONFIRM: name] | [CONFIRM: date] |
| TM-8 | Flag-off exposure is unknown until the flag-off behaviour is read. | [CONFIRM: name] | [CONFIRM: date] |
| TM-9 | A look-alike status email is not prevented. | [CONFIRM: name] | [CONFIRM: date] |

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | How does a status link prove the guest may see the order? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | What request limit applies to GET /status/{order_ref}, and where is it enforced? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | What is the threshold for unrecognised-ref responses in the FM-1 metric? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | How do Checkout status events authenticate to the status service? | Dana Ruiz (Checkout contact) [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | How is the status email's sender authenticated? | Lee Park (Notifications contact) [CONFIRM: owner] | [CONFIRM: date] |
| Q-6 | What does GET /status/{order_ref} return with the flag off, given that status links already sit in sent emails? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-7 | Which log store receives the request log, who can read it, and how long is it kept? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-8 | Does `get_status` read only the fields `{state, eta}` need from the Checkout order record? | Dana Ruiz (Checkout contact) [CONFIRM: owner] | [CONFIRM: date] |
| Q-9 | Who is the security reviewer, and will a written, dated sign-off be given? | [CONFIRM: name] | [CONFIRM: date] |

## Sign-off
| Reviewer | Signs for | State | Date |
|---|---|---|---|
| [CONFIRM: name] | Threat model and security review, TM-1 to TM-9 | not signed | [CONFIRM: date] |

Recommendation: not ready to sign. Open: TM-1, TM-2, TM-3, TM-5, TM-6, TM-7, TM-8, TM-9. TM-4 maps to T-2 and can be checked once T-2 ships with its tests. M-3 (personal data shown without authentication, threshold 0) is measured only by FM-2's response-field check; the design does not say it is wired to M-3 ([CONFIRM: owner]). Legal and regulatory compliance: not assessed by this review — [CONFIRM: legal].

## Handoff
To: sde/technical-design-and-breakdown for the proposals; tpm/release-readiness-check for the sign-off state; sre/write-runbook-and-handoff for the FM-1 and FM-6 detection paths · Carries: TM-1, TM-2, TM-3, TM-4, TM-5, TM-6, TM-7, TM-8, TM-9, Q-1 to Q-9 · Open: [CONFIRM: guest-access mechanism] · [CONFIRM: auth mechanism] · [CONFIRM: flag-off behavior] · [CONFIRM: limit] · [CONFIRM: threshold] · [CONFIRM: retention] · [CONFIRM: log access] · [CONFIRM: log store] · [CONFIRM: detection] · [CONFIRM: not reviewed] · [CONFIRM: owner] · [CONFIRM: name] · [CONFIRM: date] · [CONFIRM: legal]

## Import target
Confluence — the threat model page, a child of the design / RFC page.
Also: link this page from the design's §Security & privacy.
