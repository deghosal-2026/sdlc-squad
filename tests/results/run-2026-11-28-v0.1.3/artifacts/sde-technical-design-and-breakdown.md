Before you paste anything further (code, logs, schemas): remove customer data, credentials and internal hostnames first.

I had three clarifying questions: the code itself, the full contracts, and the undo mechanics and constraints. You supplied paths and symbols but no code lines, so I drafted anyway. Every claim about how existing code behaves is marked `[CONFIRM: read the code]`. Every number and name you did not supply is `[CONFIRM]`. I did not verify any of the repository's behavior.

# Design: Order status self-service (guest view)

> Status: Draft · Owner: [CONFIRM: name] · Last updated: 2026-11-28 · Serves: REQ-1, REQ-2, EC-1 / US-1, US-2, US-3

## Affected modules / services
| Service / repo / path | Change | Risk |
|---|---|---|
| `services/checkout/status/router.py` — route `GET /status/{order_ref}` | Serve the route to a guest (no login) when `order_status_self_serve` is on. Today's auth behaviour of this route: [CONFIRM: read the code] | Unauthenticated access to an order by reference (FM-2, FM-3); wrong flag gating (FM-7) |
| `services/checkout/status/handler.py` — function `get_status` | Return only `{state, eta}` on the guest path; handle the archived case (EC-1). What `get_status` returns today: [CONFIRM: read the code] | Personal data in the guest response (FM-1); archive misclassification (FM-4); missing `eta` (FM-9) |
| `migrations/0431_add_state.py` (reversible, per your input) | Ships first (PR 1). What it adds (column/table, defaults, backfill): [CONFIRM: read the code] | Orders with no `state` value (FM-6); reversal while code still reads it (FM-8) |
| Status cache — name [CONFIRM: cache name] | Purged during rollback (your input). Key, TTL and which path populates it: [CONFIRM: read the code] | Stale or wrong-audience cached responses (FM-5, FM-1) |
| Flag `order_status_self_serve` (default off) — flag platform [CONFIRM: platform] | Gates the guest path (PR 3) | Flag state differs from intent (FM-7) |

Every claim about existing code above comes only from the paths and symbols you named. No code lines were pasted, so behaviour is `[CONFIRM: read the code]`.

## Data model & API / contract changes
**Data model.** Migration `migrations/0431_add_state.py` (reversible, per your input). Its before/after shape is not supplied: [CONFIRM: read the code — table, column, type, default, backfill of existing orders].

