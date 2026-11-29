# Fixture — dat/instrumentation-and-dashboard-spec

Synthetic end to end (fictional Meridian Outfitters). Facts from
`docs/0.1.3-plans/14-canonical-story.md` only; every gap is a `[CONFIRM]`.

## Input

> Instrumentation and dashboard spec for the order-status self-serve metrics block
> (Meridian Outfitters, fictional). Spec owner: Avery Chen (DAT).
>
> Metrics block (owner Rina Shah):
> - M-1 Order-status tickets per month: "where is my order" tickets in the support queue /
>   calendar month; baseline 412 [source: queue export].
> - M-2 Logged-out tracking visits that reach the self-serve status page: status-page views
>   via the guest link / logged-out order-tracking page visits; baseline [CONFIRM].
> - M-3 Personal data shown without authentication (REQ-2): status-page views showing a
>   personal-data field / status-page views; threshold 0 (given by Rina Shah).
>
> Tracked today:
> - Support queue export: "where is my order" tickets; every ticket carries its order
>   reference.
> - Tracking analytics export: order-tracking page visits, logged in or logged out. Last
>   month: 18,000 visits; 65% logged out.
>
> New: the design's status-read event (T-4, emitted in `get_status`); its name and
> properties are not final. The response fields are `{state, eta}`.
> Flag: `order_status_self_serve`, default off.
>
> Not supplied: dashboard tool, query tables, emitting owners, data-quality thresholds,
> privacy review.

## Expected artifact

# Instrumentation and dashboard spec: order-status self-serve

Kit 0.1.3 · Skill dat/instrumentation-and-dashboard-spec · Schema instrumentation-spec@0.1.3

> Status: Draft · Owner: Avery Chen · Last updated: [CONFIRM: ISO date] ·
> Serves: M-1, M-2, M-3

## Events

| ID | Event name | Fires when | Properties | Exists today? | Serves (M-n) | Emitting owner |
|---|---|---|---|---|---|---|
| EV-1 | "where is my order" ticket | A support ticket is logged as "where is my order" | order reference [source: queue export]; [CONFIRM: other properties in the queue export] | Yes [source: queue export] | M-1 | [CONFIRM: owner] |
| EV-2 | Order-tracking page visit | A visitor opens the order-tracking page | logged in or logged out [source: tracking analytics export] | Yes [source: tracking analytics export] | M-2 (denominator) | [CONFIRM: owner] |
| EV-3 | Status-read event [CONFIRM: event name] | `get_status` returns a status (T-4) [CONFIRM: trigger] | [CONFIRM: properties]; needs the two below | No — needs emitting (T-4) | M-2 (numerator), M-3 | [CONFIRM: owner] |

Gap: none. Every M-n numerator and denominator has an event above.

## Property checks

| Event | Property | Needed for | Personal data? | Source |
|---|---|---|---|---|
| EV-1 | Order reference | Tracing a ticket to its order (M-1 per order or per experiment arm) | [CONFIRM: PD-n from the privacy review] | Queue export |
| EV-2 | Logged in or logged out | M-2 denominator: logged-out visits only | [CONFIRM: PD-n from the privacy review] | Tracking analytics export |
| EV-3 | Entry path, guest link or other [CONFIRM: property name] | M-2 numerator: views via the guest link | [CONFIRM: PD-n from the privacy review] | M-2 definition |
| EV-3 | Personal-data fields shown [CONFIRM: property name] | M-3 numerator: views showing a personal-data field | [CONFIRM: PD-n from the privacy review] | M-3 definition; response fields `{state, eta}` |

## Dashboard panels

| ID | Panel | Shows (M-n) | Definition | Query | Baseline or threshold | Owner |
|---|---|---|---|---|---|---|
| DB-1 | Order-status tickets per month | M-1 | Count of EV-1 per calendar month | [CONFIRM: query; tables not supplied] | Baseline 412 [source: queue export] | [CONFIRM: owner] |
| DB-2 | Logged-out visits reaching the status page | M-2 | EV-3 with entry path guest link / EV-2 logged out, per [CONFIRM: period] | [CONFIRM: query; tables not supplied] | [CONFIRM: baseline] | [CONFIRM: owner] |
| DB-3 | Logged-out order-tracking visits | M-2 (denominator) | Count of EV-2 logged out per calendar month | [CONFIRM: query; tables not supplied] | Last month: 18,000 × 0.65 = 11,700 [source: tracking analytics export] | [CONFIRM: owner] |
| DB-4 | Personal data shown without authentication | M-3 | EV-3 with one or more personal-data fields shown / EV-3 | [CONFIRM: query; tables not supplied] | Threshold 0 (M-3, given by Rina Shah) | [CONFIRM: owner] |

