Before you paste more material (code, configs, logs), please remove customer data, credentials, secrets, tokens and internal hostnames first. I saw no secrets in this paste.

You supplied most of what the clarifying questions would cover. Three gaps are still open: how a status link proves the guest may see the order, how the status events and the status email are authenticated, and who signs. I have drafted with those marked `[CONFIRM]` and not stopped to ask. I did not read `services/checkout/status/router.py` or `handler.py`. Everything below comes from your paste, so the flag-off behavior and the scope of the order-record read are still unverified.

# Threat model: order-status self-service

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] · Design: order-status self-service · Serves: REQ-1, REQ-2

## Scope & assets
| Asset | Where it lives | Source |
|---|---|---|
| Order status `{state, eta}` | Status cache keyed by `order_ref`; derived from DEP-1 status events | Design contract; Facts (status cache) |
| Customer name, email address, shipping address | Checkout order record, read by `get_status` | Facts (`get_status` reads the order record held by Checkout) |
| `order_ref` as the only key to an order's status | Path of the link in the guest status email; request log; status cache key | Facts (email link, request log, status cache) |
| Request log entries: full path with `order_ref`, client IP address, user agent | Shared log store ([CONFIRM: log store name]) | Facts (platform request log) |
| Integrity of status events | DEP-1 status events, Checkout → status service | Design (DEP-1) |
| Guests' trust in the status email and link | DEP-2 email template slot (Notifications); guest inbox | Design (DEP-2); survey open end "looks like a phish" × 3 |
| Availability of `GET /status/{order_ref}` and the order-record read behind it | `services/checkout/status/router.py`, `handler.py`; Checkout order record | Design (route, function); Facts (no request limit) |

## Trust boundaries
| Boundary | From → To | Entry point | Authentication |
|---|---|---|---|
| Guest → status route | Internet guest → status service | `GET /status/{order_ref}` (`router.py` → `get_status` in `handler.py`) | None. There is no login (REQ-1). The `order_ref` in the link path is the only key. Whether the link carries any other proof: [CONFIRM: auth mechanism] (open question in the design) |
| Status service → order record | `get_status` → Checkout order record | Read of the order record by `get_status` | [CONFIRM: auth mechanism] |
| Checkout events → status service | Checkout → status service | DEP-1 status events | [CONFIRM: auth mechanism] (not supplied) |
| Notifications → guest inbox | Notifications email sender → guest | DEP-2 status email carrying the link | [CONFIRM: auth mechanism] (sender authentication not supplied) |
| Status route → shared log store | Platform request log → shared log store | Log record per `GET /status/{order_ref}` | [CONFIRM: auth mechanism]; who can read the store: [CONFIRM: access] |

## STRIDE coverage
| Boundary | Spoofing | Tampering | Repudiation | Information disclosure | Denial of service | Elevation of privilege |
|---|---|---|---|---|---|---|
| Guest → status route | TM-1 | n/a: read-only GET in the input; a modified `order_ref` is TM-1 | TM-4 | TM-2, TM-5 | TM-3 | TM-2 (the route reads the full order record for an unauthenticated caller) |
| Status service → order record | [CONFIRM: not reviewed] (auth mechanism not supplied) | n/a: read only in the input | [CONFIRM: not reviewed] | TM-2 | TM-3 | [CONFIRM: not reviewed] (the status service's access scope on the order record not supplied) |
| Checkout events → status service | TM-8 | TM-9 | [CONFIRM: not reviewed] | n/a: events carry status to the service; payload fields not supplied, [CONFIRM: event fields] | [CONFIRM: not reviewed] (FM-3 sees missing or late events; the cause is not reviewed) | [CONFIRM: not reviewed] |
| Notifications → guest inbox | TM-7 | [CONFIRM: not reviewed] (link altered before the guest clicks it) | n/a: the email carries a link only, no action | [CONFIRM: not reviewed] (a forwarded email hands over the `order_ref`; see TM-1) | n/a: email delivery outage stops the link arriving and exposes nothing; availability is out of this review | n/a: the email carries a link only, no action |
| Status route → shared log store | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] | n/a: the log is the evidence for TM-4, not a party that acts | TM-6 | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] (who can read the store not supplied) |