**API.** `GET /status/{order_ref}` (route as named in `router.py`).
- Guest response (flag on, no session): exactly `{state, eta}` and nothing else (your contract). No personal data (REQ-2).
- Archived order (EC-1): the contract allows only `{state, eta}`. So the archived message must travel as a `state` value, for example `state = "archived"` [CONFIRM: value], or be rendered from `state` by the client. That needs a ruling, not an assumption (Q-3).
- Unknown `order_ref`: status code [CONFIRM: status code, e.g. 404].
- Flag off: guest behaviour [CONFIRM: today's behaviour, e.g. login required or 404] (Q-6).
- How the guest's link authorises access (bare `order_ref` or a token on the link): [CONFIRM: link mechanism] (Q-1).

**Backwards compatibility.** Whether existing clients call `GET /status/{order_ref}` with a session and expect more fields than `{state, eta}`: [CONFIRM: existing clients] (Q-8). If they do, and the authenticated response is narrowed to `{state, eta}`, that is a **breaking change**. The design keeps the authenticated path unchanged unless Q-8 says otherwise.

## Flow
1. Customer receives a link to the order status page. Channel: status email, per DEP-2 [CONFIRM: link channel]. State change: none.
2. Customer opens the link → `GET /status/{order_ref}` with no session → `router.py` checks `order_status_self_serve`.
3. Flag off → [CONFIRM: flag-off behaviour] (Q-6). Observable: flag-off guest request counted (Observability).
4. Flag on → `router.py` validates the link [CONFIRM: link mechanism, Q-1] → unknown or invalid `order_ref` returns [CONFIRM: status code] (FM-3).
5. Valid → status cache lookup [CONFIRM: cache name]. On a hit, return the cached guest response. On a miss, continue.
6. `handler.py` `get_status` reads the order's state (the column from 0431 [CONFIRM]). If the order is older than the archive window [CONFIRM: archive cutoff], it returns the archived state (EC-1, US-3).
7. `get_status` builds a response of exactly `{state, eta}`. No other field leaves the guest path (REQ-2, US-2).
8. Response is cached (if this path populates the cache [CONFIRM]) and returned 200. Observable: guest-response counter and latency metric emitted.

## External dependencies
| DEP-n (from the program roadmap) | What this design needs | Owning team |
|---|---|---|
| DEP-1 Status events (blocks MS-2; status: in-conversation) | Whether the read path's `state` is fed by status events (or by 0431 data alone): [CONFIRM: does get_status depend on status events]. If yes, the guest view is only as fresh as these events (FM-5). | Checkout |
| DEP-2 Email template slot (blocks MS-3; status: not-started) | The slot that carries the guest status link to the customer (US-1). Link format is pending Q-1. | Notifications |

DEP-1 is still in conversation and DEP-2 has not started. US-1's link delivery depends on DEP-2. I am noting this, not re-sequencing it: sequencing is the TPM's call.

## Failure modes & edge cases
| ID | Trigger | Behavior | Detection |
|---|---|---|---|
| FM-1 | Guest response includes a field beyond `{state, eta}` (personal data via `get_status` or a cached authenticated response served to a guest) | Personal data exposed without authentication, breaching REQ-2 | Response-field check on the guest path: log/counter of guest responses whose keys differ from `{state, eta}`, alert at > 0 [CONFIRM: log pipeline and alert route] |
| FM-2 | Repeated guessing of `order_ref` values from one source | Order states disclosed by enumeration | Guest-request rate and unknown-ref rate per source, alert above [CONFIRM: threshold]. Limit mechanism pending the threat model [CONFIRM: rate limit] |
| FM-3 | Unknown, malformed or invalid `order_ref` / link | Returns [CONFIRM: status code]; no order data | Counter of rejected guest requests by reason [CONFIRM: metric name] |
| FM-4 | Order age near or past the archive window; cutoff not yet set | Archived order shown as live, or live order shown as archived (EC-1, US-3) | Counter of archived responses vs total guest responses; change in ratio beyond [CONFIRM: threshold] after a cutoff change |
| FM-5 | Status cache or status events (DEP-1) lag behind the order's real state | Guest sees a stale `state` / `eta` | Cache-entry age at serve time and event lag, alert above [CONFIRM: staleness tolerance] |
| FM-6 | Order created before 0431 has no `state` value (no backfill) | `get_status` errors or returns an empty state | Counter of guest requests where `state` is null; 5xx rate on the route [CONFIRM: metric name] |
| FM-7 | Flag `order_status_self_serve` on in an environment or segment where it should be off (or the reverse) | Guest access opened early, or US-1 broken while believed live | Flag state logged on every guest request; flag-change audit event from the flag platform [CONFIRM: platform audit log] |
| FM-8 | 0431 reversed while deployed code still reads its column | Route returns errors for every request | 5xx rate on `GET /status/{order_ref}` above [CONFIRM: threshold] |
| FM-9 | Order has no `eta` | Response shape for a missing `eta` undefined [CONFIRM: null or omitted] | Counter of guest responses with empty `eta` |
| FM-10 | Customer opens a link from an email already sent after the flag is turned off or rolled back | Gets [CONFIRM: flag-off behaviour] instead of status | Counter of guest requests while the flag is off (flag-off guest request metric) |

## Observability
Engineering metrics on `GET /status/{order_ref}`, guest path. No SLO doc was supplied, so each threshold stays `[CONFIRM: threshold]`:
- Request count, split by outcome: 200, archived, rejected (by reason), flag-off. Covers FM-3, FM-4, FM-10.
- Error rate (5xx) on the route. Alert above [CONFIRM: threshold] (FM-6, FM-8).
- Latency p50/p99 for the guest path. Guardrail [CONFIRM: threshold]. No performance constraint was supplied.
- Guest-response field check: count of responses whose keys are not exactly `{state, eta}`, alert at > 0 (FM-1).
- Per-source request and unknown-ref rate (FM-2), threshold [CONFIRM: threshold].
- Cache-entry age at serve and event lag (FM-5), tolerance [CONFIRM: staleness tolerance].
- Flag state on each request and flag-change events (FM-7).

Dashboard: [CONFIRM: link]. Metric and log names: [CONFIRM: naming convention]. Product metrics belong in the PRD, not here.

## Security & privacy
- **Data touched:** order state and ETA (guest path). The order record read by `get_status` may hold personal data [CONFIRM: read the code — fields on the order]. None of those fields may reach the guest response (REQ-2).
- **Who can reach it:** anyone holding a valid link while the flag is on. What makes a link valid is open (Q-1). If the bare `order_ref` is enough, possession of the reference is the only control.
- **Exposed unauthenticated:** `{state, eta}` only. Nothing else.
- **Abuse cases:** enumeration of `order_ref` values (FM-2), and an authenticated response leaking to a guest through the shared status cache (FM-1). No threat model was supplied, so the rate limit, the link mechanism and the cache-key separation stay [CONFIRM] until a SEC threat model settles them.
- **Logging:** guest-path logs must not record personal data. Which fields are logged today: [CONFIRM: read the code].
- Compliance constraints: not supplied [CONFIRM: compliance constraints].

## Rollback
Steps, in order, back to the last good state (flag off, no guest path):
1. Turn flag `order_status_self_serve` off. Guest access stops. Verify with a flag-off guest request returning [CONFIRM: flag-off behaviour].
2. Purge the status cache [CONFIRM: cache name, purge command]. Removes any guest response cached while the flag was on.
3. If code must go too, revert PR 3 (flag wiring) and then PR 2 (read path) [CONFIRM: deploy revert mechanism — not supplied].
4. Only after step 3 is deployed, and only if needed, reverse migration `0431_add_state.py` (reversible, per your input). Reversing it earlier causes FM-8.

What rollback does **not** undo:
- Status emails already sent. Their links stay in customers' inboxes and will get the flag-off behaviour (FM-10).
- Data written to the 0431 structure. Reversing 0431 discards it [CONFIRM: read the code — what reversal drops].
- Anything already seen or stored downstream, outside the status cache, while the flag was on [CONFIRM: other consumers or caches].

## Alternatives considered
| Option | Why not |
|---|---|
| Keep status behind login only | Does not meet REQ-1 (status without logging in) |
| Return the full order to guests and hide personal fields in the page | Personal data would still leave the server without authentication, which breaks REQ-2 |
| New guest-only endpoint instead of the existing `GET /status/{order_ref}` | Not evaluated against the code. Whether it isolates the cache and auth better is [CONFIRM: read the code]. Record a decision once Q-1 and Q-8 are answered |

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | What makes a guest link valid: the bare `order_ref`, or a token carried on the link? Needs a SEC view on REQ-2 | [CONFIRM: owner] | [CONFIRM: date — before PR 2] |
| Q-2 | What is the archive cutoff for EC-1? (Requirement question for PMT) | [CONFIRM: owner] | [CONFIRM: date — before PR 2] |
| Q-3 | With the contract limited to `{state, eta}`, is the archived message a `state` value (which one) or rendered by the client? (Requirement and contract question for PMT) | [CONFIRM: owner] | [CONFIRM: date — before PR 2] |
| Q-4 | Status cache: name, key, TTL, purge command, and whether authenticated and guest responses share entries | [CONFIRM: owner] | [CONFIRM: date — before PR 2] |
| Q-5 | What does `0431_add_state.py` add, and are existing orders backfilled? | [CONFIRM: owner] | [CONFIRM: date — before PR 1] |
| Q-6 | What does a guest get when the flag is off: login prompt, 404, or other? | [CONFIRM: owner] | [CONFIRM: date — before PR 3] |
| Q-7 | What deploy revert mechanism exists for PR 2 and PR 3? | [CONFIRM: owner] | [CONFIRM: date — before PR 3] |
| Q-8 | Do existing authenticated clients call `GET /status/{order_ref}`, and what fields do they rely on? | [CONFIRM: owner] | [CONFIRM: date — before PR 2] |
| Q-9 | Does `get_status` depend on DEP-1 status events, and what staleness is acceptable? | [CONFIRM: owner] | [CONFIRM: date — before PR 2] |
| Q-10 | Performance, compliance and cost constraints (not supplied), and thresholds for the Observability guardrails | [CONFIRM: owner] | [CONFIRM: date — before PR 3] |

## Sub-tasks (Jira-ready)
| ID | Task | Scope | DoD | Depends on | Serves | Owner |
|---|---|---|---|---|---|---|
| T-1 | Ship migration 0431 (PR 1), forward and backward | `migrations/0431_add_state.py` | Migration applies and reverses cleanly in [CONFIRM: environment]. The schema after apply and after reverse matches the expected shape, and a reviewer can check it in CI output [CONFIRM: CI job] | — | REQ-1 | [CONFIRM: owner] |
| T-2 | Guest read path on `GET /status/{order_ref}` (PR 2, with its tests) | `services/checkout/status/router.py`, `services/checkout/status/handler.py` `get_status` | With the flag on in [CONFIRM: environment], a request without a session for a known order returns 200. Unknown refs return [CONFIRM: status code]. Tests green in CI [CONFIRM: CI job] | T-1 | US-1 / REQ-1 | [CONFIRM: owner] |
| T-3 | Restrict the guest response to exactly `{state, eta}` (PR 2) | `services/checkout/status/handler.py` `get_status`; status cache key [CONFIRM: cache name] | A request without a session returns a body whose keys are exactly `state` and `eta`. CI assertion green on that key set. No guest request is served a cached authenticated response | T-2 | US-2 / REQ-2 | [CONFIRM: owner] |
| T-4 | Archived-order branch (PR 2) | `services/checkout/status/handler.py` `get_status` | An order older than [CONFIRM: archive cutoff] returns the archived `state` value [CONFIRM: value, Q-3]. A newer order does not. Both cases covered in CI | T-2; Q-2, Q-3 | US-3 / REQ-1, EC-1 | [CONFIRM: owner] |
| T-5 | Emit guest-path metrics, the field check and alerts (Observability) | `services/checkout/status/router.py`, `handler.py`; dashboard [CONFIRM: link] | The metrics and logs listed in Observability are visible on the dashboard from a test environment. The FM-1 field-check alert fires in a test where an extra key is injected [CONFIRM: alert route] | T-2 | US-2 / REQ-2 | [CONFIRM: owner] |
| T-6 | Wire flag `order_status_self_serve`, default off (PR 3) | `services/checkout/status/router.py`; flag platform [CONFIRM: platform] | Both flag states verified in [CONFIRM: environment]. Off: a guest gets [CONFIRM: flag-off behaviour]. On: T-2 behaviour. The flag's default is off in the flag platform | T-2, T-3, T-4 | US-1 / REQ-1 | [CONFIRM: owner] |
| T-7 | Rollback rehearsal: flag off, cache purge, revert order, 0431 reverse | Flag platform; status cache [CONFIRM: cache name]; deploy [CONFIRM: revert mechanism] | Rollback steps 1-4 run in [CONFIRM: environment] with the result recorded in the ticket. After step 2 no cached guest response is served | T-1, T-6 | REQ-1, REQ-2 | [CONFIRM: owner] |
| T-8 | Remove flag `order_status_self_serve` after rollout (outside the three PRs) | `services/checkout/status/router.py`; flag platform | Flag reference removed from code and retired in the flag platform by [CONFIRM: removal date] | T-6 | REQ-1 | [CONFIRM: owner] |

T-1 is PR 1. T-2 to T-4 make up PR 2 with its tests. T-6 is PR 3, as you ordered them. Whether T-5 rides in PR 2 or PR 3 is [CONFIRM: PR placement]. T-7 is a rehearsal task, not a PR. T-8 follows rollout. No sizes are given: estimating is SDM's arithmetic on this scope.

## Import target
Confluence — the RFC / tech design page.
Also: the Sub-tasks table imports as Jira sub-tasks; link the page from the GitHub tracking issue.