Engineering metrics for the SRE's SLI-n and the design's §Observability: status-page latency,
status-page error rate (no panels or thresholds here).

## Data-quality checks

| Check | On | Rule | Threshold | Action on failure | Owner |
|---|---|---|---|---|---|
| Order reference present | EV-1 | Share of EV-1 rows without an order reference | [CONFIRM: threshold] | Flag M-1 per-order counts as incomplete; raise with the queue export owner [CONFIRM: owner] | [CONFIRM: owner] |
| Login state present | EV-2 | Share of EV-2 rows with no logged-in or logged-out value | [CONFIRM: threshold] | Flag DB-2 and DB-3 as incomplete | [CONFIRM: owner] |
| Event fires only when expected | EV-3 | EV-3 count while `order_status_self_serve` is off | [CONFIRM: expected count with the flag off] | Check the flag wiring with the SDE [CONFIRM: owner] | [CONFIRM: owner] |
| Guardrail field check | EV-3 | EV-3 rows with one or more personal-data fields shown | 0 (M-3, given by Rina Shah) | Raise to Rina Shah for the M-3 decision rule (turn `order_status_self_serve` off) | [CONFIRM: owner] |
| Export freshness | EV-1, EV-2 | Age of the newest row in each export | [CONFIRM: threshold] | Mark DB-1 to DB-4 stale | [CONFIRM: owner] |

## Handoff
To: sde/technical-design-and-breakdown for the event tasks · Carries: EV-1, EV-2, EV-3, DB-1, DB-2, DB-3, DB-4 · Open: [CONFIRM: ISO date] · [CONFIRM: other properties in the queue export] · [CONFIRM: owner] · [CONFIRM: event name] · [CONFIRM: trigger] · [CONFIRM: properties] · [CONFIRM: PD-n from the privacy review] · [CONFIRM: property name] · [CONFIRM: query; tables not supplied] · [CONFIRM: period] · [CONFIRM: baseline] · [CONFIRM: threshold] · [CONFIRM: expected count with the flag off]

## Import target
Confluence — the analytics spec page for this initiative.
Also: the Events table pastes into the team's tracking plan, by hand.

## Checks

- [ ] Second line is the stamp: `Kit 0.1.3 · Skill dat/instrumentation-and-dashboard-spec · Schema instrumentation-spec@0.1.3`
- [ ] Every M-n numerator and denominator (M-1, M-2, M-3) has an EV-n; gap line present
- [ ] M-1..M-3 referenced verbatim from the input; no new M-n minted
- [ ] Every event existence-checked: EV-1 and EV-2 "Yes" with their source; EV-3 "No — needs
      emitting (T-4)"
- [ ] The new event is "Status-read event [CONFIRM: event name]"; its properties are
      `[CONFIRM: properties]`; the two needed properties are stated as needs with
      `[CONFIRM: property name]`, not named
- [ ] Every property's Personal data? cell is `[CONFIRM: PD-n from the privacy review]` (no
      privacy review supplied); no "No" asserted without one, no PD-n invented
- [ ] Every query is `[CONFIRM: query; tables not supplied]`; definitions follow the metrics
      block
- [ ] DB-3 baseline shown as arithmetic: 18,000 × 0.65 = 11,700
- [ ] Only the given thresholds appear: M-3 threshold 0 (Rina Shah); every other threshold is
      `[CONFIRM: threshold]`
- [ ] Engineering metrics (latency, error rate) named on one line and handed to the SRE's SLI-n;
      no panels or thresholds for them
- [ ] Emitting, panel and check owners `[CONFIRM: owner]`; Avery Chen only as spec owner, as the input names her
- [ ] Import target block present, with one `Also:` line
- [ ] `## Handoff` sits immediately before the Import target: To names the next skill, Carries lists IDs from the artifact verbatim, Open lists every distinct `[CONFIRM]` item in the artifact verbatim, once each
- [ ] Every table has a header and alignment row
- [ ] Only registered ID prefixes, hyphenated (EV-1..EV-3, DB-1..DB-4, M-1..M-3, REQ-2, T-4)
- [ ] No number, date or name absent from the input (the only numbers are 412, 18,000, 65%,
      11,700 as arithmetic, and the threshold 0)
- [ ] ISO dates only (none asserted; the last-updated date is `[CONFIRM]`)
- [ ] Paste-clean: no HTML, no emoji
