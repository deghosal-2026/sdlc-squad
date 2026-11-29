# Postmortem: INC-1 — order-status page showed an out-of-date status

> Status: Draft · Incident date: 2026-12-15 · Severity: [CONFIRM: severity] · Incident lead: [CONFIRM: name] · Last updated: 2026-12-16 · Blameless

## Summary

On 2026-12-15 from 08:40 to 11:25 UTC, logged-in customers using `GET /status/{order_ref}` could be shown an out-of-date order `state`. After a message-broker failover at 08:39 UTC, the status-cache invalidation consumer stopped acknowledging messages while its process stayed up, so cached status was no longer refreshed. No alert fired; customer tickets detected it. On-call mitigated with the manual status-cache purge at 10:41 UTC and a consumer restart at 10:55 UTC, and declared it resolved at 11:25 UTC.

## Impact

| Measure | Value | Source |
|---|---|---|
| Requests to the route, 08:40 to 10:41 UTC | 4,840 | route metrics export |
| Requests served a stale `state` | not measured | route metrics export (no count supplied); see Q-3 |
| 5xx responses, 08:40 to 11:25 UTC | 0 | route metrics export |
| SLO-1 error budget consumed by this incident | 0 (SLI-1 counts 5xx only; 0 5xx in the window) | SLO doc (2026-12-14); route metrics export |
| SLI-3 freshness during the incident | not measured (SLI-3 has no query yet) | SLO doc (2026-12-14) |
| "Where is my order" tickets citing a wrong status, 09:25 to 11:25 UTC | 7 | support queue export |
| Customers affected | not measured | none supplied; see Q-3 |
| Traffic affected | logged-in traffic only; guest path not live (flag `order_status_self_serve` off) | user's facts |

## Timeline

| Time (zone) | Event | Source |
|---|---|---|
| 08:39 UTC | Message-broker failover ([CONFIRM: broker name]) | broker log |
| 08:40 UTC | Status-cache invalidation consumer acknowledges its last message; the process stays up | consumer log |
| 09:25 UTC | First "where is my order" ticket saying the page shows a wrong status | support queue export |
| 10:05 UTC | Support raises it in the squad channel | squad chat |
| 10:12 UTC | B (on call) acknowledges | squad chat |
| 10:20 UTC | Chat: "did someone push to the consumer this morning?" | squad chat |
| 10:30 UTC | B confirms: Checkout's newest status events are current; cached `state` is older | squad chat |
| 10:41 UTC | B runs the manual status-cache purge (the ops-log procedure) | ops log |
| 10:55 UTC | B restarts the invalidation consumer; acknowledgements resume | consumer log |
| 11:25 UTC | No stale reads on spot checks; incident resolved | squad chat |

## Durations

Start is taken as 08:40 UTC, the consumer's last acknowledgement (the impact window in the route metrics export also starts at 08:40).

| Interval | From → to | Minutes |
|---|---|---|
| Broker failover → consumer's last acknowledgement | 08:39 → 08:40 UTC | 1 |
| Start → first customer ticket | 08:40 → 09:25 UTC | 45 |
| First customer ticket → raised in squad channel | 09:25 → 10:05 UTC | 40 |
| First customer ticket → acknowledge | 09:25 → 10:12 UTC | 47 |
| Raised in squad channel → acknowledge | 10:05 → 10:12 UTC | 7 |
| Start → acknowledge | 08:40 → 10:12 UTC | 92 |
| Start → mitigate (manual purge) | 08:40 → 10:41 UTC | 121 |
| Start → consumer restarted, acknowledgements resume | 08:40 → 10:55 UTC | 135 |
| Start → resolve | 08:40 → 11:25 UTC | 165 |
| Acknowledge → mitigate (manual purge) | 10:12 → 10:41 UTC | 29 |
| Acknowledge → consumer restarted | 10:12 → 10:55 UTC | 43 |

## Contributing factors

