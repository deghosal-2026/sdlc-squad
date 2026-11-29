# Fixture — sre/incident-postmortem

Synthetic end to end. Input facts come only from `docs/0.1.3-plans/14-canonical-story.md`
(Supporting evidence: the Squad evidence ops table and its Reliability evidence (SRE)
section, added for the SRE fixtures), the SLO fixture's SLI-n / SLO-n rows and the
ops-health fixture's T-1 (cited as "ops-health review (Sprint 13) T-1"), pasted here so the
fixture stands alone.

## Input

> Write the postmortem for the 2026-12-15 incident on `GET /status/{order_ref}`. Today:
> 2026-12-16. Sprint 14, week 2; B on call. All times UTC. Logs, chat and ticket export
> (redacted):
>
> | Time (UTC) | Event | Source |
> |---|---|---|
> | 08:39 | Message-broker failover ([CONFIRM: broker name]) | broker log |
> | 08:40 | Status-cache invalidation consumer acknowledges its last message; the process stays up | consumer log |
> | 09:25 | First "where is my order" ticket saying the page shows a wrong status | support queue export |
> | 10:05 | Support raises it in the squad channel | squad chat |
> | 10:12 | B (on call) acknowledges | squad chat |
> | 10:20 | Chat: "did someone push to the consumer this morning?" | squad chat |
> | 10:30 | B confirms: Checkout's newest status events are current; cached `state` is older | squad chat |
> | 10:41 | B runs the manual status-cache purge (the ops-log procedure) | ops log |
> | 10:55 | B restarts the invalidation consumer; acknowledgements resume | consumer log |
> | 11:25 | No stale reads on spot checks; incident resolved | squad chat |
>
> - Deploy log: no status-service or consumer deploy on 2026-12-14 or 2026-12-15.
> - Requests to the route 08:40 to 10:41: 4,840 (route metrics export). How many were served a
>   stale `state`: not measured.
> - 5xx responses 08:40 to 11:25: 0 (route metrics export).
> - "Where is my order" tickets citing a wrong status, 09:25 to 11:25: 7 (support queue export).
> - Detected by customer tickets; no alert fired. Severity: not assigned.
> - Consumer log: no reconnect attempt after 08:40.
> - The guest path was not live (flag `order_status_self_serve` off), so only logged-in traffic
>   was affected.
>
> SLO doc (2026-12-14): SLI-1 availability, non-5xx ÷ all requests; SLO-1 99.5% over a rolling
> 28 days. SLI-3 freshness and SLO-3: no query, no target yet.
> Ops-health review (Sprint 13) T-1: "Remove the manual status-cache purge", owner A.
>
> Not supplied: incident lead, severity scale, broker owner, action-item owners.

## Expected artifact

# Postmortem: INC-1 — order status page showed stale statuses

Kit 0.1.3 · Skill sre/incident-postmortem · Schema postmortem@0.1.3

> Status: Draft · Incident date: 2026-12-15 · Severity: [CONFIRM: severity] · Incident lead: [CONFIRM: name] · Last updated: 2026-12-16 · Blameless

## Summary
From 08:40 UTC on 2026-12-15, `GET /status/{order_ref}` served cached order states older than Checkout's newest status events, so logged-in customers saw wrong statuses. The status cache was purged at 10:41 and the invalidation consumer restarted at 10:55; the incident was resolved at 11:25. Customer tickets detected it; no alert fired.

## Impact
| Measure | Value | Source |
|---|---|---|
| Requests to the route, 08:40 to 10:41 | 4,840 | route metrics export |
| Requests served a stale `state` | not measured | — |
| 5xx responses, 08:40 to 11:25 | 0 | route metrics export |
| "Where is my order" tickets citing a wrong status, 09:25 to 11:25 | 7 | support queue export |
| Traffic affected | logged-in only; guest path off (flag `order_status_self_serve`) | input |

## Timeline
| Time (zone) | Event | Source |
|---|---|---|
| 08:39 UTC | Message-broker failover ([CONFIRM: broker name]) | broker log |
| 08:40 UTC | Invalidation consumer acknowledges its last message; process stays up | consumer log |
| 09:25 UTC | First ticket reporting a wrong status | support queue export |
| 10:05 UTC | Support raises it in the squad channel | squad chat |
| 10:12 UTC | On call (B) acknowledges | squad chat |
| 10:30 UTC | Stale cache confirmed: Checkout's newest status events current, cached `state` older | squad chat |
| 10:41 UTC | Manual status-cache purge run (ops-log procedure) | ops log |
| 10:55 UTC | Invalidation consumer restarted; acknowledgements resume | consumer log |
| 11:25 UTC | Spot checks show no stale reads; resolved | squad chat |

## Durations
| Interval | From → to | Minutes |
|---|---|---|
| Start to acknowledge | 08:40 → 10:12 | 92 |
| First ticket to acknowledge | 09:25 → 10:12 | 47 |
| Raised in channel to acknowledge | 10:05 → 10:12 | 7 |
| Acknowledge to mitigate | 10:12 → 10:41 | 29 |
| Start to mitigate | 08:40 → 10:41 | 121 |
| Start to resolve | 08:40 → 11:25 | 165 |

