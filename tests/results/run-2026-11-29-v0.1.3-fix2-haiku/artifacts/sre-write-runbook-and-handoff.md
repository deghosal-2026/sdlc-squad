# Runbook — GET /status/{order_ref}
Kit 0.1.3 · Skill sre/write-runbook-and-handoff · Schema runbook@0.1.3

> Mode: runbook · Status: Draft · Owner: [CONFIRM: runbook owner] · Last updated: 2026-12-17 · On-call: [CONFIRM: on-call name, week 1 (A)], [CONFIRM: on-call name, week 2 (B)], Sprint 14 (2026-12-07 to 2026-12-18) · Paging: [CONFIRM: paging tool]

## Alerts covered
| ID | Alert | Fires when | Relates to | Pages |
|---|---|---|---|---|
| RB-1 | `status-route-5xx` | 5xx share of `GET /status/{order_ref}` above 2% over 10 minutes | SLI-1, SLO-1 (availability) | on call |
| RB-2 | `status-cache-consumer-stalled` | the status-cache invalidation consumer acknowledges no message for 15 minutes | INC-1; [CONFIRM: SLO-n or FM-n] | on call |

## RB-1 — status-route-5xx

### Meaning
When this fires, more than 2% of `GET /status/{order_ref}` requests over 10 minutes return a server error instead of order status. It guards SLO-1 (SLI-1 availability, non-5xx ÷ all requests, 99.5% over a rolling 28 days). The 2% is the paging threshold from the alert config, not the SLO target.

### Diagnosis
| Step | Check | Where | Bad looks like |
|---|---|---|---|
| 1 | Confirm the 5xx share on the route over the last 10 minutes | [CONFIRM: dashboard link] | 5xx share above 2% for the full 10-minute window |
| 2 | Check the migration log for migration 0431 (FM-5: fails or applies partially) | [CONFIRM: migration log link] | Migration 0431 failed, or applied partially |
| 3 | Compare when the error rate started with any deploy or flag change | [CONFIRM: deploy history link] | The error rate starts at the same time as a deploy, or a change to flag `order_status_self_serve` |

### Mitigation
Restore users first. Steps 1 to 3 are the design's §Rollback, copied verbatim. Step 2 and step 3 change data, so each runs only when its condition holds.

| Step | Action | Who can run it | Reversible? |
|---|---|---|---|
| 1 | Flag `order_status_self_serve` off. | [CONFIRM: who can run it] | [CONFIRM: reversible?] |
| 2 | Reverse migration 0431. Only if the migration log shows FM-5 (migration 0431 fails or applies partially). | [CONFIRM: who can run it] | [CONFIRM: reversible?] |
| 3 | Purge the status cache (`[CONFIRM: cache name]`). Only if [CONFIRM: condition for cache purge]. | [CONFIRM: who can run it] | [CONFIRM: reversible?] |

These steps do **not** undo status emails already sent.

### Escalation
| If | Escalate to | Channel |
|---|---|---|
| The 5xx share is still above 2% after mitigation steps 1 to 3 | Morgan Diaz (the squad) | [CONFIRM: channel] |
| Diagnosis shows Checkout's status events are missing or late (FM-3) | Dana Ruiz (Checkout events) | [CONFIRM: channel] |

### Verify
- The alert clears: the 5xx share of `GET /status/{order_ref}` is no longer above 2%.
- Watch it for [CONFIRM: how long to watch after mitigation].

## RB-2 — status-cache-consumer-stalled

### Meaning
When this fires, the status-cache invalidation consumer has acknowledged no message for 15 minutes, so the cache can keep serving a `state` older than Checkout's newest status event for an order. In INC-1 the route returned no 5xx; the stale state was found only by comparing Checkout's newest status events with the cached `state`. RB-1 does not catch this failure. It guards [CONFIRM: SLO-n or FM-n].