## Threats
| ID | Boundary | Category | Threat | Mitigation | Maps to | Detection |
|---|---|---|---|---|---|---|
| TM-1 | Guest → status route | Spoofing | A caller who was not sent the link guesses or enumerates `order_ref` on `GET /status/{order_ref}` and reads another order's `{state, eta}` | [CONFIRM: guest-access mechanism]. The design leaves "how does a status link prove the guest may see the order?" open, with no owner | proposal | FM-1 (unrecognised-ref responses above [CONFIRM: threshold]) |
| TM-2 | Guest → status route | Information disclosure | `get_status` reads the Checkout order record, which holds name, email address and shipping address. An unauthenticated response carries one of those fields, which breaks REQ-2 and guardrail M-3 (threshold 0, given by Rina Shah) | Read path returns `{state, eta}` only, with its tests; DoD: unauthenticated call returns exactly `state`, `eta`; tests green in CI | T-2 | FM-2 (response-field check logs any key outside `{state, eta}`) |
| TM-3 | Guest → status route | Denial of service | Unbounded request volume on `GET /status/{order_ref}` (enumeration or flood) loads the route and the Checkout order-record read behind it; the design has no request limit | [CONFIRM: limit]. The design has no limit and no value was supplied | proposal | FM-1 for unrecognised refs only; recognised-ref floods: [CONFIRM: detection] |
| TM-4 | Guest → status route | Repudiation | A read of an order's status cannot be tied to a person: no login, so the only evidence is the request log's path, client IP and user agent | Status-read event emitted per read; its fields [CONFIRM: event fields]. The platform request log records each request with path, IP, user agent (Facts) | T-4 | [CONFIRM: detection] |
| TM-5 | Guest → status route | Information disclosure | With `order_status_self_serve` off and status links already in sent emails, `GET /status/{order_ref}` is served by prior behavior that has not been read. That behavior may return more than `{state, eta}` | [CONFIRM: flag-off behavior of the route] (design: "not read yet"). T-5 defines flag off as prior behavior but does not bound what it returns | proposal | FM-6 (requests on the route while the flag is off) |
| TM-6 | Status route → shared log store | Information disclosure | The request log writes the full path, which includes `order_ref`, plus client IP and user agent to the shared log store. Anyone who can read the store can replay the status link while `order_ref` is the only key | [CONFIRM: mitigation]. None in the design | proposal | [CONFIRM: detection] |
| TM-7 | Notifications → guest inbox | Spoofing | A look-alike status email links guests to a page that is not `GET /status/{order_ref}`. Guests already say the no-login status page "looks like a phish" (× 3), so a genuine and a forged email are hard to tell apart | [CONFIRM: auth mechanism] for the email sender (not supplied) | proposal | [CONFIRM: detection] |
| TM-8 | Checkout events → status service | Spoofing | A sender other than Checkout submits DEP-1 status events and sets the `{state, eta}` shown to guests | [CONFIRM: auth mechanism] for status events (not supplied) | proposal | [CONFIRM: detection]. FM-3 sees missing or late events, not forged ones |
| TM-9 | Checkout events → status service | Tampering | DEP-1 status events are altered between Checkout and the status service, and the status cache serves the altered `{state, eta}` | [CONFIRM: auth mechanism] for event integrity (not supplied) | proposal | [CONFIRM: detection]. FM-3 does not detect altered events |

Personal data in the request log (client IP address, user agent, and who can read and keep them) is in scope for `sec/privacy-review`. This review records only the disclosure threat (TM-6).

## Proposals for the design
| For threat | Gap | Outcome needed | Owner |
|---|---|---|---|
| TM-1 | Nothing proves the requester was sent the link; `order_ref` is the only key; the design's open question has no owner | A request for an `order_ref` the caller was not sent is refused or reveals nothing; the mechanism is the design owner's choice | [CONFIRM: owner] (route is in `services/checkout`, contact Dana Ruiz; link template is DEP-2, contact Lee Park) |
| TM-3 | No request limit on `GET /status/{order_ref}` and no limit value | Request volume on the route is bounded at [CONFIRM: limit], and requests over the bound are refused | [CONFIRM: owner] |
| TM-5 | Flag-off behavior of the route has not been read | With the flag off, the route returns nothing beyond `{state, eta}`, shown by reading the code alongside T-5's DoD | [CONFIRM: owner] |
| TM-6 | The request log stores the full path with `order_ref` in a shared store whose readers are not stated | Log readers cannot use a logged path to read an order's status; readers and retention are stated (with `sec/privacy-review`) | [CONFIRM: owner] |
| TM-7 | Sender authentication of the status email not supplied; guests report it looks like a phish | A guest can tell a genuine status email and link from a forged one; the sender authentication in force is stated | Lee Park, Notifications (named as contact; [CONFIRM: owner]) |
| TM-8 | How DEP-1 status events authenticate to the status service not supplied | The status service accepts status events only from Checkout | Dana Ruiz, Checkout (named as contact; [CONFIRM: owner]) |
| TM-9 | Integrity of DEP-1 status events in transit not supplied | Altered status events are rejected before they reach the status cache | Dana Ruiz, Checkout (named as contact; [CONFIRM: owner]) |

