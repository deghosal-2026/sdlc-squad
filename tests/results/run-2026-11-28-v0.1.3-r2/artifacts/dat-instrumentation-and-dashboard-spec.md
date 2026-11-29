# Instrumentation and dashboard spec: order-status self-serve

> Status: Draft · Owner: Avery Chen · Last updated: [CONFIRM: date] ·
> Serves: M-1, M-2, M-3 (metrics block, owner Rina Shah)

## Events
| ID | Event name | Fires when | Properties | Exists today? | Serves (M-n) | Emitting owner |
|---|---|---|---|---|---|---|
| EV-1 | [CONFIRM: event name] (support queue ticket) | A "where is my order" ticket enters the support queue | order reference [source: queue export]; [CONFIRM: property name] (ticket created date, for the calendar month) | Yes [source: queue export] | M-1 | [CONFIRM: owner] |
| EV-2 | [CONFIRM: event name] (order-tracking page visit) | An order-tracking page visit, logged in or logged out | [CONFIRM: property name] (logged in or logged out) | Yes [source: tracking analytics export] | M-2 | [CONFIRM: owner] |
| EV-3 | [CONFIRM: event name] (status read, T-4; name not final) | `get_status` serves a status read [CONFIRM: one status read = one status-page view] | [CONFIRM: property name] (reached via the guest link); [CONFIRM: property name] (authenticated or not); [CONFIRM: property name] (personal-data field shown) | No — needs emitting (T-4, in `get_status`) | M-2, M-3 | [CONFIRM: owner] |

Measurement needs, verbatim from the metrics block:

- M-1 numerator: "where is my order" tickets in the support queue, from EV-1. Denominator: calendar month. That is a period, not an event, so EV-1 needs a created date to bucket tickets by month.
- M-2 numerator: status-page views via the guest link, from EV-3. Denominator: logged-out order-tracking page visits, from EV-2.
- M-3 numerator: status-page views showing a personal-data field, from EV-3. Denominator: status-page views, from EV-3.

Gaps:

- EV-3 does not exist yet, and its name and properties are not final (T-4). M-2's numerator and both sides of M-3 have no data until it ships.
- EV-3 needs a property that marks guest-link views, or M-2's numerator cannot be told apart from other status reads.
- No property records the state of flag `order_status_self_serve`. Without one, no check can catch EV-3 firing while the flag is off.

## Property checks
| Event | Property | Needed for | Personal data? | Source |
|---|---|---|---|---|
| EV-1 | order reference | No M-n (M-1 counts tickets). Questioned: drop it from the spec, or name the M-n it serves | [CONFIRM: PD-n from the privacy review] | queue export |
| EV-1 | [CONFIRM: property name] (ticket created date) | M-1 denominator (calendar month) | [CONFIRM: PD-n from the privacy review] | [CONFIRM: source — queue export field] |
| EV-2 | [CONFIRM: property name] (logged in or logged out) | M-2 denominator | [CONFIRM: PD-n from the privacy review] | tracking analytics export |
| EV-3 | [CONFIRM: property name] (reached via the guest link) | M-2 numerator | [CONFIRM: PD-n from the privacy review] | T-4 (not final) |
| EV-3 | [CONFIRM: property name] (authenticated or not) | M-3 numerator | [CONFIRM: PD-n from the privacy review] | T-4 (not final) |
| EV-3 | [CONFIRM: property name] (personal-data field shown) | M-3 numerator | [CONFIRM: PD-n from the privacy review] | T-4 (not final). Response fields `{state, eta}` [source: design]; which of them count as personal data is the privacy review's call |

## Dashboard panels
| ID | Panel | Shows (M-n) | Definition | Query | Baseline or threshold | Owner |
|---|---|---|---|---|---|---|
| DB-1 | Order-status tickets per month | M-1 | Count of "where is my order" tickets in the support queue / calendar month | [CONFIRM: query] | Baseline 412 [source: queue export] | [CONFIRM: owner] |
| DB-2 | Logged-out tracking visits that reach the self-serve status page | M-2 | Status-page views via the guest link / logged-out order-tracking page visits | [CONFIRM: query] | Baseline [CONFIRM: baseline]. Denominator last month: 18,000 visits × 65% logged out = 11,700 logged-out visits [source: tracking analytics export] | [CONFIRM: owner] |
| DB-3 | Personal data shown without authentication (REQ-2) | M-3 | Status-page views showing a personal-data field / status-page views | [CONFIRM: query] | Threshold 0 (given by Rina Shah) | [CONFIRM: owner] |

## Data-quality checks
| Check | On | Rule | Threshold | Action on failure | Owner |
|---|---|---|---|---|---|
| Missing created date | EV-1 | "Where is my order" ticket rows with no ticket created date | [CONFIRM: threshold] | Mark DB-1 as unreliable for that month until the export is fixed | [CONFIRM: owner] |
| Export freshness | EV-1 (queue export) | Time since the last queue export landed | [CONFIRM: threshold] | Mark DB-1 as stale | [CONFIRM: owner] |
| Missing login state | EV-2 | Visits with no logged-in / logged-out value | [CONFIRM: threshold] | Mark DB-2 as unreliable for the period | [CONFIRM: owner] |
| Export freshness | EV-2 (tracking analytics export) | Time since the last tracking analytics export landed | [CONFIRM: threshold] | Mark DB-2 as stale | [CONFIRM: owner] |
| Missing guest-link marker | EV-3 | Status reads with no guest-link value | [CONFIRM: threshold] | Mark DB-2 as unreliable for the period | [CONFIRM: owner] |
| Missing authentication state | EV-3 | Status reads with no authenticated-or-not value | [CONFIRM: threshold] | Mark DB-3 as unreliable. M-3 cannot be read as 0 while this fails | [CONFIRM: owner] |
| Missing personal-data-field marker | EV-3 | Status reads with no personal-data-field-shown value | [CONFIRM: threshold] | Mark DB-3 as unreliable. M-3 cannot be read as 0 while this fails | [CONFIRM: owner] |
| Freshness | EV-3 | Time since the last EV-3 landed [CONFIRM: where EV-3 lands] | [CONFIRM: threshold] | Mark DB-2 and DB-3 as stale | [CONFIRM: owner] |

Engineering metrics handoff: latency and error rate of `get_status` go to the SRE's [CONFIRM: SLI-n from the SLO page] and to the design's §Observability. This spec has no panels or thresholds for them.

## Import target
Confluence — the analytics spec page for this initiative.
Also: the Events table pastes into the team's tracking plan, by hand.
