# Design: order-status self-service

> Status: Draft · Owner: [CONFIRM: owner] · Last updated: [CONFIRM: date] · Serves: REQ-1, REQ-2, EC-1, US-1, US-2, US-3

## Affected modules / services
| Service / repo / path | Change | Risk |
|---|---|---|
| `services/checkout/status/router.py`, route `GET /status/{order_ref}` | Route serves a guest without login, behind flag `order_status_self_serve` (default off). Current access check on the route: [CONFIRM: read the code] | Route served without the access check or with the flag on by mistake: FM-1 |
| `services/checkout/status/handler.py`, function `get_status` | Returns only `{state, eta}`; returns the archived message for an order past [CONFIRM: archive cutoff]; emits the status-read event. Current body: [CONFIRM: read the code] | Personal data in the response: FM-1. Archived case: FM-2 |
| `migrations/0431_add_state.py`, migration 0431 | Schema change, reversible per the inputs. Columns added: [CONFIRM: columns added] | Rollback after data was written under the flag: FM-3 |
| Read-path tests (PR 2) at [CONFIRM: test path] | Tests for the read path and its response fields | Not a detection path (see FM-1) |

The code was supplied as paths and symbol names only; no lines were quoted. Behavior of each symbol above is [CONFIRM: read the code].

## Data model & API / contract changes
- Contract (input): the response fields are `{state, eta}` and nothing else.
- Current response fields of `GET /status/{order_ref}`: [CONFIRM: current response fields].
- Breaking for existing clients: [CONFIRM: existing clients].
- Migration 0431 (`migrations/0431_add_state.py`) is reversible (input).
- Guest access to the route without login: [CONFIRM: guest access mechanism].

## Flow
1. A guest requests `GET /status/{order_ref}` (`router.py`). Access check: [CONFIRM: guest access mechanism]. Observable: the request reaches `get_status`.
2. `get_status` (`handler.py`) reads the order state. If the order is older than [CONFIRM: archive cutoff], the response is the archived message (EC-1, US-3). Observable: archived message in the body.
3. Otherwise the response body is `{state, eta}` only, with no personal data (REQ-2, US-2). Observable: body fields.
4. The status page emits [CONFIRM: event name] when it is served. Observable: one event per served page.
5. While flag `order_status_self_serve` is off, the guest route serves: [CONFIRM: response when flag off].

## External dependencies
| DEP-n (from the program roadmap) | What this design needs | Owning team |
|---|---|---|
| DEP-1 | [CONFIRM: DEP-1 need] (roadmap row: Status events, blocks MS-2, status in-conversation) | Checkout |
| DEP-2 | [CONFIRM: DEP-2 need] (roadmap row: Email template slot, blocks MS-3, status not-started) | Notifications |

## Failure modes & edge cases
| ID | Trigger | Behavior | Detection |
|---|---|---|---|
| FM-1 | The route or `get_status` returns a field beyond `{state, eta}`, or serves a request without the access check | Personal data shown without authentication (REQ-2 breached) | [CONFIRM: detection path] |
| FM-2 | Order older than [CONFIRM: archive cutoff] | Status shown instead of the archived message (EC-1) | [CONFIRM: detection path] |
| FM-3 | Migration 0431 reversed after data was written under the flag | Data written under the flag is kept or dropped: [CONFIRM: reverse behavior for 0431] | [CONFIRM: detection path] |
| FM-4 | Flag switched off, or rollback run without the cache purge | Cached status responses keep serving after rollback | [CONFIRM: detection path] |

## Observability
- Status-read event: [CONFIRM: event name], emitted when the status page is served. The PRD metric needs it: [CONFIRM: M-n from the PRD metrics].
- Engineering metrics for the status route: latency, error rate and saturation, with thresholds [CONFIRM: threshold] and dashboard [CONFIRM: link].
- No detection path is supplied for FM-1 to FM-4; each is [CONFIRM: detection path].

## Security & privacy
- Data touched: order `state` and `eta`.
- Who can reach it: a guest holding the link; mechanism [CONFIRM: guest access mechanism].
- Exposed unauthenticated: `state` and `eta` only (REQ-2).
- Abuse case: guessing or enumerating `order_ref` to read another guest's status. Limit: [CONFIRM: order_ref enumeration limit]. Threat model: [CONFIRM: TM-n from the threat model].

