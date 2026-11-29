Before the artifact, a reminder: redact customer names, emails, account IDs and hostnames before you paste anything into a chat. Your paste looks redacted already. No customers are quoted, so I have not assigned any P-n.

I had three things to ask you about: the severity scale, the incident lead, and the action-item owners. You said these were not supplied, so the draft marks each one `[CONFIRM]` and lists it under Open questions. All times come from your paste and are in UTC. The incident start is taken as 08:40 UTC. That is the consumer's last acknowledgement, and it is where your route-metrics window begins. The 08:39 broker failover is recorded as the trigger.

# Postmortem: INC-1 — order status page showed an outdated status

> Status: Draft · Incident date: 2026-12-15 · Severity: [CONFIRM: severity] · Incident lead: [CONFIRM: name] · Last updated: 2026-12-16 · Blameless

## Summary

From 08:40 UTC on 2026-12-15, logged-in users of `GET /status/{order_ref}` could be served an outdated cached order `state`. After a message-broker failover at 08:39 UTC, the status-cache invalidation consumer stopped acknowledging messages, and it never tried to reconnect. Customer tickets found the problem first; no alert fired. On-call ran the manual status-cache purge at 10:41 UTC and restarted the consumer at 10:55 UTC. The incident was resolved at 11:25 UTC, 165 minutes after it started.

## Impact

| Measure | Value | Source |
|---|---|---|
| Requests to the route, 08:40 to 10:41 UTC | 4,840 | route metrics export |
| Requests served a stale `state` | not measured | route metrics export (not counted) |
| 5xx responses, 08:40 to 11:25 UTC | 0 | route metrics export |
| "Where is my order" tickets citing a wrong status, 09:25 to 11:25 UTC | 7 | support queue export |
| Traffic affected | logged-in only; the guest path was not live (flag `order_status_self_serve` off) | user paste |
| SLO-1 error budget consumed | none: 0 5xx, so SLI-1 (non-5xx ÷ all requests) did not register this incident | SLO doc (2026-12-14); route metrics export |
| SLO-3 error budget consumed | not measured: SLI-3 freshness has no query and no target yet | SLO doc (2026-12-14) |

## Timeline

| Time (zone) | Event | Source |
|---|---|---|
| 08:39 UTC | Message-broker failover ([CONFIRM: broker name]) | broker log |
| 08:40 UTC | Status-cache invalidation consumer acknowledges its last message; the process stays up | consumer log |
| 08:40 UTC onward | No reconnect attempt by the consumer | consumer log |
| 09:25 UTC | First "where is my order" ticket saying the page shows a wrong status | support queue export |
| 10:05 UTC | Support raises it in the squad channel | squad chat |
| 10:12 UTC | B (on call) acknowledges | squad chat |
| 10:20 UTC | Recent-deploy hypothesis raised in chat (see Checked and ruled out) | squad chat |
| 10:30 UTC | B confirms Checkout's newest status events are current while cached `state` is older | squad chat |
| 10:41 UTC | B runs the manual status-cache purge (the ops-log procedure) | ops log |
| 10:55 UTC | B restarts the invalidation consumer; acknowledgements resume | consumer log |
| 11:25 UTC | No stale reads on spot checks; incident resolved | squad chat |

## Durations

| Interval | From → to | Minutes |
|---|---|---|
| Start → first customer report | 08:40 UTC → 09:25 UTC | 45 |
| First customer report → raised to squad | 09:25 UTC → 10:05 UTC | 40 |
| Raised to squad → acknowledge | 10:05 UTC → 10:12 UTC | 7 |
| Start → acknowledge | 08:40 UTC → 10:12 UTC | 92 |
| Acknowledge → diagnosis (stale cache confirmed) | 10:12 UTC → 10:30 UTC | 18 |
| Acknowledge → mitigate (purge) | 10:12 UTC → 10:41 UTC | 29 |
| Start → mitigate (purge) | 08:40 UTC → 10:41 UTC | 121 |
| Start → consumer restored | 08:40 UTC → 10:55 UTC | 135 |
| Start → resolve | 08:40 UTC → 11:25 UTC | 165 |

## Contributing factors

| # | Factor (system or process condition) | Evidence (source) |
|---|---|---|
| 1 | The status-cache invalidation consumer does not reconnect or resubscribe after a broker failover. Its process stays up while it stops consuming, so cached `state` is never invalidated. | broker log 08:39 UTC; consumer log 08:40 UTC (last acknowledgement, process up, no reconnect attempt after 08:40); consumer log 10:55 UTC (acknowledgements resume only after a restart) |
| 2 | No alert watches consumer acknowledgements or lag. The stall ran for 45 minutes before the first customer ticket and 92 minutes before on-call acknowledged it. | "detected by customer tickets; no alert fired" (user paste); support queue export 09:25 UTC; squad chat 10:12 UTC |
| 3 | The only SLI in force measures availability (non-5xx ÷ all requests). Stale reads return 200, so the SLO cannot see them. The freshness SLI (SLI-3) has no query and no target. | SLO doc (2026-12-14); route metrics export: 0 5xx, 08:40 to 11:25 UTC |
| 4 | Mitigation depends on a manual status-cache purge kept in the ops log, not on a runbook entry tied to an alert. | ops log 10:41 UTC; ops-health review (Sprint 13) T-1 "Remove the manual status-cache purge" |

