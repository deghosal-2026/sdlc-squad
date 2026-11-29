# Fixture — sde/technical-design-and-breakdown

Synthetic end to end. Input facts come only from `docs/0.1.3-plans/14-canonical-story.md`;
anything the input lacks is `[CONFIRM]` in the artifact.

## Input

> Requirement (PRD paste):
> - REQ-1: A customer can see an order's status without logging in.
> - REQ-2: No personal data is shown without authentication.
> - EC-1: An order older than the archive window shows an "archived" message — window
>   `[CONFIRM: archive cutoff]`.
> - Non-goal: the chatbot (marketing ask, parked this phase).
> - Flag: `order_status_self_serve`, default off.
>
> Stories: US-1 Guest views order status via a link (REQ-1) · US-2 The status page shows no
> personal data (REQ-2) · US-3 An archived order shows the archived message (REQ-1, EC-1).
>
> Code (paste, synthetic):
> - `services/checkout/status/router.py`, route `GET /status/{order_ref}`
> - `services/checkout/status/handler.py`, function `get_status`
> - migration `migrations/0431_add_state.py`, reversible
>
> Contract: the response fields are `{state, eta}` and nothing else.
>
> Delivery: three PRs, in order — 1. migration 0431 · 2. read path with its tests ·
> 3. flag wiring, default off.
>
> Program roadmap rows: DEP-1 Status events · owning team Checkout · blocks MS-2 · status
> in-conversation. DEP-2 Email template slot · owning team Notifications · blocks MS-3 ·
> status not-started.
>
> Undo mechanics: the flag above; migration 0431 is reversible; rollback purges the status
> cache (cache name not supplied). Rollback does not undo status emails already sent.
> Constraints (performance, compliance, cost): not supplied.
>
> Metrics need: the PRD's metrics need a new "status-read event" when the status page is
> served (event name not final).

## Expected artifact

# Design: order-status self-service

Kit 0.1.3 · Skill sde/technical-design-and-breakdown · Schema technical-design-doc@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] · Serves: REQ-1, REQ-2 / US-1, US-2, US-3

## Affected modules / services
| Service / repo / path | Change | Risk |
|---|---|---|
| `services/checkout/status/router.py` — route `GET /status/{order_ref}` | Serve the route to a guest without login; current auth behavior [CONFIRM: read the code] | Unrecognised `order_ref` probed (FM-1) |
| `services/checkout/status/handler.py` — `get_status` | Return only `{state, eta}` unauthenticated; archived message for EC-1 | Personal data in the response (FM-2); stale state (FM-3); archive edge (FM-4) |
| `migrations/0431_add_state.py` | Apply 0431 (reversible); columns it adds [CONFIRM: read the code] | Partial apply (FM-5) |
| Flag `order_status_self_serve` | Gate the guest read path, default off | Links already sent while the flag is off (FM-6) |

## Data model & API / contract changes
- Data model: before — [CONFIRM: read the code]; after — `migrations/0431_add_state.py` applied, reversible.
- API: `GET /status/{order_ref}` → response `{state, eta}`, no other field when unauthenticated (REQ-2).
- Backwards compatibility: existing callers of the route [CONFIRM: existing clients]; breaking or additive is decided after that read — not asserted here.

## Flow
1. Guest → opens the status link (US-1) → `GET /status/{order_ref}` reaches `router.py`.
2. `router.py` → checks `order_status_self_serve` → off: prior behavior [CONFIRM: flag-off behavior]; on: calls `get_status`.
3. `get_status` → order inside the archive window → responds `{state, eta}`.
4. `get_status` → order older than [CONFIRM: archive cutoff] → responds with the archived message (EC-1, US-3).
5. `get_status` → emits the status-read event [CONFIRM: event name] → visible in Observability.

## External dependencies
| DEP-n (from the program roadmap) | What this design needs | Owning team |
|---|---|---|
| DEP-1 | Order-status events that supply `state` [CONFIRM: event schema] | Checkout |
| DEP-2 | Email template slot that carries the status link to the guest | Notifications |

## Failure modes & edge cases
| ID | Trigger | Behavior | Detection |
|---|---|---|---|
| FM-1 | Request for an `order_ref` the requester was not sent (guessing) | [CONFIRM: response for an unrecognised ref]; no order data returned | Metric: unrecognised-ref responses on `GET /status/{order_ref}` above [CONFIRM: threshold] |
| FM-2 | Unauthenticated response carries a field other than `state`, `eta` | Personal data exposed (breaks REQ-2) | Log: response-field check records any key outside `{state, eta}` [CONFIRM: log name] |
| FM-3 | DEP-1 status events missing or late | `state` stale beyond [CONFIRM: tolerance] | Metric: age of the newest status event per order above [CONFIRM: tolerance] |
| FM-4 | Order older than the archive window (EC-1) | Archived message, no `state` | Event: archived-message response counted [CONFIRM: metric name] |
| FM-5 | Migration 0431 fails or applies partially | `get_status` cannot read `state` [CONFIRM: error behavior] | Log: migration run exits non-zero; metric: route error rate above [CONFIRM: threshold] |
| FM-6 | Flag off while status links are already in sent emails | Link shows [CONFIRM: flag-off behavior] | Metric: `GET /status/{order_ref}` requests while the flag is off [CONFIRM: metric name] |