## Rollback
1. Switch off flag `order_status_self_serve` (wired in PR 3).
2. Reverse migration 0431 (reversible per the inputs): [CONFIRM: reverse command for 0431].
3. Purge the status cache: [CONFIRM: cache name].

Does not undo: status emails already sent (input). Data written under the flag: [CONFIRM: whether reverse 0431 drops it].

## Alternatives considered
| Option | Why not |
|---|---|
| [CONFIRM: alternatives not supplied] | [CONFIRM: reason] |

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | What is the archive cutoff for EC-1? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | How does a guest reach the status page without login (link, token or other)? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | Paste `router.py`, `handler.py` and migration 0431. The paths alone do not show the current access check, response shape or behavior. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | What is the current response shape of `GET /status/{order_ref}`, and is the change breaking for existing clients? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | What is the status-read event name? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-6 | Which cache holds status responses? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-7 | What is the reverse command for migration 0431, and does reversing it drop data written under the flag? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-8 | Which path holds the read-path tests? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-9 | Performance, compliance and cost constraints: [CONFIRM: constraints] | [CONFIRM: owner] | [CONFIRM: date] |
| Q-10 | Does this design consume DEP-1, or need DEP-2? | [CONFIRM: owner] | [CONFIRM: date] |

## Sub-tasks (Jira-ready)
| ID | Task | Scope | DoD | Depends on | Serves | Owner |
|---|---|---|---|---|---|---|
| T-1 | Migration 0431 (PR 1) | `migrations/0431_add_state.py` | Migration applies; a reviewer sees its reverse run using [CONFIRM: reverse command for 0431] | — | [CONFIRM: source] | [CONFIRM: owner] |
| T-2 | Read path with its tests (PR 2) | `router.py` route `GET /status/{order_ref}`; `handler.py` `get_status`; [CONFIRM: test path] | A guest request for an order returns only `{state, eta}`, checked by a reviewer on the response body | T-1 | REQ-1, REQ-2, US-1, US-2 | [CONFIRM: owner] |
| T-3 | Archived message past the cutoff | `handler.py` `get_status` | An order older than [CONFIRM: archive cutoff] returns the archived message, checked by a reviewer | T-2 | REQ-1, EC-1, US-3 | [CONFIRM: owner] |
| T-4 | Status-read event when the page is served | `handler.py` `get_status` | Event [CONFIRM: event name] appears once per served page in [CONFIRM: event log] | T-2 | [CONFIRM: M-n from the PRD metrics] | [CONFIRM: owner] |
| T-5 | Flag wiring, default off (PR 3) | [CONFIRM: flag wiring location] | With `order_status_self_serve` off, the guest route serves [CONFIRM: response when flag off]; with it on, T-2 behavior applies | T-2 | REQ-1 | [CONFIRM: owner] |
| T-6 | Cache purge step for rollback | [CONFIRM: cache name] | The purge step is named and runnable by a reviewer | T-2 | REQ-1 | [CONFIRM: owner] |

## Handoff
To: sde/generate-test-ideas-and-cases · Carries: FM-1, FM-2, FM-3, FM-4, T-1, T-2, T-3, T-4, T-5, T-6 · Open: [CONFIRM: archive cutoff] · [CONFIRM: guest access mechanism] · [CONFIRM: current response fields] · [CONFIRM: read the code] · [CONFIRM: cache name] · [CONFIRM: reverse command for 0431] · [CONFIRM: event name] · [CONFIRM: response when flag off] · [CONFIRM: test path] · [CONFIRM: flag wiring location] · [CONFIRM: columns added] · [CONFIRM: existing clients] · [CONFIRM: DEP-1 need] · [CONFIRM: DEP-2 need] · [CONFIRM: detection path] · [CONFIRM: reverse behavior for 0431] · [CONFIRM: whether reverse 0431 drops it] · [CONFIRM: alternatives not supplied] · [CONFIRM: reason] · [CONFIRM: M-n from the PRD metrics] · [CONFIRM: threshold] · [CONFIRM: link] · [CONFIRM: order_ref enumeration limit] · [CONFIRM: TM-n from the threat model] · [CONFIRM: source] · [CONFIRM: event log] · [CONFIRM: constraints] · [CONFIRM: owner] · [CONFIRM: date]

## Import target
Confluence — the RFC / tech design page.
Also: the Sub-tasks table imports as Jira sub-tasks; link the page from the GitHub tracking issue.
