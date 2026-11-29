# Instrumentation and dashboard spec: In-place update of Pod resources

Kit 0.1.3 · Skill dat/instrumentation-and-dashboard-spec · Schema instrumentation-spec@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] ·
> Serves: M-1, M-2

## Events

Measurement needs, verbatim from the metrics block. M-1 numerator: resource changes to a running container's CPU or memory request or limit applied with no container restart. M-1 denominator: resource changes to a running container's CPU or memory request or limit applied. M-2 numerator and denominator: [CONFIRM: numerator / denominator] in the metrics block.

Existence: you stated that no events or exports exist today beyond what the input names. The input (KEP-1287 Problem, Goals, Non-goals) names no event or export, so both events below are "No — needs emitting". No technical design (`T-n`) was supplied: [CONFIRM: T-n from the technical design].

| ID | Event name | Fires when | Properties | Exists today? | Serves (M-n) | Emitting owner |
|---|---|---|---|---|---|---|
| EV-1 | [CONFIRM: event name] | A resource change to a running container's CPU or memory request or limit is applied and the container did not restart | Event time: [CONFIRM: property name] | No — needs emitting | M-1 (numerator) | [CONFIRM: owner] |
| EV-2 | [CONFIRM: event name] | A resource change to a running container's CPU or memory request or limit is applied, whether or not the container restarted | Event time: [CONFIRM: property name]; whether the container restarted as a result of the change: [CONFIRM: property name] | No — needs emitting | M-1 (denominator) | [CONFIRM: owner] |

Gaps:

- M-2 (guardrail) has no event. The metrics block names no guardrail and no numerator or denominator for it, so no `EV-n` is minted: [CONFIRM: M-2 guardrail, numerator / denominator].
- G-2, G-3 and G-4 have no metric in the metrics block, so this spec serves none of them: [CONFIRM: metrics for G-2, G-3, G-4].
- Event names and property names are not agreed with the SDE or with you; the need is stated, the name is not invented.

## Property checks

| Event | Property | Needed for | Personal data? | Source |
|---|---|---|---|---|
| EV-1 | Event time: [CONFIRM: property name] | M-1 (placing the numerator in a period; the period itself is [CONFIRM: period]) | [CONFIRM: PD-n from the privacy review] | [CONFIRM: source] |
| EV-2 | Event time: [CONFIRM: property name] | M-1 (placing the denominator in the same period) | [CONFIRM: PD-n from the privacy review] | [CONFIRM: source] |
| EV-2 | Whether the container restarted as a result of the change: [CONFIRM: property name] | M-1 (cross-check of EV-1 against EV-2, used by the data-quality checks) | [CONFIRM: PD-n from the privacy review] | [CONFIRM: source] |

No privacy review was supplied, so no property is marked "No". Whether any of these properties is personal data is for the SEC privacy review, not this spec.

## Dashboard panels

| ID | Panel | Shows (M-n) | Definition | Query | Baseline or threshold | Owner |
|---|---|---|---|---|---|---|
| DB-1 | Resource changes applied without a container restart | M-1 | Numerator: count of EV-1 in the period. Denominator: count of EV-2 in the same period. The panel shows the ratio with both counts beside it, so the ratio is never read without its denominator. Period: [CONFIRM: period] | [CONFIRM: query] | Baseline [CONFIRM: baseline]; target [CONFIRM: target] (both from the metrics block, where they are also unset) | [CONFIRM: owner] |

Gaps:

- No panel for M-2: the metrics block gives it no definition to show ([CONFIRM: M-2 guardrail, numerator / denominator]).
- The dashboard tool and the warehouse tables are not supplied: [CONFIRM: dashboard tool and warehouse tables].
- The metrics block's review dates and decision rules for M-1 and M-2 are [CONFIRM: review date]; DB-1 is the panel the M-1 decision rule would read.

## Data-quality checks

| Check | On | Rule | Threshold | Action on failure | Owner |
|---|---|---|---|---|---|
| Restart property missing | EV-2 | Every EV-2 row carries the restart property defined above | [CONFIRM: threshold] | Treat DB-1 as unreliable for that period and return the gap to the emitting owner | [CONFIRM: owner] |
| EV-1 fired for a restart | EV-1, EV-2 | Every EV-1 has a matching EV-2 row whose restart property says the container did not restart; an EV-1 with no such row, or with a restart, is an event firing when it should not | [CONFIRM: threshold] | Treat DB-1's numerator as overstated for that period and return the mismatch to the emitting owner | [CONFIRM: owner] |
| EV-1 exceeds EV-2 | EV-1, EV-2 | In any period, count of EV-1 is not greater than count of EV-2 (the ratio in DB-1 cannot exceed 1) | [CONFIRM: threshold] | Withhold the DB-1 ratio for that period until the counts are reconciled | [CONFIRM: owner] |
| Export freshness | EV-1, EV-2 export feeding DB-1 | The export holds events up to the time the panel claims | [CONFIRM: threshold] | Mark DB-1 stale and tell the panel owner | [CONFIRM: owner] |

The export that feeds DB-1 is not supplied: [CONFIRM: source]. No volume check is written: it would need a volume threshold you have not given, and none is proposed.

Engineering metrics: latency and error rate are named here for the SRE's `SLI-n` and the technical design's §Observability. No panels or thresholds for them are specified in this spec.

## Handoff

To: sde/technical-design-and-breakdown for event tasks, then dat/design-experiment-and-readback if an experiment is planned · Carries: EV-1, EV-2, DB-1 · Open: [CONFIRM: event name]; [CONFIRM: property name]; [CONFIRM: owner]; [CONFIRM: M-2 guardrail, numerator / denominator]; [CONFIRM: dashboard tool and warehouse tables]; [CONFIRM: query]; [CONFIRM: source]; [CONFIRM: T-n from the technical design]; [CONFIRM: PD-n from the privacy review]; [CONFIRM: baseline]; [CONFIRM: target]; [CONFIRM: period]; [CONFIRM: threshold]; [CONFIRM: metrics for G-2, G-3, G-4]; [CONFIRM: review date]; [CONFIRM: name]; [CONFIRM: date]

## Import target

Confluence — the analytics spec page for this initiative.
Also: the Events table pastes into the team's tracking plan, by hand.