## Observability
- Engineering metrics on `GET /status/{order_ref}`: latency [CONFIRM: percentile] ≤ [CONFIRM: threshold]; error rate ≤ [CONFIRM: threshold].
- Status-read event (T-4) [CONFIRM: event name]; FM-1..FM-6 detections above.
- Dashboard and query: [CONFIRM: link].

## Security & privacy
- Data touched: order `state` and `eta`.
- Reachable by: anyone holding the status link, no login (REQ-1).
- Exposed unauthenticated: `{state, eta}` only (REQ-2); any other field is FM-2.
- Abuse case: guessing `order_ref` values to read other orders' status (FM-1); limit and link verification [CONFIRM: guest-access mechanism].

## Rollback
1. Flag `order_status_self_serve` off.
2. Reverse migration 0431.
3. Purge the status cache (`[CONFIRM: cache name]`).

It does **not** undo: status emails already sent.

## Alternatives considered
| Option | Why not |
|---|---|
| Show status only after login | Fails REQ-1 |
| The chatbot | Non-goal, parked this phase |
| Ship as one PR | The input splits it into three PRs: migration, read path, flag wiring |

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | How does a status link prove the guest may see the order? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | What is the archive cutoff for EC-1? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | Which clients call `GET /status/{order_ref}` today? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | What is the status cache's name? | [CONFIRM: owner] | [CONFIRM: date] |

## Sub-tasks (Jira-ready)
| ID | Task | Scope | DoD | Depends on | Serves | Owner |
|---|---|---|---|---|---|---|
| T-1 | Migration 0431 | `migrations/0431_add_state.py` | Applies and reverses cleanly in [CONFIRM: environment]; result visible in the migration log | — | US-1 / REQ-1 | [CONFIRM: owner] |
| T-2 | Read path returning `{state, eta}` only, with its tests | `router.py` `GET /status/{order_ref}`; `handler.py` `get_status` | Unauthenticated call returns exactly `state`, `eta`; tests green in CI | T-1 | US-1, US-2 / REQ-1, REQ-2 | [CONFIRM: owner] |
| T-3 | Archived message for EC-1, with its tests | `handler.py` `get_status` | Order older than [CONFIRM: archive cutoff] returns the archived message; tests green in CI | T-2 | US-3 / REQ-1 | [CONFIRM: owner] |
| T-4 | Emit the status-read event | `handler.py` `get_status` | Event [CONFIRM: event name] visible on [CONFIRM: link] after a test read | T-2 | US-1 / REQ-1 | [CONFIRM: owner] |
| T-5 | Flag wiring, default off | `router.py`; flag `order_status_self_serve` | Flag off: prior behavior; flag on: T-2 path — both shown by a second engineer | T-2 | US-1 / REQ-1 | [CONFIRM: owner] |

PR split (from the input): PR 1 = T-1 · PR 2 = T-2, T-3, T-4 · PR 3 = T-5.

## Handoff
To: sde/generate-test-ideas-and-cases — with the automation surface and environment constraints · Carries: FM-1, FM-2, FM-3, FM-4, FM-5, FM-6, T-1, T-2, T-3, T-4, T-5 · Open: [CONFIRM: name] · [CONFIRM: date] · [CONFIRM: read the code] · [CONFIRM: existing clients] · [CONFIRM: flag-off behavior] · [CONFIRM: archive cutoff] · [CONFIRM: event name] · [CONFIRM: event schema] · [CONFIRM: response for an unrecognised ref] · [CONFIRM: threshold] · [CONFIRM: log name] · [CONFIRM: tolerance] · [CONFIRM: metric name] · [CONFIRM: error behavior] · [CONFIRM: percentile] · [CONFIRM: link] · [CONFIRM: guest-access mechanism] · [CONFIRM: cache name] · [CONFIRM: owner] · [CONFIRM: environment]

## Import target
Confluence — the RFC / tech design page.
Also: the Sub-tasks table imports as Jira sub-tasks; link the page from the GitHub tracking issue.

## Checks

- [ ] Second line is the stamp: `Kit 0.1.3 · Skill sde/technical-design-and-breakdown · Schema technical-design-doc@0.1.3`
- [ ] All 12 schema sections present, in schema order, headings verbatim
- [ ] Affected modules carry full path + symbol from the paste, or `[CONFIRM: read the code]`
- [ ] Breaking/additive not asserted without the existing-clients read (`[CONFIRM]`)
- [ ] Every FM has a detection path (metric, condition, log or event; never `—`, never a test)
- [ ] External dependencies reference DEP-1 and DEP-2 verbatim; no DEP minted
- [ ] Rollback has three ordered steps from the input's undo mechanics (flag off, reverse migration 0431, purge the status cache with its name `[CONFIRM]`), then what it does not undo (status emails already sent)
- [ ] A T-n exists for the migration, the read path, the flag wiring and the emitted event
- [ ] Every T has a DoD someone else can check, a Serves (US-n / REQ-n, or `[CONFIRM: source]`) and Owner `[CONFIRM: owner]`
- [ ] Response fields are `{state, eta}` only
- [ ] Paste-clean: no HTML, no emoji
- [ ] Import target block present (one destination + one Also line)
- [ ] `## Handoff` sits immediately before the Import target: To names the next skill, Carries lists IDs from the artifact verbatim, Open lists every distinct `[CONFIRM]` item in the artifact verbatim, once each
- [ ] Every table has a header and alignment row
- [ ] Only registered ID prefixes, hyphenated
- [ ] No number, date or name absent from the input
- [ ] ISO dates only
