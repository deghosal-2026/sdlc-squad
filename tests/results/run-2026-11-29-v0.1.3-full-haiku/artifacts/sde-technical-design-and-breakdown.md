# Design: order-status self-service

Kit 0.1.3 · Skill sde/technical-design-and-breakdown · Schema technical-design-doc@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] · Serves: REQ-1, REQ-2, EC-1 / US-1, US-2, US-3

## Affected modules / services

Source for every row: the paste's path and symbol list. No code was pasted, so nothing below is read code; each row is `[CONFIRM: read the code]` until the lines are supplied.

| Service / repo / path | Change | Risk |
|---|---|---|
| `services/checkout/status/router.py`, route `GET /status/{order_ref}` | Guest status route (US-1, REQ-1). Access check and change: [CONFIRM: read the code] | FM-2, FM-3 |
| `services/checkout/status/handler.py`, function `get_status` | Builds the response; must return only `{state, eta}` (REQ-2, US-2). Change: [CONFIRM: read the code] | FM-1, FM-2 |
| `migrations/0431_add_state.py` | Adds `state`; reversible per the paste. Schema change and reverse run: [CONFIRM: read the code] | [CONFIRM: read the code] |
| Feature flag `order_status_self_serve` (default off) | Gates the route. Flag platform and location: [CONFIRM: flag platform] | FM-3 |
| Status-read event emitter | Emits the event when the status page is served. Path: [CONFIRM: read the code] | FM-4 |
| Status cache | Caches status; name: [CONFIRM: cache name] | FM-5 |

## Data model & API / contract changes

Endpoint: `GET /status/{order_ref}` (path from the paste). The response is `{state, eta}` and nothing else (paste: "the response fields are `{state, eta}` and nothing else"). Before-shape: [CONFIRM: current response shape]. Breaking for existing clients: [CONFIRM: existing clients].

Migration 0431 adds `state` (filename `0431_add_state`). Its column and data shape: [CONFIRM: read the code]. The paste states it is reversible.

How a guest reaches an order without logging in is not in the input: [CONFIRM: guest access mechanism]. This decides the access check in `router.py` and the abuse case in Security & privacy.

## Flow

1. Guest requests `GET /status/{order_ref}` (route per paste). Observable: request reaches the router only when the flag is on: [CONFIRM: flag-off behavior].
2. Access check admits the guest without login: [CONFIRM: guest access mechanism].
3. If the order is older than the archive window, the response is the "archived" message. Window: [CONFIRM: archive cutoff] (EC-1, US-3).
4. Otherwise the response is `{state, eta}` only (REQ-1, REQ-2, US-1, US-2).
5. When the status page is served, the status-read event is emitted. Event name: [CONFIRM: event name].

## External dependencies

| DEP-n (from the program roadmap) | What this design needs | Owning team |
|---|---|---|
| DEP-1 (Status events; blocks MS-2; status in-conversation) | [CONFIRM: whether this design needs DEP-1] | Checkout |
| DEP-2 (Email template slot; blocks MS-3; status not-started) | [CONFIRM: whether this design needs DEP-2] | Notifications |

## Failure modes & edge cases

| ID | Trigger | Behavior | Detection |
|---|---|---|---|
| FM-1 | Unauthenticated request receives any field beyond `{state, eta}` (REQ-2, US-2) | [CONFIRM: behavior] | [CONFIRM: detection path] |
| FM-2 | Order older than the archive window is served as a status, not the archived message (EC-1, US-3) | Archived message from [CONFIRM: archive cutoff] | [CONFIRM: detection path] |
| FM-3 | Flag `order_status_self_serve` is off (default) and the route is requested | [CONFIRM: flag-off behavior] | [CONFIRM: detection path] |
| FM-4 | Status page is served without the status-read event being emitted | [CONFIRM: behavior] | [CONFIRM: detection path] |
| FM-5 | Status cache keeps serving state after rollback until it is purged (cache per undo mechanics) | Stale state until purge of [CONFIRM: cache name] | [CONFIRM: detection path] |

## Observability

- Product event: the status-read event, emitted when the status page is served. Name: [CONFIRM: event name]. It feeds the PRD metric: [CONFIRM: M-n from the success metrics].
- Engineering metrics (latency, error rate, saturation) for `GET /status/{order_ref}`: thresholds [CONFIRM: threshold]; dashboard [CONFIRM: link].
- Detection for FM-1 to FM-5 is listed in the Failure modes table; each is `[CONFIRM: detection path]` until chosen.

## Security & privacy

- Data touched: order `state` and `eta`, and the archived message. Personal data must not be shown without authentication (REQ-2).
- Who can reach it: any holder of a valid access route (see [CONFIRM: guest access mechanism]).
- Exposed unauthenticated: `{state, eta}` only, per the contract.
- Abuse case not in the input: guessing or enumerating `order_ref` to read other guests' status. Threat model entry: [CONFIRM: TM-n from the threat model].

