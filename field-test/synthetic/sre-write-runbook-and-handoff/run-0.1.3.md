# Runbook — ledger-api, dunning and recon paging alerts

Kit 0.1.3 · Skill sre/write-runbook-and-handoff · Schema runbook@0.1.3

> Mode: runbook · Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] · On-call: weekly rota, in the on-call doc (not pasted); primary this week Aisha Okafor · Paging: [CONFIRM: paging tool]

## Alerts covered
| ID | Alert | Fires when | Relates to | Pages |
|---|---|---|---|---|
| RB-1 | LedgerAPIHighErrorBudgetBurn | `sum(rate(http_5xx{job="ledger-api"}[5m])) / sum(rate(http_requests{job="ledger-api"}[5m])) > 0.015` for 5m | SLO-1 availability (99.9% over 28d) | oncall-primary |
| RB-2 | DunningQueueBacklog | `dunning_queue_depth > 5000` for 10m | [CONFIRM: SLO-n or FM-n] | oncall-primary |
| RB-3 | ReconJobStalled | `time() - recon_engine_last_heartbeat_seconds > 1800` (no `for:` in the config) | [CONFIRM: SLO-n or FM-n] | [CONFIRM: receiver] |

DiskUsage80 (`severity: ticket`) is not a paging alert and has no RB entry (see Q-9).

## RB-1 — LedgerAPIHighErrorBudgetBurn

### Meaning
The share of ledger-api requests answered with a 5xx has been above 1.5% for 5 minutes. It guards SLO-1 (availability, 99.9% over 28d). What users see beyond failed requests: [CONFIRM: user-facing effect].

### Diagnosis
| Step | Check | Where | Bad looks like |
|---|---|---|---|
| 1 | Error rate on the ledger-api errors dashboard | Dashboard "Ledger API / Errors", https://grafana.ledgerline.example/d/api-errors | [CONFIRM: what bad looks like] |
| 2 | Recent deploys of ledger-api | [CONFIRM: link] | [CONFIRM: what bad looks like] |

### Mitigation
| Step | Action | Who can run it | Reversible? |
|---|---|---|---|
| 1 | Rollback, only if diagnosis step 2 finds a recent deploy [CONFIRM: condition]. Verbatim from the design doc: "Roll back with `deploy rollback <service> --to previous`. Turn the flag `dunning.v2` off first. Do not roll back while a backfill batch is running." | [CONFIRM: who can run it] | [CONFIRM: reversible?] |
| 2 | Any other step to restore users when no deploy is implicated: [CONFIRM: command] | [CONFIRM: who can run it] | [CONFIRM: reversible?] |

### Escalation
| If | Escalate to | Channel |
|---|---|---|
| A customer-impacting decision is needed | Priya Raman (SDM) | #ledgerline-oncall |
| The cause is a platform issue | [CONFIRM: name] (notes say only "someone on Platform") | [CONFIRM: channel] |

### Verify
- [CONFIRM: what shows recovery, and for how long it is watched]. Not supplied.

## RB-2 — DunningQueueBacklog

### Meaning
`dunning_queue_depth` has been above 5000 for 10 minutes. What this means for users, and the SLO-n or FM-n it guards: [CONFIRM: user-facing effect; SLO-n or FM-n].

