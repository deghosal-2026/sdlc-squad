# Runbook — GET /status/{order_ref}

> Mode: runbook · Status: Draft · Owner: [CONFIRM: name] · Last updated: 2026-12-17 · On-call: A in week 1, B in week 2 of Sprint 14 (2026-12-07 to 2026-12-18) · Paging: [CONFIRM: paging tool]

## Alerts covered
| ID | Alert | Fires when | Relates to | Pages |
|---|---|---|---|---|
| RB-1 | `status-route-5xx` | 5xx share of `GET /status/{order_ref}` above 2% over 10 minutes | SLO-1 (SLI-1 availability); FM-5 (detection: route error rate) | on call |
| RB-2 | `status-cache-consumer-stalled` | the status-cache invalidation consumer acknowledges no message for 15 minutes | INC-1; SLI-3 freshness (SLO-3 has no target yet); [CONFIRM: FM-3?] | on call |

## RB-1 — status-route-5xx

### Meaning
More than 2% of `GET /status/{order_ref}` requests are returning 5xx over 10 minutes (alert config, 2026-12-17). Users asking for their order status are getting errors. Each 5xx counts against SLI-1 (non-5xx ÷ all requests) and consumes SLO-1's error budget (99.5% over a rolling 28 days). FM-5 (migration 0431 fails or applies partially) names route error rate as one of its detection signals.

### Diagnosis
| Step | Check | Where | Bad looks like |
|---|---|---|---|
| 1 | 5xx share of `GET /status/{order_ref}` and when it crossed the threshold | [CONFIRM: link to route dashboard] | above 2% over 10 minutes (alert config) |
| 2 | Migration 0431 status (FM-5) | [CONFIRM: link to migration log] | migration 0431 failed or applied partially (FM-5); exact log text [CONFIRM] |
| 3 | Errors behind the failing requests | [CONFIRM: link to route logs] | [CONFIRM: what bad looks like in the route logs] |

### Mitigation
Rollback steps copied verbatim from the design's §Rollback, in its order.

| Step | Action | Who can run it | Reversible? |
|---|---|---|---|
| 1 | Flag `order_status_self_serve` off. | [CONFIRM: who can run it; deploy-rollback approver] | [CONFIRM: reversible?] |
| 2 | Reverse migration 0431. | [CONFIRM: who can run it; deploy-rollback approver] | [CONFIRM: reversible?] |
| 3 | Purge the status cache (`[CONFIRM: cache name]`). | [CONFIRM: who can run it] | [CONFIRM: reversible?] |

It does **not** undo: status emails already sent.

Commands for each step: [CONFIRM: command].

### Escalation
| If | Escalate to | Channel |
|---|---|---|
| The cause is in the route or migration 0431 (the squad) | Morgan Diaz | [CONFIRM: channel] |
| The cause is in Checkout events | Dana Ruiz | [CONFIRM: channel] |
| Rollback (Mitigation steps 1-2) needs approval | [CONFIRM: deploy-rollback approver] | [CONFIRM: channel] |

### Verify
- `status-route-5xx` clears: 5xx share of `GET /status/{order_ref}` no longer above 2% over 10 minutes (alert config). Watched for [CONFIRM: how long to watch after mitigation].
- If Mitigation step 2 ran: migration log shows 0431 reversed [CONFIRM: link to migration log].

## RB-2 — status-cache-consumer-stalled

### Meaning
The status-cache invalidation consumer has acknowledged no message for 15 minutes (alert config, 2026-12-17). Cached order status is no longer being invalidated, so users can be shown an out-of-date `state`. In INC-1 (2026-12-15) this happened after a message-broker failover and the route returned no 5xx, so RB-1 does not fire for this failure and SLI-1 does not show it. It bears on SLI-3 freshness; SLO-3 has no target yet.

### Diagnosis
| Step | Check | Where | Bad looks like |
|---|---|---|---|
| 1 | Invalidation consumer acknowledgements | [CONFIRM: link to consumer dashboard or logs] | no message acknowledged for 15 minutes (alert config) |
| 2 | Whether a message-broker failover happened around the stall (the INC-1 trigger) | [CONFIRM: link to broker status or logs] | a failover close to when acknowledgements stopped |
| 3 | Checkout's newest status events compared with the cached `state` (how INC-1 was diagnosed) | [CONFIRM: link to Checkout status events]; [CONFIRM: link to status cache] | cached `state` differs from Checkout's newest status event |
| 4 | Age of the newest status event per order (FM-3 detection), to tell late DEP-1 events from a stalled consumer | [CONFIRM: link] | [CONFIRM: age threshold] |

### Mitigation
Steps as INC-1 records them (manual purge from the ops-log procedure, then consumer restart).

| Step | Action | Who can run it | Reversible? |
|---|---|---|---|
| 1 | Purge the status cache (`[CONFIRM: cache name]`) by the manual ops-log procedure ([CONFIRM: link to ops-log procedure]) | [CONFIRM: who can run it] | [CONFIRM: reversible?] |
| 2 | Restart the invalidation consumer: [CONFIRM: command] | [CONFIRM: who can run it] | [CONFIRM: reversible?] |

### Escalation
| If | Escalate to | Channel |
|---|---|---|
| Checkout's newest status events are missing or late (FM-3, DEP-1) | Dana Ruiz | [CONFIRM: channel] |
| A message-broker failover or broker fault is involved | [CONFIRM: name; broker's owning team] | [CONFIRM: channel] |
| The consumer does not resume acknowledging after restart | Morgan Diaz | [CONFIRM: channel] |

### Verify
- The invalidation consumer is acknowledging messages again and `status-cache-consumer-stalled` clears.
- Cached `state` matches Checkout's newest status events for the orders checked in Diagnosis step 3.
- Watched for [CONFIRM: how long to watch after mitigation].

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Who owns this runbook? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | Which paging tool do both alerts page through? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | What are the full names of on-call A and B, and who is on call after Sprint 14 ends on 2026-12-18? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | What is the command to restart the invalidation consumer (RB-2 Mitigation step 2)? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | What are the links for the route dashboard, route logs, migration log, consumer dashboard, broker status, Checkout status events, status cache and the ops-log purge procedure? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-6 | What is the status cache name (design §Rollback step 3 and RB-2 Mitigation step 1)? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-7 | Which channel is used for each escalation row? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-8 | Which team owns the message broker, and who is its escalation contact? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-9 | Who approves a deploy rollback, who can run each mitigation step, and is each step reversible? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-10 | How long is each alert watched after mitigation before the incident is closed? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-11 | In RB-1, should on call run all three §Rollback steps, or step 1 first and the rest only if 5xx persists? The design lists them as one sequence. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-12 | Does `status-cache-consumer-stalled` relate to FM-3, or only to INC-1 and SLI-3? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-13 | Proposal: no paging alert covers stale status. INC-1 returned no 5xx, and FM-3's detection signal (age of the newest status event per order) and SLI-3 freshness have no alert. Should an alert and an SLO-3 target be set (alert config and `sre/define-slos-and-error-budgets`), then given an RB-n entry here? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-14 | Is the RB-2 order right (purge, then restart, as INC-1 records it)? If the consumer is still stalled, a purge first can leave the cache stale again. | [CONFIRM: owner] | [CONFIRM: date] |

## Import target
Confluence — the service's runbook page.