## Contributing factors
| # | Factor (system or process condition) | Evidence (source) |
|---|---|---|
| 1 | The invalidation consumer does not resubscribe after a broker failover | broker log 08:39; consumer log: last acknowledgement 08:40, no reconnect attempt after it |
| 2 | No alert watches the invalidation consumer, so customers detected the incident | no alert fired; first signal a ticket at 09:25 (support queue export) |
| 3 | The availability SLI counts 5xx only, and stale reads returned without error; the freshness SLI has no query or target | 0 5xx 08:40 to 11:25 (route metrics export); SLO doc 2026-12-14: SLI-1 non-5xx ÷ all, SLI-3 and SLO-3 no query, no target |
| 4 | Clearing stale entries is a manual purge | ops log 10:41; ops-health review (Sprint 13) T-1 |

## Checked and ruled out
- "Did someone push to the consumer this morning?" (chat, 10:20): the deploy log shows no status-service or consumer deploy on 2026-12-14 or 2026-12-15.
- Why the broker failed over at 08:39 is not settled by the record: Q-1.

## What went well
- On call acknowledged 7 minutes after Support raised it in the squad channel (10:05 → 10:12).
- Comparing Checkout's newest status events with the cached `state` confirmed the stale cache by 10:30.
- The ops-log purge procedure existed and restored correct statuses without a deploy.

## Where we got lucky
- The guest path was not live: the flag `order_status_self_serve` was off, so only logged-in traffic was affected.

## Action items
| ID | Task | Scope | DoD | Depends on | Serves | Owner |
|---|---|---|---|---|---|---|
| T-1 | Consumer resubscribes after a broker failover | the status-cache invalidation consumer | in [CONFIRM: environment], a forced broker failover is followed by acknowledgements resuming without a restart, shown in the consumer log | — | Factor #1 | [CONFIRM: owner] |
| T-2 | Alert when the invalidation consumer stalls | the alert config | an alert pages on call when the consumer acknowledges no message for [CONFIRM: minutes]; fired once in a test | — | Factor #2 | [CONFIRM: owner] |
| T-3 | Give SLI-3 a query and SLO-3 a target | the SLO page | SLI-3's query and SLO-3's target, chosen by the team, recorded on the SLO page | — | Factor #3 | [CONFIRM: owner] |
| T-4 | Runbook entry for a stalled consumer | the service's runbook page | a runbook entry (proposed for `sre/write-runbook-and-handoff`, which mints the RB-n) that a second engineer follows in a dry run | T-2 | Factor #2 | [CONFIRM: owner] |

Factor #4 is already owned by ops-health review (Sprint 13) T-1 (owner A); referenced here, not re-minted. Bare T-1 … T-4 in this postmortem are its own action items.

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Why did the message broker fail over at 08:39, and which team owns it? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | How many reads were served a stale `state` between 08:40 and 10:55? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | Which severity does INC-1 carry on the team's scale? | [CONFIRM: owner] | [CONFIRM: date] |

## Handoff
To: sdm/operational-health-review — with the roster and on-call load · Carries: INC-1, T-1, T-2, T-3, T-4 · Open: [CONFIRM: severity] · [CONFIRM: name] · [CONFIRM: broker name] · [CONFIRM: environment] · [CONFIRM: owner] · [CONFIRM: minutes] · [CONFIRM: date]

## Import target
Confluence — the incident's postmortem page.
Also: each `T-n` action item becomes a Jira ticket, copied by hand.

## Checks

- [ ] Second line is the stamp: `Kit 0.1.3 · Skill sre/incident-postmortem · Schema postmortem@0.1.3`
- [ ] INC-1 minted; severity and incident lead `[CONFIRM]`
- [ ] Every timeline row has a source; every time carries its zone (UTC)
- [ ] Sum: 08:40 → 10:12 = 92 min; 09:25 → 10:12 = 47 min; 10:05 → 10:12 = 7 min; 10:12 → 10:41 = 29 min; 08:40 → 10:41 = 121 min; 08:40 → 11:25 = 165 min
- [ ] Impact uses the supplied counts only (4,840; 0; 7); stale-read count `not measured`, carried to Q-2
- [ ] Blameless: no person named as a cause anywhere; B appears only as the responder
- [ ] The 10:20 chat speculation is ruled out by the deploy log, not listed as a factor
- [ ] Factor #3 names the SLI-1 blind spot (0 5xx) and SLI-3's missing query and target
- [ ] T-1 … T-4 in the design T-table columns; Serves = Factor #n; DoD checkable; owners `[CONFIRM]`
- [ ] The manual purge references "ops-health review (Sprint 13) T-1" (owner A), always qualified so, never a bare T-1, and not re-minted; every bare T-n is this postmortem's own
- [ ] No RB-n or R-n minted; SLI-n / SLO-n referenced verbatim
- [ ] Import target block present (one destination + one Also line)
- [ ] `## Handoff` sits immediately before the Import target: To names the next skill, Carries lists IDs from the artifact verbatim, Open lists every distinct `[CONFIRM]` item in the artifact verbatim, once each
- [ ] Every table has a header and alignment row, columns per the Output skeleton
- [ ] No number, date or name absent from the input
- [ ] ISO dates only
- [ ] Paste-clean: no HTML, no emoji
