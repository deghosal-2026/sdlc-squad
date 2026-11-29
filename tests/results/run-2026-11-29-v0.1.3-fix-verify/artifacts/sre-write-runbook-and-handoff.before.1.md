# Runbook — GET /status/{order_ref}

> Mode: runbook · Status: Draft · Owner: [CONFIRM: name] · Last updated: 2026-12-17 · On-call: Sprint 14 rota, A (week 1) and B (week 2), 2026-12-07 to 2026-12-18 — [CONFIRM: names] · Paging: [CONFIRM: paging tool]

## Alerts covered
| ID | Alert | Fires when | Relates to | Pages |
|---|---|---|---|---|
| RB-1 | `status-route-5xx` | 5xx share of `GET /status/{order_ref}` above 2% over 10 minutes | SLI-1 availability (SLO-1: 99.5% over a rolling 28 days) | on call |
| RB-2 | `status-cache-consumer-stalled` | the status-cache invalidation consumer acknowledges no message for 15 minutes | INC-1; SLI-3 freshness (SLO-3 target: [CONFIRM: SLO-3 target]) | on call |

## RB-1 — status-route-5xx

### Meaning
Callers of `GET /status/{order_ref}` receive 5xx responses for more than 2% of requests over 10 minutes. This guards SLI-1 (non-5xx ÷ all requests) and so SLO-1 (99.5% over a rolling 28 days). The SLO-1 error allowance is 0.5% (1 − 0.995), so the 2% alert threshold is four times that rate (2% ÷ 0.5% = 4).

This alert does not catch stale status data. In INC-1 the route returned no 5xx; use RB-2 for that case.

### Diagnosis
| Step | Check | Where | Bad looks like |
|---|---|---|---|
| 1 | Confirm the alert is live: 5xx share of `GET /status/{order_ref}` over the last 10 minutes | [CONFIRM: dashboard link] | Share above 2% over 10 minutes |
| 2 | Check migration 0431 (FM-5): did it fail or apply partially? | [CONFIRM: migration log location] | Migration failed or partly applied; 5xx starts at or after its run |
| 3 | Check the age of the newest status event per order (FM-3, DEP-1: status events missing or late) | [CONFIRM: dashboard link] | Newest status event older than [CONFIRM: threshold] |
| 4 | Check whether RB-2 is also firing | RB-2 in this runbook | Consumer stalled alert active alongside the 5xx alert |

### Mitigation
Copied verbatim from the design §Rollback, in the design's order. Restore users first.

| Step | Action | Who can run it | Reversible? |
|---|---|---|---|
| 1 | Flag `order_status_self_serve` off. | [CONFIRM: who can run it] | [CONFIRM: reversible?] |
| 2 | Reverse migration 0431. | [CONFIRM: who can run it] | [CONFIRM: reversible?] |
| 3 | Purge the status cache (`[CONFIRM: cache name]`). | [CONFIRM: who can run it] | [CONFIRM: reversible?] |

The rollback does not undo status emails already sent.

### Escalation
| If | Escalate to | Channel |
|---|---|---|
| [CONFIRM: condition] (status events missing or late, FM-3 / DEP-1) | Dana Ruiz (Checkout events) | [CONFIRM: channel] |
| [CONFIRM: condition] | Morgan Diaz (the squad) | [CONFIRM: channel] |

### Verify
- The alert clears: the 5xx share is no longer above 2% over the 10-minute window.
- Watch for [CONFIRM: how long to watch after mitigation].

## RB-2 — status-cache-consumer-stalled

### Meaning
The status-cache invalidation consumer has acknowledged no message for 15 minutes. The route can keep answering without 5xx while the cached `state` is out of date. In INC-1 (2026-12-15) the route returned no 5xx; the stall was found by comparing Checkout's newest status events with the cached `state`. This alert guards freshness (SLI-3). SLO-3 has no target yet: [CONFIRM: SLO-3 target].

### Diagnosis
| Step | Check | Where | Bad looks like |
|---|---|---|---|
| 1 | Check the consumer's last acknowledged message and its time | [CONFIRM: dashboard link] | No acknowledgement for 15 minutes or more |
| 2 | Compare Checkout's newest status events with the cached `state` for the affected orders (INC-1 method) | [CONFIRM: log link] | Cached `state` older than Checkout's newest status event |
| 3 | Check for a message-broker failover (INC-1 followed a broker failover) | [CONFIRM: broker link] | A failover since the last acknowledgement |