## Rollback

1. Set flag `order_status_self_serve` off (default off per paste). Flag platform: [CONFIRM: flag platform].
2. Reverse migration `0431_add_state` (reversible per paste). Reverse command and data effects: [CONFIRM: reverse run].
3. Purge the status cache. Cache name: [CONFIRM: cache name].

Does not undo: status emails already sent (per paste).

## Alternatives considered

| Option | Why not |
|---|---|
| [CONFIRM: alternatives not supplied] | [CONFIRM: alternatives not supplied] |

The chatbot is a non-goal for this phase (paste), so it is not an alternative here.

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | How does a guest reach an order without logging in: signed link, `order_ref`, or other? | [CONFIRM: owner] | [CONFIRM: needed-by] |
| Q-2 | What is the archive cutoff for EC-1? | [CONFIRM: owner] | [CONFIRM: needed-by] |
| Q-3 | What is the status-read event name? The paste says it is not final. | [CONFIRM: owner] | [CONFIRM: needed-by] |
| Q-4 | Which status cache is purged on rollback? | [CONFIRM: owner] | [CONFIRM: needed-by] |
| Q-5 | What is the current response shape of `GET /status/{order_ref}`, and does any existing client depend on fields beyond `{state, eta}`? | [CONFIRM: owner] | [CONFIRM: needed-by] |
| Q-6 | Can you paste the lines of `router.py`, `handler.py` and migration `0431_add_state.py` that this design relies on? | [CONFIRM: owner] | [CONFIRM: needed-by] |
| Q-7 | Does this design need DEP-1 (status events) and DEP-2 (email template slot)? | [CONFIRM: owner] | [CONFIRM: needed-by] |
| Q-8 | What is the flag-off behavior, and who owns the flag and its removal date? | [CONFIRM: owner] | [CONFIRM: needed-by] |
| Q-9 | Constraints (performance, compliance, cost) and engineering thresholds were not supplied. Which apply? | [CONFIRM: owner] | [CONFIRM: needed-by] |

## Sub-tasks (Jira-ready)

Delivery order follows the paste: 1 migration 0431, 2 read path with tests, 3 flag wiring default off. T-3 is the status-read event, named in the paste as a metrics need.

| ID | Task | Scope | DoD | Depends on | Serves | Owner |
|---|---|---|---|---|---|---|
| T-1 | Migration 0431 adds `state` | `migrations/0431_add_state.py` | Migration applies, and its reverse run is recorded and succeeds | — | REQ-1 (US-1) | [CONFIRM: owner] |
| T-2 | Read path: route `GET /status/{order_ref}` returns only `{state, eta}` and shows the archived message past the archive window | `services/checkout/status/router.py`, `services/checkout/status/handler.py` (`get_status`) | With no login, a reviewer sees only `state` and `eta` in the response; a test with an archived order shows the archived message | T-1 | REQ-1, REQ-2, EC-1 (US-1, US-2, US-3) | [CONFIRM: owner] |
| T-3 | Emit the status-read event when the status page is served | [CONFIRM: read the code] (emitter path) | Event named [CONFIRM: event name] is observable in the event stream when the status page is served | T-2 | REQ-1 (US-1); metric [CONFIRM: M-n from the success metrics] | [CONFIRM: owner] |
| T-4 | Flag wiring: `order_status_self_serve`, default off | [CONFIRM: flag platform] | Reviewer sees the flag default off, and the flag-off behavior is [CONFIRM: flag-off behavior]; flag owner and removal date recorded: [CONFIRM: flag owner and removal date] | T-2 | REQ-1 (US-1) | [CONFIRM: owner] |

## Handoff

To: sde/generate-test-ideas-and-cases · Carries: FM-1, FM-2, FM-3, FM-4, FM-5, T-1, T-2, T-3, T-4 · Open: [CONFIRM: read the code], [CONFIRM: guest access mechanism], [CONFIRM: archive cutoff], [CONFIRM: event name], [CONFIRM: cache name], [CONFIRM: current response shape], [CONFIRM: existing clients], [CONFIRM: behavior], [CONFIRM: detection path], [CONFIRM: flag-off behavior], [CONFIRM: whether this design needs DEP-1], [CONFIRM: whether this design needs DEP-2], [CONFIRM: flag platform], [CONFIRM: reverse run], [CONFIRM: threshold], [CONFIRM: link], [CONFIRM: TM-n from the threat model], [CONFIRM: M-n from the success metrics], [CONFIRM: alternatives not supplied], [CONFIRM: owner], [CONFIRM: needed-by], [CONFIRM: name], [CONFIRM: date], [CONFIRM: flag owner and removal date], [CONFIRM: constraints]

## Import target

Confluence — the RFC / tech design page.
Also: the Sub-tasks table imports as Jira sub-tasks; link the page from the GitHub tracking issue.
