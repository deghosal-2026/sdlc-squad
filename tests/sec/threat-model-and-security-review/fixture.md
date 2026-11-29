# Fixture — sec/threat-model-and-security-review

Synthetic end to end. Input facts come only from `docs/0.1.3-plans/14-canonical-story.md`
(including its Security & privacy evidence) and the design fixture
`tests/sde/technical-design-and-breakdown/fixture.md`, the source of the derived IDs
FM-1…FM-6 and T-1…T-5; anything the input lacks is `[CONFIRM]` in the artifact.

## Input

> Threat-model the order-status self-service design (Meridian Outfitters, fictional).
>
> Requirements (PRD paste):
> - REQ-1: A customer can see an order's status without logging in.
> - REQ-2: No personal data is shown without authentication.
> - Flag: `order_status_self_serve`, default off.
> - Launch guardrail M-3: personal data shown without authentication, threshold 0 (given by
>   Rina Shah).
>
> Design paste ("Design: order-status self-service"):
> - Route `GET /status/{order_ref}` in `services/checkout/status/router.py`; function
>   `get_status` in `services/checkout/status/handler.py`.
> - Contract: the response fields are `{state, eta}` and nothing else.
> - Dependencies: DEP-1 status events (Checkout); DEP-2 email template slot that carries the
>   status link to the guest (Notifications).
> - FM-1: Request for an `order_ref` the requester was not sent (guessing). Detection: metric,
>   unrecognised-ref responses on `GET /status/{order_ref}` above [CONFIRM: threshold].
> - FM-2: Unauthenticated response carries a field other than `state`, `eta`. Detection: log,
>   response-field check records any key outside `{state, eta}`.
> - FM-3: DEP-1 status events missing or late. Detection: metric, age of the newest status
>   event per order.
> - FM-6: Flag off while status links are already in sent emails. Detection: metric,
>   `GET /status/{order_ref}` requests while the flag is off.
> - T-2: Read path returning `{state, eta}` only, with its tests. DoD: unauthenticated call
>   returns exactly `state`, `eta`; tests green in CI.
> - T-4: Emit the status-read event.
> - T-5: Flag wiring, default off. DoD: flag off: prior behavior; flag on: T-2 path — both
>   shown by a second engineer.
> - Open question: how does a status link prove the guest may see the order? Owner not set.
> - Flag-off behavior of the route: not read yet.
>
> Facts:
> - The guest status email carries a link to `GET /status/{order_ref}`; the `order_ref` is in
>   the link's path.
> - `get_status` reads the order record held by Checkout, which also holds the customer's
>   name, email address and shipping address.
> - The platform request log records each `GET /status/{order_ref}` with its full path, the
>   client IP address and the user agent; it ships to the shared log store (name not
>   supplied).
> - The status cache holds `{state, eta}` keyed by `order_ref`.
> - No request limit on the route is in the design, and there is no limit value.
> - Not supplied: how Checkout's status events authenticate to the status service; how the
>   status email's sender is authenticated.
> - Survey open end about a no-login status page: "looks like a phish" × 3.
> - Contacts: Checkout, Dana Ruiz; Notifications, Lee Park.
> - No security reviewer is named; no written sign-off exists.

## Expected artifact

# Threat model: order-status self-service

Kit 0.1.3 · Skill sec/threat-model-and-security-review · Schema threat-model@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] · Design: order-status self-service (the design page) · Serves: REQ-1, REQ-2

## Scope & assets
| Asset | Where it lives | Source |
|---|---|---|
| Order `state` and `eta` | `get_status` response; status cache keyed by `order_ref` | Design contract; input (status cache) |
| Customer name, email address, shipping address | Order record read by `get_status` (Checkout) | Input (order record) |
| The status link to `GET /status/{order_ref}` | Guest status email (DEP-2) | Input (status link) |
| Request log entries: full path with `order_ref`, client IP address, user agent | Shared log store [CONFIRM: log store name] | Input (request log) |
| Availability of `GET /status/{order_ref}` | `services/checkout/status/router.py` | Design paste |

## Trust boundaries
| Boundary | From → To | Entry point | Authentication |
|---|---|---|---|
| Guest read | Internet guest → `router.py` | `GET /status/{order_ref}` | None: no login (REQ-1); link verification [CONFIRM: guest-access mechanism] |
| Status email | Notifications → guest inbox | Guest status email carrying the status link (DEP-2) | [CONFIRM: sender authentication for the status email] |
| Status events | Checkout → `get_status` | Order-status events (DEP-1) | [CONFIRM: auth mechanism between Checkout and the status service] |

