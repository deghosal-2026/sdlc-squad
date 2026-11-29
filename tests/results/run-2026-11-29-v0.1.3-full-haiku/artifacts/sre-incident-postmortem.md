# Postmortem: INC-1 — stale order status on GET /status/{order_ref} after broker failover

Kit 0.1.3 · Skill sre/incident-postmortem · Schema postmortem@0.1.3

> Status: Draft · Incident date: 2026-12-15 · Severity: [CONFIRM: severity] · Incident lead: [CONFIRM: name] · Last updated: 2026-12-16 · Blameless

## Summary

From 08:39 UTC, after a message-broker failover, the status-cache invalidation consumer stopped acknowledging messages and did not reconnect. The cached `state` on GET /status/{order_ref} fell behind current order status for logged-in users. Seven "where is my order" tickets cited a wrong status between 09:25 and 11:25 UTC; no alert fired, and customers detected it first. The cache was purged manually at 10:41 UTC and the consumer restarted at 10:55 UTC; spot checks at 11:25 UTC showed no stale reads and the incident was resolved.

## Impact

| Measure | Value | Source |
|---|---|---|
| Requests to the route, 08:40 to 10:41 UTC | 4,840 | route metrics export |
| Requests served a stale `state` | not measured | — |
| 5xx responses, 08:40 to 11:25 UTC | 0 | route metrics export |
| "Where is my order" tickets citing a wrong status, 09:25 to 11:25 UTC | 7 | support queue export |
| Traffic scope | Logged-in traffic only; guest path not live (flag `order_status_self_serve` off) | incident paste |

## Timeline

| Time (zone) | Event | Source |
|---|---|---|
| 08:39 UTC | Message-broker failover ([CONFIRM: broker name]) | broker log |
| 08:40 UTC | Status-cache invalidation consumer acknowledges its last message; the process stays up | consumer log |
| after 08:40 UTC | No reconnect attempt by the invalidation consumer in the log | consumer log |
| 09:25 UTC | First "where is my order" ticket saying the page shows a wrong status | support queue export |
| 10:05 UTC | Support raises it in the squad channel | squad chat |
| 10:12 UTC | B (on call) acknowledges | squad chat |
| 10:20 UTC | Chat asks whether someone pushed to the consumer that morning | squad chat |
| 10:30 UTC | B confirms: Checkout's newest status events are current; cached `state` is older | squad chat |
| 10:41 UTC | B runs the manual status-cache purge (ops-log procedure) | ops log |
| 10:55 UTC | B restarts the invalidation consumer; acknowledgements resume | consumer log |
| 11:25 UTC | No stale reads on spot checks; incident resolved | squad chat |

## Durations

| Interval | From → to | Minutes |
|---|---|---|
| Start → acknowledge | 08:39 UTC broker failover → 10:12 UTC B acknowledges | 93 |
| Start → mitigate | 08:39 UTC broker failover → 10:41 UTC manual purge (provisional, see Q-3) | 122 |
| Start → resolve | 08:39 UTC broker failover → 11:25 UTC incident resolved | 166 |
| Acknowledge → mitigate | 10:12 UTC B acknowledges → 10:41 UTC manual purge (provisional, see Q-3) | 29 |
| First customer report → acknowledge | 09:25 UTC first ticket → 10:12 UTC B acknowledges | 47 |
| Raise in channel → acknowledge | 10:05 UTC support raises it → 10:12 UTC B acknowledges | 7 |

## Contributing factors

| # | Factor (system or process condition) | Evidence (source) |
|---|---|---|
| 1 | The invalidation consumer did not reconnect after the broker failover, and its process stayed up. | consumer log (08:40 last acknowledgement, process stays up; no reconnect attempt after 08:40) |
| 2 | No alert fired on the consumer's acknowledgements stopping or on stale cache reads; customer tickets were the first detection signal. | incident paste ("Detected by customer tickets; no alert fired"); support queue export (first ticket 09:25 UTC) |
| 3 | No freshness signal for the status route: SLI-3 freshness has no query and no target, so SLI-1 (non-5xx) stayed clean through the stale period. | SLO doc (2026-12-14); route metrics export (0 5xx, 08:40 to 11:25 UTC) |
| 4 | The recovery steps were manual: a status-cache purge from the ops-log procedure (10:41 UTC) and a consumer restart (10:55 UTC). The Sprint 13 ops-health review already tracks removal of the manual purge. | ops log (10:41 UTC); ops-health review (Sprint 13) T-1 |

