You named the mode (runbook) and pasted the alert config, so I drafted without asking questions first. Everything you listed as not supplied is marked `[CONFIRM: ...]` below and repeated under Open questions. A reminder before you paste this anywhere: remove any customer personal data from logs or ticket exports first.

Where things come from: alerts from your alert config (2026-12-17); SLI-1, SLO-1, SLI-3 and SLO-3 from the SLO doc (2026-12-14); FM-3 and FM-5 from the design's failure modes; rollback steps copied word for word from the design's §Rollback; diagnosis and mitigation for the consumer alert from INC-1 (2026-12-15); names from your rota and escalation facts.

---

# Runbook — GET /status/{order_ref} (Order-Status squad)

> Mode: runbook · Status: Draft · Owner: [CONFIRM: name] · Last updated: 2026-12-17 · On-call: Sprint 14 (2026-12-07 to 2026-12-18), A in week 1, B in week 2; rota after 2026-12-18 [CONFIRM: rota] · Paging: [CONFIRM: paging tool]

## Alerts covered

| ID | Alert | Fires when | Relates to | Pages |
|---|---|---|---|---|
| RB-1 | `status-route-5xx` | 5xx share of `GET /status/{order_ref}` above 2% over 10 minutes | SLI-1, SLO-1; FM-5 | on call (A in week 1, B in week 2 of Sprint 14) |
| RB-2 | `status-cache-consumer-stalled` | the status-cache invalidation consumer acknowledges no message for 15 minutes | SLI-3 (SLO-3 has no target yet); INC-1; FM-3 is a neighbouring failure, see RB-2 Diagnosis | on call (A in week 1, B in week 2 of Sprint 14) |

## RB-1 — status-route-5xx

### Meaning

Users calling `GET /status/{order_ref}` are getting server errors. For more than 2% of requests over the last 10 minutes they see no order status at all. This alert guards SLO-1: SLI-1 availability (non-5xx ÷ all requests) at 99.5% or better over a rolling 28 days. That target leaves an error rate of 1 − 0.995 = 0.5%. At the 2% fire threshold the budget burns at 2% ÷ 0.5% = 4 times the sustainable rate. That number is arithmetic only; the threshold comes from your alert config. In the design, a route error rate is one of the ways to detect FM-5 (migration 0431 fails or applies partially).

### Diagnosis

| Step | Check | Where | Bad looks like |
|---|---|---|---|
| 1 | 5xx share of `GET /status/{order_ref}` now, and when it started | [CONFIRM: link to route dashboard] | still above 2%; note the start time with its time zone |
| 2 | Whether migration 0431 ran, failed or applied partially near the start time (FM-5) | migration log, [CONFIRM: link] | a 0431 failure or partial-apply entry, or 0431 applied just before the 5xx started |
| 3 | Whether the flag `order_status_self_serve` changed or a deploy went out near the start time | [CONFIRM: link to flag history and deploy history] | a flag change or deploy just before the 5xx started |
| 4 | Error messages in the route's logs | [CONFIRM: link to route logs] | errors that point at the schema or migration 0431 (FM-5), or at a dependency [CONFIRM: what the team's known error signatures are] |

### Mitigation

Restore users first and investigate afterwards. If steps 2 or 3 of Diagnosis connect the errors to migration 0431 or the flag, run the design's rollback, copied word for word below. If they do not, escalate (see Escalation). No other procedure was supplied for this case: [CONFIRM: mitigation when the 5xx is not linked to 0431 or the flag].

| Step | Action | Who can run it | Reversible? |
|---|---|---|---|
| 1 | Flag `order_status_self_serve` off. | on call (A or B); [CONFIRM: deploy-rollback approver] | yes, the flag can be turned back on [CONFIRM: command or console] |
| 2 | Reverse migration 0431. | [CONFIRM: deploy-rollback approver] | [CONFIRM: whether 0431 can be re-applied after reversal; command] |
| 3 | Purge the status cache (`[CONFIRM: cache name]`). | on call (A or B) [CONFIRM: access] | the purge cannot be undone; [CONFIRM: whether the cache refills on its own] |
| 4 | Note what the rollback does **not** undo: status emails already sent. | on call | no, emails already sent stay sent |

### Escalation

| If | Escalate to | Channel |
|---|---|---|
| Route errors continue after the rollback, or the cause is not linked to 0431 or the flag, after [CONFIRM: minutes] | Morgan Diaz (the squad) | [CONFIRM: channel] |
| Rollback step 1 or 2 needs approval | [CONFIRM: deploy-rollback approver] | [CONFIRM: channel] |
| Errors point at Checkout status events | Dana Ruiz (Checkout events) | [CONFIRM: channel] |

### Verify

- The 5xx share of `GET /status/{order_ref}` is back under 2% over a 10-minute window and the alert has cleared. [CONFIRM: link to route dashboard]
- If you rolled back: the migration log shows 0431 reversed and the flag `order_status_self_serve` shows off.
- How long to keep watching after mitigation: [CONFIRM: duration].

## RB-2 — status-cache-consumer-stalled