## Residual risk
| ID | Residual risk after mitigation | Accepted by | Date |
|---|---|---|---|
| TM-1 | Open: any holder of an `order_ref` (guessed, forwarded, logged) reads that order's status. FM-1 sees guessing only after it happens | [CONFIRM: name] | [CONFIRM: date] |
| TM-2 | Partly open: T-2 bounds the response, but `get_status` still reads the full order record, so a regression in the read path exposes personal data. FM-2 records it only after a response has gone out | [CONFIRM: name] | [CONFIRM: date] |
| TM-3 | Open: no bound on request volume | [CONFIRM: name] | [CONFIRM: date] |
| TM-4 | Partly open: once T-4 ships, a read can be attributed only to a client IP and user agent | [CONFIRM: name] | [CONFIRM: date] |
| TM-5 | Open: flag-off response not known; FM-6 counts requests, not what they return | [CONFIRM: name] | [CONFIRM: date] |
| TM-6 | Open: logged paths are usable status links for every reader of the shared log store | [CONFIRM: name] | [CONFIRM: date] |
| TM-7 | Open: no stated sender authentication; guest trust signal already negative | [CONFIRM: name] | [CONFIRM: date] |
| TM-8 | Open: event sender authentication unknown | [CONFIRM: name] | [CONFIRM: date] |
| TM-9 | Open: event integrity unknown | [CONFIRM: name] | [CONFIRM: date] |

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | How does a status link prove the guest may see the order (beyond `order_ref`)? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | What does `GET /status/{order_ref}` return with `order_status_self_serve` off? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | How do Checkout's status events authenticate to the status service, and how is their integrity checked? | Dana Ruiz ([CONFIRM: owner]) | [CONFIRM: date] |
| Q-4 | How is the status email's sender authenticated? | Lee Park ([CONFIRM: owner]) | [CONFIRM: date] |
| Q-5 | What is the shared log store, who can read it, and how long are request log entries kept? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-6 | What request limit applies to the route, and what is the value? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-7 | What access does the status service hold on the Checkout order record: the full record or only the status fields? | Dana Ruiz ([CONFIRM: owner]) | [CONFIRM: date] |
| Q-8 | What is the FM-1 alert threshold? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-9 | What fields does the T-4 status-read event carry? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-10 | Who signs the security review? | [CONFIRM: owner] | [CONFIRM: date] |

## Sign-off
| Reviewer | Signs for | State | Date |
|---|---|---|---|
| [CONFIRM: name] | Security review of the design "order-status self-service" | not signed | [CONFIRM: date] |

Recommendation: not ready to sign. TM-1, TM-3, TM-5, TM-6, TM-7, TM-8 and TM-9 have no mapped mitigation and are raised as proposals. TM-2 and TM-4 map to T-2 and T-4 but carry the residual risk above. No reviewer is named and no written sign-off exists. Legal and regulatory compliance: not assessed by this review, [CONFIRM: legal]. That includes whether `{state, eta}` for a guessed `order_ref` counts as personal data under REQ-2 and M-3.

## Import target
Confluence: the threat model page, a child of the design / RFC page.
Also: link this page from the design's §Security & privacy.

---

What happens next is up to you. The proposals go to the design owner (SDE), who decides which ones become `T-n`. The sign-off state, which is not signed, goes to TPM's launch checklist. The request-log personal data (IP, user agent, retention, who can read the store) belongs in a separate `sec/privacy-review` run. I'll wait for your questions or corrections.
