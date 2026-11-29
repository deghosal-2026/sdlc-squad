Before you paste any more material: please take customer names, emails, account IDs and order numbers out of any export rows. The queue export carries an order reference on every ticket, so redact those values before pasting sample rows.

Some inputs are missing, so I would normally ask these three questions first:

1. Which dashboard tool do you use, and which warehouse tables do the queries run against?
2. Who owns each event (the queue export, the tracking export, the T-4 status-read event) and each panel?
3. What data-quality thresholds do you want for missing properties, freshness and volume? I do not propose them.

You are not available to answer them, so I have drafted the spec anyway. Every gap is marked `[CONFIRM: ...]`.

---

# Instrumentation and dashboard spec: order-status self-serve (Meridian Outfitters)

> Status: Draft · Owner: Avery Chen · Last updated: 2026-11-28 ·
> Serves: M-1, M-2, M-3, from the metrics block (owner Rina Shah)

Measurement needs (step 1). Each numerator and denominator is quoted word for word from the metrics block:

- M-1 numerator: "where is my order" tickets in the support queue. Denominator: calendar month. This is a reporting period, not an event, so no `EV-n` is needed. The panel groups by month.
- M-2 numerator: status-page views via the guest link. Denominator: logged-out order-tracking page visits.
- M-3 numerator: status-page views showing a personal-data field. Denominator: status-page views.

## Events
| ID | Event name | Fires when | Properties | Exists today? | Serves (M-n) | Emitting owner |
|---|---|---|---|---|---|---|
| EV-1 | [CONFIRM: event name] ("where is my order" ticket) | A "where is my order" ticket enters the support queue | ticket category [CONFIRM: property name]; created date [CONFIRM: property name]; order reference | Yes [source: support queue export] | M-1 | [CONFIRM: owner] |
| EV-2 | [CONFIRM: event name] (order-tracking page visit) | A visitor loads the order-tracking page, logged in or logged out | logged-in / logged-out state [CONFIRM: property name]; visit date [CONFIRM: property name] | Yes [source: tracking analytics export] | M-2 | [CONFIRM: owner] |
| EV-3 | [CONFIRM: event name] (status-read, design task T-4) | `get_status` returns a status to the self-serve status page | entry source, guest link or not [CONFIRM: property name]; fields shown, from the response `{state, eta}` [CONFIRM: property name]; view date [CONFIRM: property name] | No — needs emitting (T-4; name and properties not final) | M-2, M-3 | [CONFIRM: owner] |

Gaps and assumptions to confirm:

- M-2 numerator and M-3 denominator are both "status-page views". This draft assumes the T-4 status-read event (fired in `get_status`) counts as one status-page view. A `get_status` call and a rendered page view may not be one-to-one, for example on retries or on calls from other surfaces. [CONFIRM: is one T-4 status-read one status-page view, or does the status page need its own page-view event?]
- M-2 needs to know whether a view came "via the guest link". Nothing in the supplied material carries that today, so EV-3 needs an entry-source property. [CONFIRM: property name]
- M-3 needs to know, per view, whether any personal-data field was shown. EV-3 must record which fields it returned. Today's response fields are `{state, eta}`. Whether either one is personal data is a question for the privacy review (see Property checks).
- M-2: is a guest-link status-page view also counted as a logged-out order-tracking page visit (EV-2), or are they separate pages? The answer decides whether the numerator is a subset of the denominator. [CONFIRM: page relationship]

## Property checks
| Event | Property | Needed for | Personal data? | Source |
|---|---|---|---|---|
| EV-1 | ticket category [CONFIRM: property name] | M-1 (filters to "where is my order") | [CONFIRM: PD-n from the privacy review] | support queue export |
| EV-1 | created date [CONFIRM: property name] | M-1 (calendar-month denominator) | [CONFIRM: PD-n from the privacy review] | support queue export |
| EV-1 | order reference | No M-n as written. Questioned: drop it from the spec's extract unless a metric or experiment needs ticket-to-order joins | [CONFIRM: PD-n from the privacy review] | support queue export |
| EV-2 | logged-in / logged-out state [CONFIRM: property name] | M-2 (denominator: logged-out visits) | [CONFIRM: PD-n from the privacy review] | tracking analytics export |
| EV-2 | visit date [CONFIRM: property name] | M-2 (period) | [CONFIRM: PD-n from the privacy review] | tracking analytics export |
| EV-3 | entry source, guest link or not [CONFIRM: property name] | M-2 (numerator: views via the guest link) | [CONFIRM: PD-n from the privacy review] | T-4 (not yet emitted) |
| EV-3 | fields shown, from `{state, eta}` [CONFIRM: property name] | M-3 (numerator: views showing a personal-data field) | [CONFIRM: PD-n from the privacy review] for `state` and for `eta` | T-4 response fields |
| EV-3 | view date [CONFIRM: property name] | M-2, M-3 (period) | [CONFIRM: PD-n from the privacy review] | T-4 (not yet emitted) |

