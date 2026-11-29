# Design: order-status self-service

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] · Serves: REQ-1, REQ-2, EC-1 / US-1, US-2, US-3

Requirement pinned: a customer sees an order's status without logging in (REQ-1, US-1), with no personal data shown without authentication (REQ-2, US-2), and an order older than the archive window shows an "archived" message (EC-1, US-3), behind flag `order_status_self_serve`, default off.

## Affected modules / services
| Service / repo / path | Change | Risk |
|---|---|---|
| `services/checkout/status/router.py`, route `GET /status/{order_ref}` | Serve the route to a guest arriving via a link (US-1) when `order_status_self_serve` is on; current auth behavior of the route [CONFIRM: read the code]; link mechanism [CONFIRM: how the link authorizes a guest] | Unauthenticated access to another customer's order (FM-2) |
| `services/checkout/status/handler.py`, function `get_status` | Return only `{state, eta}` to an unauthenticated caller (US-2); return the archived message for an order past the archive cutoff (US-3); current fields returned by `get_status` [CONFIRM: read the code] | Personal data in an unauthenticated response (FM-1); archived order shown as live (FM-3) |
| `migrations/0431_add_state.py` | Ships as PR 1; reversible (user's fact); what it changes [CONFIRM: read the code] | Migration fails or is partially applied (FM-6) |
| Status cache [CONFIRM: cache name] | Purged on rollback (user's fact); whether the status response is served from it [CONFIRM: read the code] | Stale status served (FM-5) |
| Status-read event emitter [CONFIRM: read the code — where the status page is served] | Emit the "status-read event" when the status page is served (event name not final) | Event not emitted, metrics undercount (FM-7) |

No code was pasted beyond the paths, route and function names above; every claim about existing behavior beyond those names is `[CONFIRM: read the code]`.

## Data model & API / contract changes
- Endpoint: `GET /status/{order_ref}` (as named in `services/checkout/status/router.py`).
- Response (unauthenticated caller): `{state, eta}` and nothing else (user's contract). No personal data field is added (REQ-2).
- Archived order (EC-1): how the archived message is carried within `{state, eta}` [CONFIRM: e.g. a `state` value — see Q-2]; archive cutoff [CONFIRM: archive cutoff].
- Not-found or invalid `order_ref`: status code and body [CONFIRM: status code].
- Data model: migration `migrations/0431_add_state.py`, reversible; before/after schema [CONFIRM: read the code].
- Event: "status-read event" emitted when the status page is served; final name and properties [CONFIRM: event name and properties].
- Backwards compatibility: whether existing (authenticated) clients of `GET /status/{order_ref}` receive more fields today than `{state, eta}`, and so would see a breaking change [CONFIRM: existing clients and current response].

## Flow
1. Guest → opens the status link for `order_ref` → request reaches `GET /status/{order_ref}` in `router.py`.
2. Router → checks `order_status_self_serve` → flag off: route behaves as today [CONFIRM: read the code]; flag on: continues to step 3.
3. Router → validates the link for a guest [CONFIRM: link mechanism] → invalid: rejected with [CONFIRM: status code] (FM-2).
4. Handler `get_status` → loads the order's status [CONFIRM: source — cache or store] → order not found: [CONFIRM: status code] (FM-4).
5. Handler → order older than the archive cutoff [CONFIRM: archive cutoff] → returns the archived message (US-3).
6. Handler → otherwise returns `{state, eta}` only (US-1, US-2).
7. Service → emits the "status-read event" when the status page is served → event visible in [CONFIRM: event pipeline].

## External dependencies
| DEP-n (from the program roadmap) | What this design needs | Owning team |
|---|---|---|
| DEP-1 Status events (blocks MS-2, status in-conversation) | Status events that supply the order `state` read by `get_status` [CONFIRM: that `get_status` reads state produced by status events] | Checkout |
| DEP-2 Email template slot (blocks MS-3, status not-started) | [CONFIRM: whether this design needs the email template slot — no email change is in the three pasted PRs] | Notifications |

## Failure modes & edge cases
| ID | Trigger | Behavior | Detection |
|---|---|---|---|
| FM-1 | Unauthenticated response includes a field beyond `{state, eta}` | Personal data exposed without authentication (breaks REQ-2) | [CONFIRM: response-field check — log or alert on any unauthenticated response with fields other than `state`, `eta`] |
| FM-2 | Invalid, forged or guessed link / `order_ref` | Request rejected with [CONFIRM: status code]; no order data returned | [CONFIRM: rejected-request metric and alert, threshold [CONFIRM: threshold]] |
| FM-3 | Order older than the archive cutoff [CONFIRM: archive cutoff] | Archived message shown instead of status (EC-1) | [CONFIRM: count of archived responses by order age, logged per request] |
| FM-4 | `order_ref` does not exist | [CONFIRM: status code and body] | [CONFIRM: not-found count metric] |
| FM-5 | Order state changes while a cached status is held [CONFIRM: cache name] | Stale `state` / `eta` served for up to [CONFIRM: tolerance] | [CONFIRM: cache-age metric or stale-read log] |
| FM-6 | Migration 0431 fails or is partially applied | [CONFIRM: read the code — behavior of `get_status` against a partial schema] | [CONFIRM: migration job status / deploy log] |
| FM-7 | Status page served without the status-read event | Metrics undercount status reads | Status-read event count vs. served status responses, divergence [CONFIRM: threshold] |
| FM-8 | Flag `order_status_self_serve` evaluation fails or is unavailable | [CONFIRM: flag platform default on evaluation failure — expected: off] | [CONFIRM: flag evaluation error log] |

## Observability
- Engineering metrics for `GET /status/{order_ref}`: latency [CONFIRM: threshold], error rate [CONFIRM: threshold], saturation [CONFIRM: threshold]. No performance constraint was supplied and no SRE SLO doc was supplied, so no `SLI-n` is referenced.
- Logged per request: flag state, authenticated or guest, outcome (served, archived, rejected, not found), returned field names (for FM-1) [CONFIRM: logging library and log destination].
- Alerts: unauthenticated response with fields beyond `{state, eta}` (FM-1); rejected-request rate (FM-2) [CONFIRM: threshold].
- Product metric input: the "status-read event" [CONFIRM: event name], compared against served responses (FM-7).
- Dashboard: [CONFIRM: link].

## Security & privacy
- Data touched: order status (`state`, `eta`) read by `get_status`; what else `get_status` loads today [CONFIRM: read the code].
- Who can reach it: with the flag on, anyone holding a status link for an `order_ref` [CONFIRM: link mechanism and expiry].
- Exposed unauthenticated: `{state, eta}` only (user's contract, REQ-2). Anything else is FM-1.
- Abuse case: enumerating or guessing `order_ref` values to read other customers' order status (FM-2). No SEC threat model was supplied, so no `TM-n` is referenced; the rate limit and link-verification mechanism stay [CONFIRM].
- Compliance constraints: not supplied [CONFIRM: compliance constraints].

## Rollback
1. Turn `order_status_self_serve` off.
2. Reverse migration 0431 (`migrations/0431_add_state.py`, reversible).
3. Purge the status cache [CONFIRM: cache name].

Rollback does not undo: status emails already sent.

## Alternatives considered
| Option | Why not |
|---|---|
| Chatbot status lookup | PRD non-goal: marketing ask, parked this phase |

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | How does the link authorize a guest for one `order_ref` (and does it expire)? REQ-1 / US-1 say "via a link" without the mechanism. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | How is the archived message carried when the contract is `{state, eta}` and nothing else — a `state` value, or a contract change? If the latter, this is a requirement question for the PRD. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | What is the archive cutoff for EC-1? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | What is the final name and property list of the status-read event, and which of the three PRs carries it? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | What does migration 0431 change, and does any existing authenticated client of `GET /status/{order_ref}` rely on fields beyond `{state, eta}`? May I have the pasted code of `router.py`, `get_status` and 0431? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-6 | Which performance, compliance and cost constraints apply? None were supplied, so every threshold above is [CONFIRM]. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-7 | Does this design need DEP-2 (Email template slot), or is it listed only because MS-3 follows? | [CONFIRM: owner] | [CONFIRM: date] |

## Sub-tasks (Jira-ready)
| ID | Task | Scope | DoD | Depends on | Serves | Owner |
|---|---|---|---|---|---|---|
| T-1 | Migration 0431 (PR 1) | `migrations/0431_add_state.py` | Migration applies and reverses cleanly in [CONFIRM: environment], shown in the CI or deploy log | — | [CONFIRM: source] | [CONFIRM: owner] |
| T-2 | Read path with its tests (PR 2): guest access, `{state, eta}`-only response, archived message, not-found handling | `services/checkout/status/router.py` (`GET /status/{order_ref}`), `services/checkout/status/handler.py` (`get_status`) | A reviewer's request without login returns 200 with exactly `state`, `eta`; an order past the archive cutoff returns the archived message; tests green in CI [CONFIRM: CI job] | T-1 | US-1, US-2, US-3 (REQ-1, REQ-2, EC-1) | [CONFIRM: owner] |
| T-3 | Flag wiring, default off (PR 3) | `order_status_self_serve` in `services/checkout/status/router.py` [CONFIRM: flag platform] | With the flag off, the route behaves as before for a reviewer's request; with the flag on, T-2 behavior is served; flag default off confirmed in [CONFIRM: flag platform] | T-2 | US-1 (REQ-1) | [CONFIRM: owner] |
| T-4 | Emit the status-read event when the status page is served | [CONFIRM: read the code — emit point and event pipeline] | One status-read event [CONFIRM: event name] appears in [CONFIRM: event pipeline] per served status page, observed by a reviewer | T-2 | [CONFIRM: source] | [CONFIRM: owner] |
| T-5 | Unauthenticated response-field check and alerts | [CONFIRM: logging and alerting config] | The FM-1 and FM-2 alerts exist and are visible on [CONFIRM: link] | T-2 | US-2 (REQ-2) | [CONFIRM: owner] |

## Import target
Confluence — the RFC / tech design page.
Also: the Sub-tasks table imports as Jira sub-tasks; link the page from the GitHub tracking issue.
