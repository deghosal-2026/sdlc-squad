# Runbook — GET /status/{order_ref}

Kit 0.1.3 · Skill sre/write-runbook-and-handoff · Schema runbook@0.1.3

> Mode: runbook · Squad: Order-Status · Status: Draft · Owner: [CONFIRM: owner] · Last updated: 2026-12-17 · On-call: week 1 [CONFIRM: name] (A), week 2 [CONFIRM: name] (B), Sprint 14, 2026-12-07 to 2026-12-18 · Paging: [CONFIRM: paging tool]

## Alerts covered
| ID | Alert | Fires when | Relates to | Pages |
|---|---|---|---|---|
| RB-1 | `status-route-5xx` | 5xx share of `GET /status/{order_ref}` above 2% over 10 minutes | SLO-1 (SLI-1 availability) | on call |
| RB-2 | `status-cache-consumer-stalled` | the status-cache invalidation consumer acknowledges no message for 15 minutes | INC-1; SLI-3 freshness (SLO-3: [CONFIRM: target]) | on call |

## RB-1 — status-route-5xx

### Meaning
A rising share of `GET /status/{order_ref}` requests fail with 5xx, so some customers cannot read their order status. This alert guards SLO-1: SLI-1 availability (non-5xx ÷ all requests) at or above 99.5% over a rolling 28 days.

### Diagnosis
| Step | Check | Where | Bad looks like |
|---|---|---|---|
| 1 | Confirm the 5xx share and when it started | [CONFIRM: link] | 5xx share above 2% over 10 minutes |
| 2 | Check the migration 0431 log for failure or partial apply (FM-5) | migration log [CONFIRM: link] | Migration failed, or applied partially |
| 3 | Check whether flag `order_status_self_serve` changed recently | [CONFIRM: link] | Flag changed around the time the errors began |
| 4 | Check whether `status-cache-consumer-stalled` (RB-2) is also firing | [CONFIRM: link] | RB-2 firing; see RB-2 |

### Mitigation
Steps are copied in order from the design's §Rollback. Restore users first.

| Step | Action | Who can run it | Reversible? |
|---|---|---|---|
| 1 | Flag `order_status_self_serve` off. | [CONFIRM: name] | [CONFIRM: reversible?] |
| 2 | Reverse migration 0431. | [CONFIRM: name] | [CONFIRM: reversible?] |
| 3 | Purge the status cache (`[CONFIRM: cache name]`). | [CONFIRM: name] | [CONFIRM: reversible?] |

Rollback does not undo status emails already sent.

### Escalation
| If | Escalate to | Channel |
|---|---|---|
| [CONFIRM: condition] (status events missing or late, FM-3 / DEP-1) | Dana Ruiz (Checkout events) | [CONFIRM: channel] |
| [CONFIRM: condition] | Morgan Diaz (Order-Status squad) | [CONFIRM: channel] |

### Verify
- The 5xx share falls back below the 2% fire condition.
- Held for [CONFIRM: watch duration].

## RB-2 — status-cache-consumer-stalled

### Meaning
The status-cache invalidation consumer has acknowledged no message for 15 minutes. The cache can then serve a `state` older than the newest status event for an order. In INC-1 the route returned no 5xx, so RB-1 did not fire; this alert is the signal for that failure. It guards SLI-3 freshness. SLO-3 has no target yet: [CONFIRM: target].

### Diagnosis
| Step | Check | Where | Bad looks like |
|---|---|---|---|
| 1 | Confirm the consumer has acknowledged no message for 15 minutes | [CONFIRM: link] | No acknowledgement for 15 minutes or more |
| 2 | Compare the newest status event per order with the cached `state` (the INC-1 method) | status events and cache [CONFIRM: link] | Cached `state` older than the newest event |
| 3 | Check the message broker for a failover (INC-1 cause) | [CONFIRM: link] | A failover after which the consumer stopped acknowledging |

### Mitigation
The input names both steps without a sequence, so the step numbers are not set.

| Step | Action | Who can run it | Reversible? |
|---|---|---|---|
| [CONFIRM: order] | Purge the status cache manually, per the ops-log procedure ([CONFIRM: link]) | [CONFIRM: name] | [CONFIRM: reversible?] |
| [CONFIRM: order] | Restart the invalidation consumer with `[CONFIRM: consumer restart command]` | [CONFIRM: name] | [CONFIRM: reversible?] |

Rollback for these steps: [CONFIRM: rollback].

### Escalation
| If | Escalate to | Channel |
|---|---|---|
| [CONFIRM: condition] (broker failover involved) | [CONFIRM: name] at [CONFIRM: team] (broker owner) | [CONFIRM: channel] |
| [CONFIRM: condition] (status events missing or late) | Dana Ruiz (Checkout events) | [CONFIRM: channel] |
| [CONFIRM: condition] (mitigation does not hold) | Morgan Diaz (Order-Status squad) | [CONFIRM: channel] |

### Verify
- The consumer acknowledges messages again.
- The cached `state` matches the newest status event for the orders checked in step 2.
- Held for [CONFIRM: watch duration].

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Who owns this runbook? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | Which paging tool pages the on-call? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | Who is on call in week 1 (A) and week 2 (B) of Sprint 14? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | What is the consumer restart command? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | What is the status-cache name? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-6 | Which dashboard, log and migration-log links apply to each diagnosis step, and where is the ops-log purge procedure? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-7 | Which channels do the escalations use? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-8 | Which team owns the message broker, and who is its contact? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-9 | Who approves a deploy rollback? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-10 | How long should recovery be watched after mitigation? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-11 | Are the mitigation steps reversible, and what rolls back the cache purge and the consumer restart? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-12 | What is the SLO-3 freshness target? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-13 | FM-3 detection (age of the newest status event per order) has no alert in the config. Is one planned? (proposal) | [CONFIRM: owner] | [CONFIRM: date] |

## Handoff
To: sde/deploy-plan-and-release · tpm/release-readiness-check · Carries: RB-1, RB-2, INC-1, FM-3, FM-5 · Open: [CONFIRM: cache name], [CONFIRM: consumer restart command], [CONFIRM: name], [CONFIRM: reversible?], [CONFIRM: order], [CONFIRM: rollback], [CONFIRM: link], [CONFIRM: channel], [CONFIRM: condition], [CONFIRM: team], [CONFIRM: paging tool], [CONFIRM: owner], [CONFIRM: watch duration], [CONFIRM: target], [CONFIRM: date]

## Import target
Confluence — the service's runbook page.