Not added: the flag state of `order_status_self_serve` (default off). No M-n as written needs it as a property. If you want M-2 or M-3 read by flag state, say so and I will add it with its check. [CONFIRM: flag-state property needed?]

## Dashboard panels
| ID | Panel | Shows (M-n) | Definition | Query | Baseline or threshold | Owner |
|---|---|---|---|---|---|---|
| DB-1 | Order-status tickets per month | M-1 | Count of "where is my order" tickets in the support queue (EV-1), grouped by calendar month | [CONFIRM: query] | Baseline 412 [source: queue export, via the metrics block]; target [CONFIRM: threshold] | [CONFIRM: owner] |
| DB-2 | Logged-out tracking visits reaching the self-serve status page | M-2 | Status-page views via the guest link (EV-3, entry source = guest link) divided by logged-out order-tracking page visits (EV-2, state = logged out), per period | [CONFIRM: query] | Baseline [CONFIRM: baseline] (per the metrics block). Last month's denominator, from the tracking export: 18,000 visits × 65% logged out = 11,700 logged-out visits. Numerator not measurable until EV-3 ships. | [CONFIRM: owner] |
| DB-3 | Personal data shown without authentication (REQ-2) | M-3 | Status-page views showing a personal-data field (EV-3, fields shown include a field marked as personal data) divided by status-page views (EV-3), per period | [CONFIRM: query] | Threshold 0 (given by Rina Shah, metrics block) | [CONFIRM: owner] |

Hand-off: latency and error rate of `get_status` are engineering metrics. They belong to the SRE's [CONFIRM: SLI-n from the SLOs] and the design's §Observability, so this spec defines no panels or thresholds for them.

## Data-quality checks
| Check | On | Rule | Threshold | Action on failure | Owner |
|---|---|---|---|---|---|
| Missing category | EV-1 | Ticket rows with no ticket category | [CONFIRM: threshold] | Exclude from DB-1 and flag the month as incomplete; raise with the queue export owner | [CONFIRM: owner] |
| Export freshness | EV-1 | The latest support queue export covers the month being reported | [CONFIRM: threshold] | Mark DB-1 stale; do not report M-1 for that month | [CONFIRM: owner] |
| Missing login state | EV-2 | Visit rows with no logged-in / logged-out state | [CONFIRM: threshold] | Exclude from the DB-2 denominator and report the excluded count | [CONFIRM: owner] |
| Export freshness | EV-2 | The latest tracking analytics export covers the period being reported | [CONFIRM: threshold] | Mark DB-2 stale | [CONFIRM: owner] |
| Missing entry source | EV-3 | Status-read rows with no entry source | [CONFIRM: threshold] | Exclude from the DB-2 numerator and report the excluded count; raise with the T-4 owner | [CONFIRM: owner] |
| Missing fields-shown | EV-3 | Status-read rows with no fields-shown value. Without it, M-3 cannot be computed for that view. | [CONFIRM: threshold] | Treat DB-3 as unverified for the period; raise with the T-4 owner | [CONFIRM: owner] |
| Fires when it should not | EV-3 | EV-3 guest-link rows while `order_status_self_serve` is off | [CONFIRM: threshold] | Investigate the flag and the emitter; hold DB-2 for the period | [CONFIRM: owner] |
| Personal data shown | EV-3 | Any view whose fields shown include a personal-data field | M-3 threshold 0 (metrics block) | Escalate at once to Rina Shah (M-3 owner) and [CONFIRM: escalation path] | [CONFIRM: owner] |

## Import target
Confluence — the analytics spec page for this initiative.
Also: the Events table pastes into the team's tracking plan, by hand.

---

Read-back: each M-n numerator and denominator has an `EV-n`, or is named as a gap or as a period (M-1's calendar month). EV-1 and EV-2 are marked as existing, with their export as the source. EV-3 is marked "No — needs emitting" (T-4). I did not invent any event name, property name, query or threshold. The only derived number is 11,700, shown as arithmetic from your export. I did not verify any export contents, because none were pasted.

Next stop when you accept this: SDE carries EV-3 into T-4, and SEC's privacy review fills the Personal data? cells. I will not start either one.
