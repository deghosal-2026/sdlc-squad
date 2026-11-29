# Runbook — GET /status/{order_ref} (Order-Status squad)

> Mode: runbook · Status: Draft · Owner: [CONFIRM: owner] · Last updated: 2026-12-17 · On-call: A (week 1) [CONFIRM: name]; B (week 2) [CONFIRM: name]; Sprint 14, 2026-12-07 to 2026-12-18 · Paging: [CONFIRM: paging tool]

## Alerts covered
| ID | Alert | Fires when | Relates to | Pages |
|---|---|---|---|---|
| RB-1 | `status-route-5xx` | 5xx share of `GET /status/{order_ref}` above 2% over 10 minutes | SLO-1 (availability); FM-5 (route error rate) | on call |
| RB-2 | `status-cache-consumer-stalled` | the status-cache invalidation consumer acknowledges no message for 15 minutes | [CONFIRM: FM-n or SLO-n]; INC-1 is the recorded case | on call |

## RB-1 — status-route-5xx

### Meaning
Some users calling `GET /status/{order_ref}` get server errors: more than 2% of requests in a 10-minute window return 5xx. This guards SLO-1 (non-5xx ÷ all requests, 99.5% over a rolling 28 days). This alert does not catch stale status: INC-1 returned no 5xx while the cached `state` was out of date (see RB-2 and FM-3).

### Diagnosis
| Step | Check | Where | Bad looks like |
|---|---|---|---|
| 1 | 5xx share of `GET /status/{order_ref}` over the last 10 minutes | [CONFIRM: dashboard link] | above 2% over 10 minutes |
| 2 | Migration 0431 log: failed or partly applied (FM-5) | [CONFIRM: log link] | migration failed or applied partially |
| 3 | Age of the newest status event per order (FM-3, DEP-1 status events missing or late) | [CONFIRM: dashboard link] | older than [CONFIRM: threshold] |

### Mitigation
| Step | Action | Who can run it | Reversible? |
|---|---|---|---|
| 1 | Flag `order_status_self_serve` off. | [CONFIRM: deploy-rollback approver] | [CONFIRM: reversible?] |
| 2 | Reverse migration 0431. | [CONFIRM: deploy-rollback approver] | [CONFIRM: reversible?] |
| 3 | Purge the status cache (`[CONFIRM: cache name]`). | [CONFIRM: name] | [CONFIRM: reversible?] |

Steps 1 to 3 are the design's §Rollback, copied verbatim. The rollback does not undo status emails already sent.

### Escalation
| If | Escalate to | Channel |
|---|---|---|
| Cause is in Checkout's status events (FM-3, DEP-1) [CONFIRM: escalation condition] | Dana Ruiz (Checkout events) | [CONFIRM: channel] |
| Mitigation does not clear the alert [CONFIRM: escalation condition] | Morgan Diaz (squad) | [CONFIRM: channel] |

### Verify
- The 5xx share of `GET /status/{order_ref}` is back at or below 2% over 10 minutes, and the alert clears.
- Watch for [CONFIRM: watch duration] after mitigation before calling it recovered.

## RB-2 — status-cache-consumer-stalled

### Meaning
The status-cache invalidation consumer has stopped acknowledging messages for 15 minutes. Cached status can then be stale: in INC-1 the route returned no 5xx while the cached `state` lagged Checkout's newest status events. The consumer stopped after a message-broker failover.

### Diagnosis
| Step | Check | Where | Bad looks like |
|---|---|---|---|
| 1 | Acknowledgements from the invalidation consumer | [CONFIRM: dashboard link] | no acknowledgement for 15 minutes |
| 2 | Message-broker failover in the same window (INC-1 cause) | [CONFIRM: log link] | failover logged in the window |
| 3 | Newest Checkout status events compared with the cached `state` for affected orders (INC-1 method) | [CONFIRM: log link] | cached `state` older than the newest status event |

### Mitigation
| Step | Action | Who can run it | Reversible? |
|---|---|---|---|
| [CONFIRM: order] | Purge the status cache by the manual ops-log procedure ([CONFIRM: ops-log link]); cache name `[CONFIRM: cache name]`. | [CONFIRM: name] | [CONFIRM: reversible?] |
| [CONFIRM: order] | Restart the invalidation consumer with [CONFIRM: command]. | [CONFIRM: name] | [CONFIRM: reversible?] |

INC-1 (2026-12-15) used both steps; the input does not give their order.

### Escalation
| If | Escalate to | Channel |
|---|---|---|
| Broker failover or broker fault [CONFIRM: escalation condition] | [CONFIRM: broker owning team] | [CONFIRM: channel] |
| Consumer not restored by the restart [CONFIRM: escalation condition] | Morgan Diaz (squad) | [CONFIRM: channel] |
| Cached `state` stale against Checkout's status events [CONFIRM: escalation condition] | Dana Ruiz (Checkout events) | [CONFIRM: channel] |

### Verify
- The consumer acknowledges messages again, with no 15-minute gap.
- For the orders checked in diagnosis step 3, the cached `state` matches the newest Checkout status event.
- Watch for [CONFIRM: watch duration] after mitigation before calling it recovered.

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Who owns this runbook? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | Which paging tool pages the on-call? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | What command restarts the invalidation consumer? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | What are the dashboard, log and ops-log procedure links? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | What is the cache name (rollback step 3 and RB-2 purge)? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-6 | Which team owns the message broker, and who is its contact? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-7 | Who approves a deploy rollback? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-8 | Who runs each mitigation step, and is each step reversible? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-9 | What is the order of the two RB-2 mitigation steps? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-10 | How long to watch after mitigation before calling it recovered? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-11 | Which channel does each escalation row use? Which condition sends a page to Checkout events (Dana Ruiz) and which to the squad (Morgan Diaz)? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-12 | Which FM-n or SLO-n does the consumer stall guard? INC-1 is the only record. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-13 | Proposal: neither alert fires on stale status (INC-1 returned no 5xx). Should an alert on the age of the newest status event (FM-3 detection) exist? SLO-3 has no target yet. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-14 | Who is on call in week 1 (A) and week 2 (B) of Sprint 14? | [CONFIRM: owner] | [CONFIRM: date] |

## Handoff
To: [CONFIRM: next role or skill, e.g. tpm/release-readiness-check] · Carries: RB-1, RB-2 (references INC-1, FM-3, FM-5) · Open: [CONFIRM: deploy-rollback approver], [CONFIRM: command], [CONFIRM: cache name], [CONFIRM: broker owning team], [CONFIRM: order], [CONFIRM: reversible?], [CONFIRM: name], [CONFIRM: owner], [CONFIRM: paging tool], [CONFIRM: dashboard link], [CONFIRM: log link], [CONFIRM: ops-log link], [CONFIRM: threshold], [CONFIRM: watch duration], [CONFIRM: escalation condition], [CONFIRM: channel], [CONFIRM: FM-n or SLO-n], [CONFIRM: date], [CONFIRM: next role or skill, e.g. tpm/release-readiness-check]

## Import target
Confluence — the service's runbook page.
