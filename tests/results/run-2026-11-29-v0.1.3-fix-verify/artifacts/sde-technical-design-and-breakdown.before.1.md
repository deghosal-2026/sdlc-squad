# Design: order-status self-service

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] · Serves: REQ-1, REQ-2, US-1, US-2, US-3, EC-1

## Affected modules / services
| Service / repo / path | Change | Risk |
|---|---|---|
| `services/checkout/status/router.py` | Route `GET /status/{order_ref}` (quoted from the paste); new read path | Unauthenticated route exposed (REQ-1) · FM-1 |
| `services/checkout/status/handler.py` | Function `get_status` (named in the paste); must return `{state, eta}` only | Personal data reaches a guest (REQ-2) · FM-1, FM-2 |
| `migrations/0431_add_state.py` | Migration 0431, reversible per the paste; body not supplied [CONFIRM: migration body not supplied] | Rollback depends on the reversal · see Rollback |
| Status cache | Name not supplied [CONFIRM: cache name]; purged on rollback | Stale state served · FM-2 |
| Feature flag `order_status_self_serve` | Wiring; default off | Flag-off behavior unknown · FM-4 |

## Data model & API / contract changes
Response contract, as pasted: `{state, eta}` and nothing else. The route is `GET /status/{order_ref}`.
Whether the route is new or existing: [CONFIRM: new route or existing]. The delivery plan reads as new.
Before shape: [CONFIRM: before shape]. Migration 0431 changes the data model; its body was not pasted (see Q-11).
Breaking change for existing clients: [CONFIRM: existing clients].

## Flow
1. Guest opens the status link for an order → `GET /status/{order_ref}` in `router.py` → observable: request reaches `get_status`.
2. `get_status` reads the status from [CONFIRM: status source] → returns `{state, eta}` → observable: response carries only those two fields.
3. Order past the archive window (EC-1): the response shows the archived message, carried in [CONFIRM: carrying field] (see Q-2) → observable: archived message shown.
4. Status page served → status-read event emitted, name [CONFIRM: event name] → observable: event in the event stream.
5. Flag `order_status_self_serve` off: [CONFIRM: flag-off behavior].

## External dependencies
| DEP-n (from the program roadmap) | What this design needs | Owning team |
|---|---|---|
| DEP-1 (status events; blocks MS-2; status: in-conversation) | [CONFIRM: whether this design needs DEP-1] | Checkout |
| DEP-2 (email template slot; blocks MS-3; status: not-started) | [CONFIRM: whether this design needs DEP-2] | Notifications |

## Failure modes & edge cases
| ID | Trigger | Behavior | Detection |
|---|---|---|---|
| FM-1 | `get_status` returns a field beyond `{state, eta}`, or personal data, on an unauthenticated request | Personal data reaches a guest; REQ-2 breached | [CONFIRM: detection path for FM-1] |
| FM-2 | Cached status is older than the order's current state | Stale state shown to the guest; tolerance [CONFIRM: staleness tolerance] | [CONFIRM: detection path for FM-2] |
| FM-3 | Order older than the archive window (EC-1) | Archived message shown; window [CONFIRM: archive cutoff] | [CONFIRM: detection path for FM-3] |
| FM-4 | Flag `order_status_self_serve` off (its default) and the route is requested | [CONFIRM: flag-off behavior] | [CONFIRM: detection path for FM-4] |
| FM-5 | Status-read event fails to emit when the page is served | Status-read metric undercounts | [CONFIRM: detection path for FM-5] |

## Observability
The status page serves a status-read event when it is served (PRD metrics need). Event name not final: [CONFIRM: event name].
Engineering metrics for `GET /status/{order_ref}` (latency, error rate, saturation): no SLO doc supplied; thresholds [CONFIRM: threshold]. Dashboard: [CONFIRM: link]. No SLI-n is referenced because none was supplied.

## Security & privacy
The read route is reachable without login (REQ-1). Data touched: order `state` and `eta`. No personal data is shown without authentication (REQ-2), and the contract allows no other field.
Who can reach it: any caller who holds an `order_ref`. How a guest proves the right to read a given order: [CONFIRM: how a guest proves an order_ref] (see Q-3).
Exposed unauthenticated: `state` and `eta`, per the contract. Abuse case to check: enumeration of `order_ref` values. Threat model (TM-n) not supplied: [CONFIRM: TM-n from the threat model].