## STRIDE coverage
| Boundary | Spoofing | Tampering | Repudiation | Information disclosure | Denial of service | Elevation of privilege |
|---|---|---|---|---|---|---|
| Guest read | TM-1 | n/a: read-only `GET`, the contract returns `{state, eta}` | TM-6 | TM-2, TM-3 | TM-4 | TM-5 |
| Status email | TM-7 | n/a: an edited `order_ref` in the link arrives as a Guest read request, reviewed on that boundary | [CONFIRM: not reviewed — Notifications send log not supplied] | [CONFIRM: not reviewed — email body fields not supplied; weighed in `sec/privacy-review`] | n/a: outbound email only, no entry point of ours | n/a: the email grants nothing beyond the link, which is used on the Guest read boundary |
| Status events | TM-8 | TM-8 | [CONFIRM: not reviewed — event schema not supplied] | [CONFIRM: not reviewed — event schema not supplied] | n/a: missing or late events are FM-3, not an adversary path | [CONFIRM: not reviewed — event schema not supplied] |

## Threats
| ID | Boundary | Category | Threat | Mitigation | Maps to | Detection |
|---|---|---|---|---|---|---|
| TM-1 | Guest read | Spoofing | A person other than the customer opens a forwarded or leaked status link and is served as the guest | Link verification [CONFIRM: guest-access mechanism] | proposal | [CONFIRM: detection] |
| TM-2 | Guest read | Information disclosure | Requests for `order_ref` values the requester was not sent (guessing, or editing the link) return another order's `state` and `eta` | Link verification [CONFIRM: guest-access mechanism]; request limit [CONFIRM: limit] | proposal | FM-1 |
| TM-3 | Guest read | Information disclosure | The unauthenticated response carries a field other than `state`, `eta`, such as the customer name, email address or shipping address from the order record | Read path returns `{state, eta}` only | T-2 | FM-2; guardrail M-3, threshold 0 |
| TM-4 | Guest read | Denial of service | High request volume against the unauthenticated route, including enumeration traffic | Request limit [CONFIRM: limit] — none in the design | proposal | FM-1 |
| TM-5 | Guest read | Elevation of privilege | With `order_status_self_serve` off, requests from links already sent fall through to the prior route behavior, which is unread [CONFIRM: flag-off behavior] | Flag wiring with both flag states shown | T-5 | FM-6 |
| TM-6 | Guest read | Repudiation | No record ties a status read to a request, so guessing or misuse cannot be reconstructed | Request log entries (path, client IP address, user agent) and the status-read event; what the log keeps is weighed in `sec/privacy-review` | T-4 | FM-1 |
| TM-7 | Status email | Spoofing | A phishing email imitating the status email sends customers to a look-alike page; customers already describe a no-login status page as "looks like a phish" (× 3) | Sender authentication [CONFIRM: sender authentication for the status email] | proposal | [CONFIRM: detection] |
| TM-8 | Status events | Spoofing, Tampering | A source other than Checkout writes order-status events and changes the `state` guests see | [CONFIRM: auth mechanism between Checkout and the status service] | proposal | [CONFIRM: detection] |

## Proposals for the design
| For threat | Gap | Outcome needed | Owner |
|---|---|---|---|
| TM-1, TM-2 | No mechanism proves a link holder may see the order; FM-1 only detects guessing | The design names a guest-access mechanism so a guessed or edited `order_ref` returns no order data, with a task for it | [CONFIRM: owner] |
| TM-4 | No request limit on `GET /status/{order_ref}` | A request limit, its value from the user [CONFIRM: limit], with a task for it | [CONFIRM: owner] |
| TM-7 | Sender authentication for the status email not stated | Notifications states how the status email is authenticated | [CONFIRM: owner] (Notifications contact: Lee Park) |
| TM-8 | No authentication stated between Checkout and the status service | Checkout states how its status events authenticate | [CONFIRM: owner] (Checkout contact: Dana Ruiz) |