| # | Factor (system or process condition) | Evidence (source) |
|---|---|---|
| 1 | The invalidation consumer does not reconnect or resubscribe after a broker failover; it stopped acknowledging while its process stayed up, so it looked alive | consumer log: last acknowledgement 08:40 UTC, no reconnect attempt after 08:40; acknowledgements resumed only after restart at 10:55 UTC |
| 2 | No alert covers the consumer stopping acknowledgements; the incident was detected by customers 45 minutes after start | user's facts: "Detected by customer tickets; no alert fired"; support queue export 09:25 UTC |
| 3 | No freshness signal: stale reads are invisible to SLI-1 (non-5xx ÷ all requests), and SLI-3 freshness has no query and SLO-3 no target | SLO doc (2026-12-14); route metrics export: 0 5xx, 08:40 to 11:25 UTC |
| 4 | Mitigation depends on a manual step: the status-cache purge from the ops-log procedure | ops log 10:41 UTC; ops-health review (Sprint 13) T-1 "Remove the manual status-cache purge" |

## Checked and ruled out

- 10:20 UTC, "did someone push to the consumer this morning?": ruled out. The deploy log shows no status-service or consumer deploy on 2026-12-14 or 2026-12-15.
- 10:30 UTC, whether the source status from Checkout was wrong: ruled out. B confirmed Checkout's newest status events were current and the cached `state` was older (squad chat).

## What went well

- On-call acknowledged 7 minutes after support raised it in the squad channel (10:05 → 10:12 UTC).
- The 10:30 UTC check separated a stale cache from bad source data 18 minutes after acknowledgement.
- The deploy log settled the "push" question from the record.

## Where we got lucky

- The guest path was not live (flag `order_status_self_serve` off), so only logged-in traffic was affected.

## Action items

| ID | Task | Scope | DoD | Depends on | Serves | Owner |
|---|---|---|---|---|---|---|
| T-1 | Alert when the status-cache invalidation consumer stops acknowledging messages | Paging alert on consumer acknowledgements; threshold and paging policy from the team | In [CONFIRM: environment], with consumer acknowledgements stopped for [CONFIRM: threshold], the alert pages the on-call; the alert config is linked on this page | — | Factor #2 | [CONFIRM: owner] |
| T-2 | Make the invalidation consumer reconnect and resubscribe after a broker failover | Status-cache invalidation consumer; how it is built is SDE's | In [CONFIRM: environment], after a broker failover, the consumer log shows a reconnect and acknowledgements resume without a manual restart | [CONFIRM: broker owner to run a failover test] | Factor #1 | [CONFIRM: owner] |
| T-3 | Give SLI-3 freshness a query and SLO-3 a target in the SLO doc (2026-12-14), through `sre/define-slos-and-error-budgets` | SLO doc, SLI-3 and SLO-3 only; target is the team's | SLI-3 has a query that returns a value for the route, and SLO-3 has a target set by the team, both recorded in the SLO doc | — | Factor #3 | [CONFIRM: owner] |
| T-4 | Hand the T-1 alert to `sre/write-runbook-and-handoff` for a runbook entry (RB-n minted there) | Runbook entry for the T-1 alert: where to look, what "bad" looks like, mitigation steps | The runbook has an entry for the T-1 alert that someone other than its author can execute; this page links it | T-1 | Factor #2 | [CONFIRM: owner] |

Factor #4 is already owned by the ops-health review (Sprint 13) T-1, "Remove the manual status-cache purge", owner A. It is referenced there, not re-minted here.

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Which severity applies, on which scale? The team's severity scale was not supplied and no severity was assigned. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | Who was the incident lead? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | Can any record count how many of the 4,840 requests (and how many customers) were served a stale `state`? If not, should counting it be an action item alongside T-3? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | What happened between the first ticket at 09:25 UTC and support raising it in the squad channel at 10:05 UTC, and what escalation path does support follow? The record does not say. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | Were stale reads served between the purge at 10:41 UTC and the consumer restart at 10:55 UTC? The request count stops at 10:41, and the record does not show whether the purged cache refilled from stale state. This decides whether 10:41 or 10:55 is the mitigation time. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-6 | Which broker failed over, and who owns it? Needed for T-2's failover test. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-7 | Was there a runbook entry in force for stale status, or only the ops-log purge procedure? No runbook was supplied. | [CONFIRM: owner] | [CONFIRM: date] |

## Import target
Confluence — the incident's postmortem page.
Also: each `T-n` action item becomes a Jira ticket, copied by hand.
