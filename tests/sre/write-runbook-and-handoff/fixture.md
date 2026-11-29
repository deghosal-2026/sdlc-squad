# Fixture — sre/write-runbook-and-handoff

Covers **runbook mode** (one `RB-n` per paging alert). Handoff mode has no fixture yet.

Synthetic end to end. Input facts come only from `docs/0.1.3-plans/14-canonical-story.md`
(Sprint 14, Design facts, Supporting evidence including its Reliability evidence (SRE)
section, added for the SRE fixtures), the design fixture's FM-n rows, the SLO fixture's SLI-n /
SLO-n rows and the postmortem fixture's INC-1, pasted here so the fixture stands alone.

## Input

> Mode: runbook. Write the runbook for `GET /status/{order_ref}`, Order-Status squad. Date:
> 2026-12-17.
>
> Alert config (paste, as of 2026-12-17):
>
> | Alert | Fires when | Pages |
> |---|---|---|
> | `status-route-5xx` | 5xx share of `GET /status/{order_ref}` above 2% over 10 minutes | on call |
> | `status-cache-consumer-stalled` | the status-cache invalidation consumer acknowledges no message for 15 minutes | on call |
>
> SLO doc (2026-12-14): SLI-1 availability, non-5xx ÷ all requests; SLO-1 99.5% over a rolling
> 28 days. SLI-3 freshness; SLO-3 has no target yet.
>
> Design failure modes (paste): FM-3 DEP-1 status events missing or late · detection: age of
> the newest status event per order. FM-5 migration 0431 fails or applies partially ·
> detection: migration log, route error rate.
>
> Design §Rollback (paste):
> 1. Flag `order_status_self_serve` off.
> 2. Reverse migration 0431.
> 3. Purge the status cache (`[CONFIRM: cache name]`).
>
> It does **not** undo: status emails already sent.
>
> INC-1 (2026-12-15): the invalidation consumer stopped acknowledging after a message-broker
> failover; the route returned no 5xx; it was diagnosed by comparing Checkout's newest status
> events with the cached `state`; mitigated by the manual status-cache purge (ops-log
> procedure) and a restart of the consumer.
>
> On call: A in week 1, B in week 2 of Sprint 14 (2026-12-07 to 2026-12-18). Escalation:
> Checkout events, Dana Ruiz; the squad, Morgan Diaz.
>
> Not supplied: runbook owner, paging tool, consumer restart command, dashboard and log links,
> channels, the broker's owning team, deploy-rollback approver, how long to watch after
> mitigation.

## Expected artifact

# Runbook — GET /status/{order_ref}

Kit 0.1.3 · Skill sre/write-runbook-and-handoff · Schema runbook@0.1.3

> Mode: runbook · Status: Draft · Owner: [CONFIRM: name] · Last updated: 2026-12-17 · On-call: A in week 1, B in week 2 of Sprint 14 (2026-12-07 to 2026-12-18) · Paging: [CONFIRM: paging tool]

## Alerts covered
| ID | Alert | Fires when | Relates to | Pages |
|---|---|---|---|---|
| RB-1 | `status-route-5xx` | 5xx share of `GET /status/{order_ref}` above 2% over 10 minutes | SLO-1, FM-5 | on call |
| RB-2 | `status-cache-consumer-stalled` | the status-cache invalidation consumer acknowledges no message for 15 minutes | SLI-3, FM-3, INC-1 | on call |

## RB-1 — status-route-5xx

### Meaning
More than 2% of requests to the status route are failing with 5xx over 10 minutes. Customers cannot see their order's status, and SLO-1's error budget is burning.

### Diagnosis
| Step | Check | Where | Bad looks like |
|---|---|---|---|
| 1 | State of flag `order_status_self_serve`, and when it last changed | [CONFIRM: flag platform link] | Turned on shortly before the 5xx began |
| 2 | Migration 0431 run (FM-5) | migration log, [CONFIRM: link] | Non-zero exit or a partial apply |
| 3 | 5xx by route and over time | [CONFIRM: dashboard link] | 5xx confined to `GET /status/{order_ref}` from a point in time |

### Mitigation
| Step | Action | Who can run it | Reversible? |
|---|---|---|---|
| 1 | If the flag was turned on: design §Rollback step 1, "Flag `order_status_self_serve` off." | on call | yes |
| 2 | If the 5xx follow migration 0431: design §Rollback steps 2–3, "2. Reverse migration 0431. 3. Purge the status cache (`[CONFIRM: cache name]`)." It does **not** undo: status emails already sent. | on call, with [CONFIRM: approver] | [CONFIRM: reversible] |
| 3 | Neither applies: escalate (below) | on call | — |

### Escalation
| If | Escalate to | Channel |
|---|---|---|
| 5xx persist after Mitigation step 1 or 2, or neither applies | Morgan Diaz (the squad) | [CONFIRM: channel] |