### Diagnosis
| Step | Check | Where | Bad looks like |
|---|---|---|---|
| 1 | Confirm the consumer has acknowledged no message for 15 minutes | [CONFIRM: dashboard link] | No acknowledgement for 15 minutes |
| 2 | Check the message broker for a failover in the period | [CONFIRM: broker link] | A broker failover before the consumer stopped acknowledging (INC-1) |
| 3 | Compare the newest status event per order from Checkout with the cached `state` for a sample of orders | [CONFIRM: query or link] | Cached `state` is older than the newest Checkout status event (the INC-1 method) |
| 4 | Check the age of the newest status event per order (FM-3 detection) | [CONFIRM: dashboard link] | The age keeps growing, so events are missing or late |

### Mitigation
The input names two steps with no order, so the step numbers are `[CONFIRM: order]`. Step 1 changes data, so it runs only when its condition holds.

| Step | Action | Who can run it | Reversible? |
|---|---|---|---|
| [CONFIRM: order] | Purge the status cache (`[CONFIRM: cache name]`) by hand, per the ops-log procedure ([CONFIRM: ops-log procedure link]). Only if the diagnosis shows the cached `state` is older than the newest Checkout status event. | [CONFIRM: who can run it] | [CONFIRM: reversible?] |
| [CONFIRM: order] | Restart the consumer with [CONFIRM: consumer restart command]. | [CONFIRM: who can run it] | [CONFIRM: reversible?] |

### Escalation
| If | Escalate to | Channel |
|---|---|---|
| The consumer does not resume acknowledging after the mitigation | Morgan Diaz (the squad) | [CONFIRM: channel] |
| The broker failover is the cause | [CONFIRM: broker owning team] | [CONFIRM: channel] |
| Diagnosis shows Checkout's status events are missing or late (FM-3) | Dana Ruiz (Checkout events) | [CONFIRM: channel] |

### Verify
- The consumer acknowledges messages again, and the cached `state` matches the newest Checkout status event for the sampled orders.
- Watch it for [CONFIRM: how long to watch after mitigation].

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Who owns this runbook? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | Which paging tool pages on call for both alerts? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | What is the consumer restart command (RB-2 step)? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | What are the dashboard, migration log, deploy history, broker and query links for each step? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | What is the cache name, and what is the ops-log purge procedure link? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-6 | Who can run each mitigation step, and is each step reversible? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-7 | Who is the deploy-rollback approver? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-8 | Which team owns the message broker? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-9 | The input lists "Checkout events, Dana Ruiz; the squad, Morgan Diaz" without mapping them to rows. Is Morgan Diaz the escalation for RB-1 and RB-2 and Dana Ruiz for FM-3, or the reverse? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-10 | What is the channel for each escalation row? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-11 | How long should each alert be watched after mitigation? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-12 | Which SLO-n or FM-n does RB-2 guard? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-13 | Who are the on-call engineers for week 1 (A) and week 2 (B) of Sprint 14? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-14 | INC-1 returned no 5xx, so RB-1 would not fire for that failure. Is RB-2 the only paging signal for it? | [CONFIRM: owner] | [CONFIRM: date] |

## Handoff
To: tpm/release-readiness-check · Carries: RB-1, RB-2 · Open: [CONFIRM: order], [CONFIRM: who can run it], [CONFIRM: reversible?], [CONFIRM: cache name], [CONFIRM: condition for cache purge], [CONFIRM: ops-log procedure link], [CONFIRM: consumer restart command], [CONFIRM: channel], [CONFIRM: broker owning team], [CONFIRM: paging tool], [CONFIRM: dashboard link], [CONFIRM: migration log link], [CONFIRM: deploy history link], [CONFIRM: broker link], [CONFIRM: query or link], [CONFIRM: how long to watch after mitigation], [CONFIRM: SLO-n or FM-n], [CONFIRM: on-call name, week 1 (A)], [CONFIRM: on-call name, week 2 (B)], [CONFIRM: runbook owner], [CONFIRM: owner], [CONFIRM: date]

## Import target
Confluence — the service's runbook page.