### Meaning

The consumer that invalidates the status cache has acknowledged no message for 15 minutes. Cached order status stops updating, so users may see an out-of-date `state` for their order. Per INC-1 (2026-12-15), the route returned **no 5xx** when this happened. RB-1 will not fire for this failure, and SLO-1 does not see it. The signal it affects is SLI-3 freshness. SLO-3 has no target yet, so nothing in your SLOs measures how much of this users can tolerate.

### Diagnosis

| Step | Check | Where | Bad looks like |
|---|---|---|---|
| 1 | When the invalidation consumer last acknowledged a message, and whether it is running | [CONFIRM: link to consumer dashboard or logs] | no acknowledgement for 15 minutes or more; process down or stuck |
| 2 | Whether the message broker failed over near the time acknowledgements stopped (the condition behind INC-1) | [CONFIRM: link to broker status or logs] | a failover just before acknowledgements stopped |
| 3 | Compare Checkout's newest status events with the cached `state` for a sample of orders (the INC-1 diagnosis method) | [CONFIRM: link or query for Checkout's status events]; [CONFIRM: how to read the cached state] | cached `state` is behind Checkout's newest event |
| 4 | Age of the newest status event per order (FM-3 detection), to tell a stalled consumer apart from DEP-1 events that are missing or late | [CONFIRM: link] | if new events are arriving but are not acknowledged, the consumer has stalled (this runbook); if no new events are arriving, suspect FM-3 and escalate to Dana Ruiz |

### Mitigation

These steps are the INC-1 mitigation. The order between steps 1 and 2 was not recorded: [CONFIRM: order].

| Step | Action | Who can run it | Reversible? |
|---|---|---|---|
| 1 | Run the manual status-cache purge using the ops-log procedure on `[CONFIRM: cache name]`. | on call (A or B) [CONFIRM: access] | the purge cannot be undone; [CONFIRM: whether the cache refills on its own]. Procedure: [CONFIRM: link to ops-log procedure] |
| 2 | Restart the invalidation consumer: [CONFIRM: command]. | on call (A or B) [CONFIRM: access] | [CONFIRM: whether a restart is safe to repeat] |

### Escalation

| If | Escalate to | Channel |
|---|---|---|
| The consumer does not acknowledge messages again after the restart, after [CONFIRM: minutes] | Morgan Diaz (the squad) | [CONFIRM: channel] |
| Diagnosis step 2 shows a broker failover or a broker fault | [CONFIRM: name, broker's owning team] | [CONFIRM: channel] |
| Diagnosis step 4 shows Checkout status events missing or late (FM-3) | Dana Ruiz (Checkout events) | [CONFIRM: channel] |

### Verify

- The consumer is acknowledging messages again and the alert has cleared.
- For a fresh sample of orders, the cached `state` matches Checkout's newest status event (the INC-1 check).
- How long to keep watching after mitigation: [CONFIRM: duration].

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Who owns this runbook? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | Which paging tool sends these alerts? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | What is the command to restart the invalidation consumer, and who has access to run it? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | What are the links to the route dashboard, the consumer, the broker, the migration log, the flag and deploy history, and the route logs? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | Which channel do you use for each escalation row (Morgan Diaz, Dana Ruiz, broker, rollback approver)? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-6 | Which team owns the message broker, and who is the contact? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-7 | Who approves a deploy rollback (flag off, reversal of migration 0431)? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-8 | How long should each alert be watched after mitigation? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-9 | What is the status cache called, and where is the ops-log purge procedure? Does the cache refill on its own after a purge? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-10 | In INC-1, did the purge happen before or after the consumer restart? Which order should RB-2 use? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-11 | Can migration 0431 be safely re-applied after reversal, and what command reverses it? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-12 | Detection gap: INC-1 returned no 5xx, and SLO-3 has no target. FM-3 (missing or late DEP-1 events) has no paging alert, so no RB-n entry covers it. Should the team set a SLO-3 target and a freshness alert? That is a proposal for `sre/define-slos-and-error-budgets` and your alert config; this runbook does not set it. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-13 | What are the full names for A and B, at what day and time does week 1 hand over to week 2, and who is on call after 2026-12-18? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-14 | When a 5xx is not linked to migration 0431 or the flag, what is the mitigation? | [CONFIRM: owner] | [CONFIRM: date] |

## Import target

Confluence — the service's runbook page.

---

Notes:

- Week split: I took week 1 as 2026-12-07 to 2026-12-13 and week 2 as 2026-12-14 to 2026-12-18. I worked that out from the sprint dates; nobody gave it to me (see Q-13). If that is right, B holds the pager on the runbook date, 2026-12-17.
- I mapped RB-2 to SLI-3 and INC-1, not to FM-3. Your paste describes FM-3 as upstream DEP-1 events going missing or late, which is not the same as a stalled consumer. FM-3 appears only as a way to tell the two apart during diagnosis. If you see it differently, change the "Relates to" cell.
- This skill is marked `status: planned` in the kit. It has not been run against its acceptance fixture yet, so check this draft line by line before you import it.