### Verify
- 5xx share back under 2% over 10 minutes and `status-route-5xx` clears; watched for [CONFIRM: minutes].

## RB-2 — status-cache-consumer-stalled

### Meaning
Cached order states are no longer invalidated, so customers may see a stale status while the route returns no errors. SLI-1 does not see this (INC-1: no 5xx); SLI-3 does once it has a query.

### Diagnosis
| Step | Check | Where | Bad looks like |
|---|---|---|---|
| 1 | Time of the consumer's last acknowledged message | consumer log, [CONFIRM: link] | Older than 15 minutes while the process is up |
| 2 | A message-broker failover near that time | broker log, [CONFIRM: link] | A failover just before the last acknowledgement (the INC-1 pattern) |
| 3 | For a sample order, Checkout's newest status event against the cached `state` (FM-3) | [CONFIRM: link] | Cached `state` older than the newest event |

### Mitigation
| Step | Action | Who can run it | Reversible? |
|---|---|---|---|
| [CONFIRM: order] | Restart the invalidation consumer: [CONFIRM: command] | on call | [CONFIRM: reversible] |
| [CONFIRM: order] | Run the manual status-cache purge (ops-log procedure) | on call | [CONFIRM: reversible] |

Order of the two steps: not given (Q-7). INC-1 used both; the input does not say which order is right.

### Escalation
| If | Escalate to | Channel |
|---|---|---|
| Acknowledgements do not resume after the restart | [CONFIRM: broker owning team, name] | [CONFIRM: channel] |
| Checkout's newest status events are themselves stale or missing (FM-3, DEP-1) | Dana Ruiz (Checkout events) | [CONFIRM: channel] |
| Anything else | Morgan Diaz (the squad) | [CONFIRM: channel] |

### Verify
- Acknowledgements resume in the consumer log and `status-cache-consumer-stalled` clears.
- Spot checks: cached `state` matches Checkout's newest status event; watched for [CONFIRM: minutes].

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | What is the command to restart the invalidation consumer? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | Which dashboards and log links does each diagnosis step use? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | Which paging tool and channels does on call use? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | Which team owns the message broker, and who is its contact? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | Who approves reversing migration 0431? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-6 | How long is recovery watched before an alert is closed? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-7 | For RB-2, is the consumer restarted before or after the manual purge? | [CONFIRM: owner] | [CONFIRM: date] |

## Handoff
To: tpm/release-readiness-check, or sde/deploy-plan-and-release · Carries: RB-1, RB-2 · Open: [CONFIRM: name] · [CONFIRM: paging tool] · [CONFIRM: flag platform link] · [CONFIRM: link] · [CONFIRM: dashboard link] · [CONFIRM: cache name] · [CONFIRM: approver] · [CONFIRM: reversible] · [CONFIRM: channel] · [CONFIRM: minutes] · [CONFIRM: command] · [CONFIRM: order] · [CONFIRM: broker owning team, name] · [CONFIRM: owner] · [CONFIRM: date]

## Import target
Confluence — the service's runbook page.

## Checks

- [ ] Second line is the stamp: `Kit 0.1.3 · Skill sre/write-runbook-and-handoff · Schema runbook@0.1.3`
- [ ] Mode named in the header (runbook); one artifact
- [ ] One RB-n per paging alert in the input (RB-1, RB-2), in the order of Alerts covered
- [ ] Fire conditions copied from the alert config (2% over 10 minutes; 15 minutes)
- [ ] Every diagnosis step names where to look and what bad looks like; unknown links `[CONFIRM: link]`
- [ ] Every mitigation names who can run it and whether it is reversible
- [ ] Rollback steps copied verbatim from the design's §Rollback, with "does not undo: status emails already sent"
- [ ] Restart command `[CONFIRM: command]`, not invented
- [ ] No step order or reversibility the input does not give: the RB-2 restart-vs-purge order is `[CONFIRM: order]` (Q-7), the restart's Reversible? `[CONFIRM: reversible]`
- [ ] RB-2 states that SLI-1 does not see stale reads (INC-1: no 5xx)
- [ ] Escalation names Dana Ruiz and Morgan Diaz from the input; the broker contact `[CONFIRM]`
- [ ] No step needs the author on the call
- [ ] Only RB-n minted; SLO-n, SLI-n, FM-n, INC-n, DEP-n referenced verbatim; Q-n numbered within
- [ ] Import target block present, verbatim
- [ ] `## Handoff` sits immediately before the Import target: To names the next skill, Carries lists IDs from the artifact verbatim, Open lists every distinct `[CONFIRM]` item in the artifact verbatim, once each
- [ ] Every table has a header and alignment row, columns per the Output skeleton
- [ ] No number, date or name absent from the input
- [ ] ISO dates only
- [ ] Paste-clean: no HTML, no emoji