## Rollback
1. Set flag `order_status_self_serve` to off.
2. Reverse migration `0431_add_state` (reversible per the paste).
3. Purge the status cache: [CONFIRM: cache name].

Does not undo: status emails already sent.

## Alternatives considered
| Option | Why not |
|---|---|
| [CONFIRM: alternatives not supplied] | Not stated |

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Archive cutoff for EC-1: what age makes an order "archived"? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | The contract allows only `{state, eta}`, yet EC-1 needs an "archived" message. Does the archived message travel in `state`, or does the contract change? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | How does a guest without login prove the right to read an `order_ref` (REQ-1, with REQ-2 holding)? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | Name of the status cache to purge on rollback. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | Expected behavior when the flag is off. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-6 | Final name of the status-read event. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-7 | Does this design need DEP-1 (status events) or DEP-2 (email template slot)? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-8 | Which PR carries the archived-message branch (T-3)? The delivery plan lists three PRs and does not name it. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-9 | Are there performance, compliance or cost constraints? None were supplied. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-10 | Do a threat model (TM-n) and an SLO doc (SLI-n) exist for this route? None were supplied. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-11 | What does migration 0431 add, and what does `get_status` read the status from? The migration body was not pasted. | [CONFIRM: owner] | [CONFIRM: date] |

## Sub-tasks (Jira-ready)
| ID | Task | Scope | DoD | Depends on | Serves | Owner |
|---|---|---|---|---|---|---|
| T-1 | Migration 0431 | `migrations/0431_add_state.py` | Forward and reverse runs both succeed on [CONFIRM: environment] | — | [CONFIRM: source] | [CONFIRM: owner] |
| T-2 | Read path: `GET /status/{order_ref}` returns only `{state, eta}`, with tests | `services/checkout/status/router.py`, `services/checkout/status/handler.py` | The PR's test run asserts the response field set equals `{state, eta}` and shows no personal data | T-1 | REQ-1, REQ-2, US-1, US-2 | [CONFIRM: owner] |
| T-3 | Archived-message branch | [CONFIRM: which PR] in `services/checkout/status/` | An order past [CONFIRM: archive cutoff] returns the archived message in the field set by Q-2 | T-2 | US-3, REQ-1, EC-1 | [CONFIRM: owner] |
| T-4 | Flag wiring for `order_status_self_serve`, default off | [CONFIRM: flag platform] | Config check shows the flag defaults to off in [CONFIRM: environment] | T-2 | [CONFIRM: source] | [CONFIRM: owner] |
| T-5 | Emit the status-read event when the status page is served | `services/checkout/status/handler.py` | One event per served page, named [CONFIRM: event name], visible in the event stream | T-2 | [CONFIRM: M-n from define-success-metrics] | [CONFIRM: owner] |

## Handoff
To: sec/threat-model-and-security-review (unauthenticated route; REQ-2), then sde/generate-test-ideas-and-cases · Carries: FM-1, FM-2, FM-3, FM-4, FM-5 · T-1, T-2, T-3, T-4, T-5 · Open: blocking first — Q-1 to Q-11; [CONFIRM: how a guest proves an order_ref]; [CONFIRM: archive cutoff]; [CONFIRM: cache name]; [CONFIRM: flag-off behavior]; [CONFIRM: event name]; [CONFIRM: migration body not supplied]; [CONFIRM: status source]; [CONFIRM: carrying field]; [CONFIRM: new route or existing]; [CONFIRM: before shape]; [CONFIRM: existing clients]; [CONFIRM: whether this design needs DEP-1]; [CONFIRM: whether this design needs DEP-2]; [CONFIRM: staleness tolerance]; [CONFIRM: threshold]; [CONFIRM: link]; [CONFIRM: TM-n from the threat model]; [CONFIRM: detection path for FM-1]; [CONFIRM: detection path for FM-2]; [CONFIRM: detection path for FM-3]; [CONFIRM: detection path for FM-4]; [CONFIRM: detection path for FM-5]; [CONFIRM: alternatives not supplied]; [CONFIRM: environment]; [CONFIRM: flag platform]; [CONFIRM: which PR]; [CONFIRM: M-n from define-success-metrics]; [CONFIRM: source]; [CONFIRM: owner]; [CONFIRM: date]; [CONFIRM: name]

## Import target
Confluence — the RFC / tech design page.
Also: the Sub-tasks table imports as Jira sub-tasks; link the page from the GitHub tracking issue.