### Mitigation
Steps follow INC-1, in its order.

| Step | Action | Who can run it | Reversible? |
|---|---|---|---|
| 1 | Purge the status cache by the ops-log procedure ([CONFIRM: ops-log procedure link]); cache: `[CONFIRM: cache name]` | [CONFIRM: who can run it] | [CONFIRM: reversible?] |
| 2 | Restart the invalidation consumer with `[CONFIRM: consumer restart command]` | [CONFIRM: who can run it] | [CONFIRM: reversible?] |

### Escalation
| If | Escalate to | Channel |
|---|---|---|
| [CONFIRM: condition] (status events missing or late) | Dana Ruiz (Checkout events) | [CONFIRM: channel] |
| [CONFIRM: condition] | Morgan Diaz (the squad) | [CONFIRM: channel] |
| [CONFIRM: condition] (broker failover or owner needed) | [CONFIRM: broker owning team] | [CONFIRM: channel] |

### Verify
- The alert clears: the consumer acknowledges messages again.
- For the orders checked in Diagnosis step 2, the cached `state` matches Checkout's newest status events.
- Watch for [CONFIRM: how long to watch after mitigation].

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Who owns this runbook? [CONFIRM: name] | User | [CONFIRM: date] |
| Q-2 | Which paging tool pages on call? [CONFIRM: paging tool] | User | [CONFIRM: date] |
| Q-3 | What is the consumer restart command? [CONFIRM: consumer restart command] | User | [CONFIRM: date] |
| Q-4 | What are the dashboard, log, migration-log and broker links and locations? [CONFIRM: dashboard link] [CONFIRM: log link] [CONFIRM: migration log location] [CONFIRM: broker link] | User | [CONFIRM: date] |
| Q-5 | Which channels for Checkout events, the squad and the broker owner? [CONFIRM: channel] | User | [CONFIRM: date] |
| Q-6 | Which team owns the message broker? [CONFIRM: broker owning team] | User | [CONFIRM: date] |
| Q-7 | Who approves a deploy rollback? [CONFIRM: deploy-rollback approver] | User | [CONFIRM: date] |
| Q-8 | How long to watch after mitigation? [CONFIRM: how long to watch after mitigation] | User | [CONFIRM: date] |
| Q-9 | What is the status cache name? [CONFIRM: cache name] | User | [CONFIRM: date] |
| Q-10 | Which ops-log procedure covers the status-cache purge? [CONFIRM: ops-log procedure link] | User | [CONFIRM: date] |
| Q-11 | Who can run each mitigation step, and is each reversible? [CONFIRM: who can run it] [CONFIRM: reversible?] | User | [CONFIRM: date] |
| Q-12 | What condition triggers each escalation? [CONFIRM: condition] | User | [CONFIRM: date] |
| Q-13 | What is the SLO-3 freshness target? [CONFIRM: SLO-3 target] | User | [CONFIRM: date] |
| Q-14 | What age of the newest status event counts as late (FM-3 detection)? [CONFIRM: threshold] | User | [CONFIRM: date] |
| Q-15 | Proposal: no alert in the input pages on stale status events (FM-3, SLI-3). Should a freshness alert be added for the owning artifact (SLO or instrumentation spec) to mint? Not minted here. | User | [CONFIRM: date] |
| Q-16 | Who handles status emails already sent, which the rollback does not undo? | User | [CONFIRM: owner] |

## Handoff
To: tpm/release-readiness-check · Carries: RB-1, RB-2, INC-1 · Open: [CONFIRM: cache name]; [CONFIRM: consumer restart command]; [CONFIRM: who can run it]; [CONFIRM: reversible?]; [CONFIRM: ops-log procedure link]; [CONFIRM: paging tool]; [CONFIRM: condition]; [CONFIRM: channel]; [CONFIRM: broker owning team]; [CONFIRM: deploy-rollback approver]; [CONFIRM: dashboard link]; [CONFIRM: log link]; [CONFIRM: migration log location]; [CONFIRM: broker link]; [CONFIRM: threshold]; [CONFIRM: how long to watch after mitigation]; [CONFIRM: SLO-3 target]; [CONFIRM: name]; [CONFIRM: names]; [CONFIRM: date]; [CONFIRM: owner]

## Import target
Confluence — the service's runbook page.