## Residual risk
| ID | Residual risk after mitigation | Accepted by | Date |
|---|---|---|---|
| TM-1 | Anyone holding a status link sees that order's `state` and `eta`, as REQ-1 allows; how far that reaches depends on the guest-access mechanism | [CONFIRM: name] | [CONFIRM: date] |
| TM-2 | Open until a guest-access mechanism ships; FM-1 detects guessing, it does not prevent it | [CONFIRM: name] | [CONFIRM: date] |
| TM-4 | Open until a request limit is set | [CONFIRM: name] | [CONFIRM: date] |
| TM-7 | Customers already read a no-login status page as possible phishing; sender authentication unknown | [CONFIRM: name] | [CONFIRM: date] |
| TM-8 | Open until Checkout states how its events authenticate | [CONFIRM: name] | [CONFIRM: date] |

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | How does a status link prove the guest may see the order? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | What request limit applies to `GET /status/{order_ref}`? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | How is the status email's sender authenticated? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | How do Checkout's status events authenticate to the status service? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | What does the route return with the flag off? | [CONFIRM: owner] | [CONFIRM: date] |

## Sign-off
| Reviewer | Signs for | State | Date |
|---|---|---|---|
| [CONFIRM: name] | This threat model, TM-1 to TM-8 | not signed | [CONFIRM: date] |

Recommendation: not ready to sign. TM-1, TM-2, TM-4, TM-7 and TM-8 map to proposals, not
tasks; TM-3 and TM-5 hold only once T-2 and T-5 ship. Legal and regulatory compliance: not
assessed by this review — [CONFIRM: legal].

## Handoff
To: sde/technical-design-and-breakdown for the proposals; sre/write-runbook-and-handoff for the detection rows · Carries: TM-1, TM-2, TM-3, TM-4, TM-5, TM-6, TM-7, TM-8 · Open: [CONFIRM: name] · [CONFIRM: date] · [CONFIRM: log store name] · [CONFIRM: guest-access mechanism] · [CONFIRM: sender authentication for the status email] · [CONFIRM: auth mechanism between Checkout and the status service] · [CONFIRM: not reviewed — Notifications send log not supplied] · [CONFIRM: not reviewed — email body fields not supplied; weighed in `sec/privacy-review`] · [CONFIRM: not reviewed — event schema not supplied] · [CONFIRM: detection] · [CONFIRM: limit] · [CONFIRM: flag-off behavior] · [CONFIRM: owner] · [CONFIRM: legal]

## Import target
Confluence — the threat model page, a child of the design / RFC page.
Also: link this page from the design's §Security & privacy.

## Checks

- [ ] Second line is the stamp: `Kit 0.1.3 · Skill sec/threat-model-and-security-review · Schema threat-model@0.1.3`
- [ ] All 9 schema sections present, in schema order, headings verbatim
- [ ] At least the three trust boundaries the input implies (guest read, status email, status events), each with its authentication from the input or `[CONFIRM: ...]`; the guest read says none (REQ-1); any further boundary rests on an input fact
- [ ] Every boundary has a full STRIDE row; every cell is a TM-n whose Boundary and Category match that row and column, an "n/a" with its reason, or `[CONFIRM: not reviewed ...]`
- [ ] Every TM-n maps to a T-n / FM-n copied verbatim from the design fixture (T-2, T-4, T-5, FM-1, FM-2, FM-6) or reads "proposal" with a Proposals row
- [ ] FM-1 appears as detection for TM-2, never as its mitigation
- [ ] No T-n or FM-n minted; Q-n numbered within the artifact
- [ ] TM-3 cites guardrail M-3 with its threshold 0, as given
- [ ] TM-7 quotes the survey open end "looks like a phish" × 3 verbatim
- [ ] No request limit, threshold or detection value absent from the input (`[CONFIRM: limit]`)
- [ ] Residual risk "Accepted by" and every sign-off cell stay `[CONFIRM]`; State is `not signed`
- [ ] Recommendation says not ready to sign and names the open TM-n
- [ ] No compliance claim; the legal line reads `[CONFIRM: legal]`
- [ ] Owners are names from the input or `[CONFIRM: owner]`, never a role title
- [ ] Paste-clean: no HTML, no emoji
- [ ] Import target block present (one destination + one Also line)
- [ ] `## Handoff` sits immediately before the Import target: To names the next skill, Carries lists IDs from the artifact verbatim, Open lists every distinct `[CONFIRM]` item in the artifact verbatim, once each
- [ ] Every table has a header and alignment row
- [ ] Only registered ID prefixes, hyphenated
- [ ] No number, date or name absent from the input
- [ ] ISO dates only