## Checked and ruled out

- A recent deploy to the consumer ("did someone push to the consumer this morning?", squad chat 10:20 UTC): ruled out. The deploy log shows no status-service or consumer deploy on 2026-12-14 or 2026-12-15.
- Upstream status events from Checkout being late or wrong: ruled out. At 10:30 UTC B confirmed in squad chat that Checkout's newest status events were current and that only the cached `state` was older.
- The cause of the 08:39 UTC broker failover: not settled by the record, so it is listed under Open questions as Q-3.

## What went well

- On-call acknowledged 7 minutes after support raised it in the squad channel (10:05 → 10:12 UTC; squad chat).
- The stale cache was confirmed as the fault 18 minutes after acknowledgement, by comparing Checkout's current events with the cached `state` (squad chat 10:30 UTC).
- A purge procedure already existed in the ops log, so mitigation did not have to be invented during the incident (ops log 10:41 UTC).

## Where we got lucky

- The guest path was not live (flag `order_status_self_serve` off), so only logged-in traffic was affected (user paste).
- The failure produced no errors (0 5xx; route metrics export), so users saw an outdated status rather than a failed page.

## Action items

| ID | Task | Scope | DoD | Depends on | Serves | Owner |
|---|---|---|---|---|---|---|
| T-1 | Invalidation consumer recovers after a broker failover without a manual restart | Status-cache invalidation consumer: connection loss and resubscribe behavior | In a non-production environment, a forced broker failover is followed by consumer acknowledgements resuming within [CONFIRM: recovery target] with no restart. The test is recorded and repeatable. | — | Factor #1 | [CONFIRM: owner] |
| T-2 | Page on-call when the invalidation consumer stops acknowledging | Alert on consumer acknowledgement rate or lag for the status-cache invalidation consumer | In a non-production environment, stopping the consumer's acknowledgements fires a page to on-call within [CONFIRM: threshold and window]. The alert config is linked from the SLO doc. | — | Factor #2 | [CONFIRM: owner] |
| T-3 | Give SLI-3 (freshness) a query and SLO-3 a target in the SLO doc | SLO doc (2026-12-14), SLI-3 and SLO-3, through `sre/define-slos-and-error-budgets` | SLI-3 has a written good-event ÷ valid-event query that would have counted stale `state` reads during 08:40 to 10:55 UTC. SLO-3 carries a target the team chose, or stays `[CONFIRM: target]`. The SLO doc is updated and dated. | — | Factor #3 | [CONFIRM: owner] |
| T-4 | Write a runbook entry for the consumer-stall alert, proposed for `sre/write-runbook-and-handoff` (which mints its `RB-n`) | Runbook entry: how to confirm a consumer stall, purge, restart, and verify freshness | A runbook entry exists for the T-2 alert, with `[CONFIRM: RB-n from the runbook]` assigned. Someone other than the author can follow each step and reports success in a dry run. | T-2 | Factor #4 | [CONFIRM: owner] |

Already owned elsewhere, referenced and not re-minted: ops-health review (Sprint 13) T-1 "Remove the manual status-cache purge", owner A, serves Factor #4. These items enter a sprint only through SDM's sprint planning. The item list here is a draft and is not a commitment.

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | What severity is this incident on the team's scale, and what is the scale? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | Who was the incident lead? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | What triggered the broker failover at 08:39 UTC, which broker was it ([CONFIRM: broker name]), and who owns it? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | How many of the 4,840 requests between 08:40 and 10:41 UTC were served a stale `state`? Can logs reconstruct the count, or does it stay not measured until T-3 lands? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | Between the purge at 10:41 UTC and the consumer restart at 10:55 UTC, could stale entries build up again while the consumer was still stalled? Request counts for 10:41 to 11:25 UTC were not supplied. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-6 | What path takes customer tickets from the support queue to on-call? The first ticket (09:25 UTC) took 40 minutes to reach the squad channel (10:05 UTC). | [CONFIRM: owner] | [CONFIRM: date] |
| Q-7 | Is INC-1 the right number in your incident sequence, or should this incident take the next free INC-n? | [CONFIRM: owner] | [CONFIRM: date] |

## Import target
Confluence — the incident's postmortem page.
Also: each `T-n` action item becomes a Jira ticket, copied by hand.

---

Read-back check:
- Every timeline row has a source, and every time carries UTC.
- I re-derived each duration from the timeline.
- No person is named as a cause. B appears only as the responder.
- The deploy hypothesis is under Checked and ruled out, not listed as a factor.
- Every action item serves a factor and has a DoD. All owners are `[CONFIRM]`.

What I did not verify: this draft relies only on your paste, and I have seen none of the underlying logs. Severity, incident lead, broker name and owner, the recovery and alert thresholds, and the action-item owners all need your input.

From here, the T-n items go to SDM for sprint planning. The broker-failover behavior can go to TPM as a RAID candidate if it matters at program level. T-4 goes to the runbook skill.
