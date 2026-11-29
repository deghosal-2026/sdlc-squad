# Runbook — ledger-api, dunning-worker, recon-engine

Kit 0.1.3 · Skill sre/write-runbook-and-handoff · Schema runbook@0.1.3

> Mode: runbook · Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] · On-call: weekly rota in the on-call doc, not pasted; primary this week Aisha Okafor (per user) · Paging: [CONFIRM: paging tool]

## Alerts covered
| ID | Alert | Fires when | Relates to | Pages |
|---|---|---|---|---|
| RB-1 | LedgerAPIHighErrorBudgetBurn | `sum(rate(http_5xx{job="ledger-api"}[5m])) / sum(rate(http_requests{job="ledger-api"}[5m])) > 0.015` for 5m | SLO-1 (availability, 99.9% over 28d, per the alert config's related label) | oncall-primary |
| RB-2 | DunningQueueBacklog | `dunning_queue_depth > 5000` for 10m | [CONFIRM: SLO-n or FM-n] | oncall-primary |
| RB-3 | ReconJobStalled | `time() - recon_engine_last_heartbeat_seconds > 1800` (no `for:` in config) | [CONFIRM: SLO-n or FM-n] | [CONFIRM: receiver] (receiver is blank in config) |

## RB-1 — LedgerAPIHighErrorBudgetBurn

### Meaning
More than 1.5% of ledger-api requests return 5xx, sustained for 5 minutes. Requests to the ledger API are failing at that rate. [CONFIRM: customer impact]. Guards SLO-1.

### Diagnosis
| Step | Check | Where | Bad looks like |
|---|---|---|---|
| 1 | Check the error dashboard for the 5xx rate | Dashboard "Ledger API / Errors": https://grafana.ledgerline.example/d/api-errors | [CONFIRM: what bad looks like] |
| 2 | Look at recent deploys to ledger-api | [CONFIRM: link] | [CONFIRM: what bad looks like] |

### Mitigation
| Step | Action | Who can run it | Reversible? |
|---|---|---|---|
| 1 | [CONFIRM: command]. No mitigation is supplied for this alert. If Diagnosis step 2 finds a recent deploy, the design rollback in RB-2 applies only if [CONFIRM: service] is ledger-api. | [CONFIRM: name] | [CONFIRM: reversible?] |

### Escalation
| If | Escalate to | Channel |
|---|---|---|
| Customer-impacting decision | Priya Raman (SDM) | #ledgerline-oncall |
| Platform issue | [CONFIRM: name] (team notes: "someone on Platform") | [CONFIRM: channel] |

### Verify
- [CONFIRM: what shows recovery, and for how long it is watched]

## RB-2 — DunningQueueBacklog

### Meaning
`dunning_queue_depth` is above 5,000 for 10 minutes. [CONFIRM: customer impact]. Guards [CONFIRM: SLO-n or FM-n].

### Diagnosis
| Step | Check | Where | Bad looks like |
|---|---|---|---|
| 1 | Current dunning queue depth and whether workers are draining it | [CONFIRM: link] | Depth still above 5,000, the alert threshold |
| 2 | Whether the DLQ is clogged, before any purge | [CONFIRM: command] | [CONFIRM: what bad looks like] |

### Mitigation
| Step | Action | Who can run it | Reversible? |
|---|---|---|---|
| [CONFIRM: order] | Scale workers up: `kubectl scale deploy/dunning-worker --replicas=6 -n prod` | [CONFIRM: name] | [CONFIRM: reversible?] |
| [CONFIRM: order] | Restart worker pods: `kubectl rollout restart deploy/dunning-worker -n prod` | [CONFIRM: name] | [CONFIRM: reversible?] |
| [CONFIRM: order] | Replay the DLQ with [CONFIRM: script name], only if [CONFIRM: condition] | [CONFIRM: name] | [CONFIRM: reversible?] |
| [CONFIRM: order] | Purge the DLQ, only if [CONFIRM: condition]. Team notes say "if it's clogged" without defining it. | [CONFIRM: name] | No. Team notes say a DLQ purge is permanent. |
| [CONFIRM: order] | Rollback, copied verbatim from the design §Rollback: Roll back with `deploy rollback <service> --to previous`. Turn the flag `dunning.v2` off first. Do not roll back while a backfill batch is running. The service is not named in the paste: [CONFIRM: service]. | [CONFIRM: name] | [CONFIRM: reversible?] |

### Escalation
| If | Escalate to | Channel |
|---|---|---|
| Customer-impacting decision | Priya Raman (SDM) | #ledgerline-oncall |
| Platform issue | [CONFIRM: name] (team notes: "someone on Platform") | [CONFIRM: channel] |

### Verify
- [CONFIRM: what shows recovery, and for how long it is watched]

## RB-3 — ReconJobStalled

### Meaning
`recon_engine_last_heartbeat_seconds` is more than 1,800 seconds (30 minutes) old. The config has no `for:` clause, so the alert fires as soon as the expression is true. [CONFIRM: customer impact]. Guards [CONFIRM: SLO-n or FM-n].

### Diagnosis
| Step | Check | Where | Bad looks like |
|---|---|---|---|
| 1 | Heartbeat age of recon-engine | [CONFIRM: link] (team knows of no dashboard) | Age above 1,800 seconds |
| 2 | Whether recon-engine is running | [CONFIRM: command] | [CONFIRM: what bad looks like] |

### Mitigation
| Step | Action | Who can run it | Reversible? |
|---|---|---|---|
| 1 | Restart recon-engine (team notes: "usually fixes it"). Command: [CONFIRM: command] | [CONFIRM: name] | [CONFIRM: reversible?] |

### Escalation
| If | Escalate to | Channel |
|---|---|---|
| Customer-impacting decision | Priya Raman (SDM) | #ledgerline-oncall |
| Platform issue | [CONFIRM: name] (team notes: "someone on Platform") | [CONFIRM: channel] |

### Verify
- Team notes: "watch it for a while." [CONFIRM: what shows recovery, and for how long it is watched]

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | You asked for the dunning and recon alerts, but LedgerAPIHighErrorBudgetBurn also pages oncall-primary. RB-1 is drafted. Is it in scope? | — | — |
| Q-2 | LedgerAPIHighErrorBudgetBurn fires above a 1.5% (0.015) 5xx ratio. SLO-1 is 99.9% over 28 days, which allows 0.1% errors. Is 1.5% the intended paging threshold for SLO-1? | — | — |
| Q-3 | ReconJobStalled has a blank receiver. Who is paged for it? | — | — |
| Q-4 | The design §Rollback command uses `<service>`. Which service does that rollback cover? | — | — |
| Q-5 | What is the DLQ replay script called, and what counts as a "clogged" DLQ before a purge? | — | — |
| Q-6 | What is the name and channel for platform escalation? Team notes say "someone on Platform." | — | — |
| Q-7 | DiskUsage80 has severity ticket, not page, so no RB-n is drafted for it. Confirm it is out of scope. | — | — |
| Q-8 | Are there dashboards for dunning queue depth and the recon heartbeat? Team notes name none for recon. | — | — |

Owners and needed-by dates: [CONFIRM]

## Handoff
To: sde/deploy-plan-and-release (rollback triggers cite RB-n) · Carries: RB-1, RB-2, RB-3 · Open: [CONFIRM: receiver] · [CONFIRM: SLO-n or FM-n] · [CONFIRM: order] · [CONFIRM: condition] · [CONFIRM: service] · [CONFIRM: command] · [CONFIRM: script name] · [CONFIRM: what bad looks like] · [CONFIRM: link] · [CONFIRM: reversible?] · [CONFIRM: name] · [CONFIRM: channel] · [CONFIRM: what shows recovery, and for how long it is watched] · [CONFIRM: customer impact] · [CONFIRM: date] · [CONFIRM: paging tool]

## Import target
Confluence — the service's runbook page.