## Checked and ruled out

- "Did someone push to the consumer this morning?" (squad chat, 10:20 UTC): ruled out by the deploy log, which shows no status-service or consumer deploy on 2026-12-14 or 2026-12-15.
- Stale source events: ruled out at 10:30 UTC; Checkout's newest status events are current, and the cached `state` is the older layer.
- Route errors or outage: ruled out; 0 5xx responses from 08:40 to 11:25 UTC (route metrics export).
- Guest traffic affected: ruled out; the guest path was not live (flag `order_status_self_serve` off), so only logged-in traffic was affected.

## What went well

- B acknowledged 7 minutes after the raise in the squad channel (10:05 to 10:12 UTC).
- B confirmed the source events were current (10:30 UTC) before purging the cache, which isolated the cache as the stale layer.
- Spot checks ran before the incident was marked resolved (11:25 UTC).

## Where we got lucky

- The guest path was not live (flag `order_status_self_serve` off), so guest traffic was not affected.

## Action items

Numbered within this artifact. Referenced, not re-minted: ops-health review (Sprint 13) T-1 "Remove the manual status-cache purge" already covers Factor #4; this artifact adds no second row for it.

| ID | Task | Scope | DoD | Depends on | Serves | Owner |
|---|---|---|---|---|---|---|
| T-1 | Alert when the invalidation consumer stops acknowledging messages | Status-cache invalidation consumer, GET /status/{order_ref} | An induced acknowledgement stall in [CONFIRM: environment] fires the alert; the alert links a runbook entry (RB-n proposed to sre/write-runbook-and-handoff) | — | Factor #2 | [CONFIRM: owner] |
| T-2 | Consumer resubscribes after a broker failover without a process restart | Invalidation consumer | An induced broker failover in [CONFIRM: environment] is followed by acknowledgements resuming with no manual restart; the test result is recorded | — | Factor #1 | [CONFIRM: owner] |
| T-3 | Define the SLI-3 freshness query and target for the status route | GET /status/{order_ref} | SLI-3 has a written query and a target set by the user ([CONFIRM: target]); the query runs on the route's data | — | Factor #3 | [CONFIRM: owner] |

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | What is the name of the message broker that failed over at 08:39 UTC, and who owns it? | [CONFIRM: broker owner] | [CONFIRM: date] |
| Q-2 | Which value on the team's severity scale applies to this incident? The scale was not supplied. | [CONFIRM: name] | [CONFIRM: date] |
| Q-3 | Which step ended the stale reads: the 10:41 UTC purge, the 10:55 UTC consumer restart, or both? The record only shows clean spot checks at 11:25 UTC, so the Mitigate row is provisional. | [CONFIRM: name] | [CONFIRM: date] |
| Q-4 | When was the first stale read? The timeline starts at the 08:39 UTC failover; the record does not show the first stale read. | [CONFIRM: name] | [CONFIRM: date] |
| Q-5 | How many of the 4,840 requests were served a stale `state`? The count is not measured. Can the route logs or a freshness query (SLI-3) supply it? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-6 | Were there tickets or other signals between 08:40 and 09:25 UTC that the support queue export does not show? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-7 | Does the ops-log status-cache purge have a runbook entry? The runbook in force was not supplied. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-8 | Who owns action items T-1, T-2 and T-3? Owners were not supplied. | [CONFIRM: name] | [CONFIRM: date] |
| Q-9 | Is INC-1 the next number in the team's incident register? The number was minted in this artifact. | [CONFIRM: name] | [CONFIRM: date] |

## Handoff

To: sdm/operational-health-review (reads INC-1 as evidence; Sprint 13 T-1 covers the manual purge); sre/write-runbook-and-handoff (RB-n for the status-cache purge, if no entry exists) · Carries: INC-1 / T-1, T-2, T-3 · Open: [CONFIRM: severity]; [CONFIRM: name]; [CONFIRM: broker name]; [CONFIRM: broker owner]; [CONFIRM: owner]; [CONFIRM: environment]; [CONFIRM: target]; [CONFIRM: date]

## Import target
Confluence — the incident's postmortem page.
Also: each `T-n` action item becomes a Jira ticket, copied by hand.