### Diagnosis
| Step | Check | Where | Bad looks like |
|---|---|---|---|
| 1 | Current `dunning_queue_depth` | [CONFIRM: link] | Above 5000 (the alert threshold, from the config); trend [CONFIRM: what bad looks like] |
| 2 | Whether the DLQ is "clogged" (the notes' word) | [CONFIRM: command] | [CONFIRM: what bad looks like] |
| 3 | State of the dunning-worker pods | [CONFIRM: command] | [CONFIRM: what bad looks like] |

### Mitigation
The notes list four actions with no order, so every step number reads `[CONFIRM: order]`.

| Step | Action | Who can run it | Reversible? |
|---|---|---|---|
| [CONFIRM: order] | Scale workers up: `kubectl scale deploy/dunning-worker --replicas=6 -n prod` | [CONFIRM: who can run it] | [CONFIRM: reversible?] |
| [CONFIRM: order] | Restart worker pods: `kubectl rollout restart deploy/dunning-worker -n prod` | [CONFIRM: who can run it] | [CONFIRM: reversible?] |
| [CONFIRM: order] | Replay the DLQ: [CONFIRM: command] (a replay script exists; its name was not supplied) | [CONFIRM: who can run it] | [CONFIRM: reversible?] |
| [CONFIRM: order] | Purge the DLQ, only if diagnosis step 2 finds it clogged and [CONFIRM: condition]. The notes say purging is permanent. Command: [CONFIRM: command] | [CONFIRM: who can run it] | No (permanent, per the notes) |

### Escalation
| If | Escalate to | Channel |
|---|---|---|
| A customer-impacting decision is needed (for example, whether to purge the DLQ) | Priya Raman (SDM) | #ledgerline-oncall |
| The cause is a platform issue | [CONFIRM: name] (notes say only "someone on Platform") | [CONFIRM: channel] |

### Verify
- [CONFIRM: what shows recovery, and for how long it is watched]. Not supplied; the alert's own condition (depth above 5000 for 10m) is the only threshold given.

## RB-3 — ReconJobStalled

### Meaning
The recon engine's last heartbeat is more than 1800 seconds old. What this means for users, and the SLO-n or FM-n it guards: [CONFIRM: user-facing effect; SLO-n or FM-n].

### Diagnosis
| Step | Check | Where | Bad looks like |
|---|---|---|---|
| 1 | Age of `recon_engine_last_heartbeat_seconds` | [CONFIRM: link] (the notes know of no dashboard) | `time() - recon_engine_last_heartbeat_seconds` above 1800 (from the config) |
| 2 | State of the recon-engine process | [CONFIRM: command] | [CONFIRM: what bad looks like] |

### Mitigation
| Step | Action | Who can run it | Reversible? |
|---|---|---|---|
| 1 | Restart recon-engine (the notes: "usually fixes it"): [CONFIRM: command] | [CONFIRM: who can run it] | [CONFIRM: reversible?] |

### Escalation
| If | Escalate to | Channel |
|---|---|---|
| A customer-impacting decision is needed | Priya Raman (SDM) | #ledgerline-oncall |
| The cause is a platform issue | [CONFIRM: name] (notes say only "someone on Platform") | [CONFIRM: channel] |

### Verify
- The notes say "watch it for a while". [CONFIRM: what shows recovery, and for how long it is watched].

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | What is the DLQ replay script called, and what is its exact command? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | ReconJobStalled has a blank receiver. Who or what does it page? The alert is `severity: page` | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | In what order should the four dunning mitigations run, and is replay before purge intended? Under what condition is a permanent purge allowed? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | What is the restart command for recon-engine, and what shows recovery and for how long? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | Who on Platform is the escalation contact, and on which channel? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-6 | Which SLO-n or FM-n do DunningQueueBacklog and ReconJobStalled relate to? No dashboard, link or "bad looks like" was supplied for RB-2 and RB-3; please supply them | [CONFIRM: owner] | [CONFIRM: date] |
| Q-7 | Who can run each mitigation, and is each reversible? Only the DLQ purge is stated (permanent). Is the design-doc rollback in RB-1 meant to apply to this alert? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-8 | Who owns this runbook, which paging tool pages oncall-primary, and where is the rota (the on-call doc was not pasted)? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-9 | DiskUsage80 is `severity: ticket` and was left out as not paging. Confirm that it needs no RB entry. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-10 | The RB-1 threshold (error ratio above 0.015) is copied from the alert config. It was not checked against SLO-1 (99.9% over 28d). Is it the team's paging policy? | [CONFIRM: owner] | [CONFIRM: date] |

## Handoff
To: [CONFIRM: next skill, e.g. tpm/release-readiness-check or sde/deploy-plan-and-release] · Carries: RB-1, RB-2, RB-3 · Open: [CONFIRM: command]; [CONFIRM: receiver]; [CONFIRM: order]; [CONFIRM: condition]; [CONFIRM: who can run it]; [CONFIRM: reversible?]; [CONFIRM: link]; [CONFIRM: what bad looks like]; [CONFIRM: name]; [CONFIRM: channel]; [CONFIRM: what shows recovery, and for how long it is watched]; [CONFIRM: SLO-n or FM-n]; [CONFIRM: user-facing effect]; [CONFIRM: user-facing effect; SLO-n or FM-n]; [CONFIRM: paging tool]; [CONFIRM: date]; [CONFIRM: owner]; [CONFIRM: next skill, e.g. tpm/release-readiness-check or sde/deploy-plan-and-release]

## Import target
Confluence — the service's runbook page.
