# Instrumentation and dashboard spec: order-status self-serve metrics

Kit 0.1.3 · Skill dat/instrumentation-and-dashboard-spec · Schema instrumentation-spec@0.1.3

> Status: Draft · Owner: Avery Chen (DAT) · Last updated: [CONFIRM: date] ·
> Serves: M-1, M-2, M-3

## Events
| ID | Event name | Fires when | Properties | Exists today? | Serves (M-n) | Emitting owner |
|---|---|---|---|---|---|---|
| EV-1 | [CONFIRM: event name] | A "where is my order" ticket is created in the support queue | Order reference (every ticket carries one) | Yes [source: support queue export] | M-1 (numerator) | [CONFIRM: owner] |
| EV-2 | [CONFIRM: event name] | An order-tracking page visit by a logged-out visitor | [CONFIRM: property name] (logged-in state) | Yes [source: tracking analytics export] | M-2 (denominator) | [CONFIRM: owner] |
| EV-3 | [CONFIRM: event name] (design T-4, emitted in `get_status`) | The status page is read through `get_status`; exact trigger [CONFIRM: trigger] | [CONFIRM: property name] (guest-link flag); [CONFIRM: property name] (personal-data-shown flag); response fields `state`, `eta` | No — needs emitting | M-2 (numerator); M-3 (numerator and denominator) | [CONFIRM: owner] |

Gap: the M-3 numerator (status-page views showing a personal-data field) has no property yet.
The design's T-4 response fields are `{state, eta}`, which do not name one. The flag is named as a need, not invented.

## Property checks
| Event | Property | Needed for | Personal data? | Source |
|---|---|---|---|---|
| EV-1 | Order reference | Questioned: no M-n in the block counts by it (M-1 counts tickets per month) | [CONFIRM: PD-n from the privacy review] | Support queue export |
| EV-2 | Logged-in state ([CONFIRM: property name]) | M-2 (splits the logged-out denominator) | [CONFIRM: PD-n from the privacy review] | Tracking analytics export |
| EV-3 | Guest-link flag ([CONFIRM: property name]) | M-2 (numerator) | [CONFIRM: PD-n from the privacy review] | Design T-4 (not final) |
| EV-3 | Personal-data-shown flag ([CONFIRM: property name]) | M-3 (numerator) | [CONFIRM: PD-n from the privacy review] | M-3 definition in the metrics block; not among T-4 response fields |
| EV-3 | `state`, `eta` (response fields) | Questioned: no M-n in the block names them | [CONFIRM: PD-n from the privacy review] | Design T-4 response fields |

## Dashboard panels
| ID | Panel | Shows (M-n) | Definition | Query | Baseline or threshold | Owner |
|---|---|---|---|---|---|---|
| DB-1 | Order-status tickets per month | M-1 | Count of "where is my order" tickets in the support queue per calendar month (numerator); no denominator | [CONFIRM: query] (tool: [CONFIRM: dashboard tool]) | Baseline 412 per month [source: queue export] | [CONFIRM: owner] |
| DB-2 | Logged-out self-serve status reach | M-2 | Status-page views via the guest link (numerator) / logged-out order-tracking page visits (denominator) | [CONFIRM: query] (tool: [CONFIRM: dashboard tool]) | [CONFIRM: baseline]. Arithmetic, not a baseline: last month 18,000 visits × 65% logged out = 11,700 logged-out visits [source: tracking analytics export] | [CONFIRM: owner] |
| DB-3 | Personal data shown without authentication | M-3 | Status-page views showing a personal-data field (numerator) / status-page views (denominator) | [CONFIRM: query] (tool: [CONFIRM: dashboard tool]) | Threshold 0 (M-3, given by Rina Shah) | [CONFIRM: owner] |

Flag `order_status_self_serve` (default off): whether panels split by flag state is [CONFIRM: flag split].

## Data-quality checks
| Check | On | Rule | Threshold | Action on failure | Owner |
|---|---|---|---|---|---|
| Order reference present on every ticket | EV-1 | Share of "where is my order" tickets with no order reference | [CONFIRM: threshold] | [CONFIRM: action] | [CONFIRM: owner] |
| Support queue export freshness | EV-1 (DB-1) | Age of the export when DB-1 is read | [CONFIRM: threshold] | [CONFIRM: action] | [CONFIRM: owner] |
| Tracking analytics export freshness | EV-2 (DB-2) | Age of the export when DB-2 is read | [CONFIRM: threshold] | [CONFIRM: action] | [CONFIRM: owner] |
| Personal data shown without authentication | EV-3 (DB-3) | Count of status-page views with the personal-data-shown flag set | 0 (M-3, given by Rina Shah) | [CONFIRM: action] | [CONFIRM: owner] |

Engineering metrics: latency and error rate of `get_status` are named here for the SRE's `SLI-n` and the design's §Observability. No panels or thresholds are set here.

## Handoff
To: sde/technical-design-and-breakdown for the event tasks · Carries: EV-1, EV-2, EV-3, DB-1, DB-2, DB-3 · Open: [CONFIRM: event name] · [CONFIRM: property name] · [CONFIRM: trigger] · [CONFIRM: PD-n from the privacy review] · [CONFIRM: query] · [CONFIRM: dashboard tool] · [CONFIRM: baseline] · [CONFIRM: flag split] · [CONFIRM: owner] · [CONFIRM: threshold] · [CONFIRM: action] · [CONFIRM: date]

## Import target
Confluence — the analytics spec page for this initiative.
Also: the Events table pastes into the team's tracking plan, by hand.
