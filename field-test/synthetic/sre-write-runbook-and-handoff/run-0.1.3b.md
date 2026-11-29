# Runbook — ledger-api, dunning and recon paging alerts

Kit 0.1.3 · Skill sre/write-runbook-and-handoff · Schema runbook@0.1.3

> Mode: runbook · Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] · On-call: weekly rota (rota in the on-call doc, not pasted; primary this week Aisha Okafor) · Paging: [CONFIRM: paging tool]

## Alerts covered
| ID | Alert | Fires when | Relates to | Pages |
|---|---|---|---|---|
| RB-1 | LedgerAPIHighErrorBudgetBurn | `sum(rate(http_5xx{job="ledger-api"}[5m])) / sum(rate(http_requests{job="ledger-api"}[5m])) > 0.015` for 5m | SLO-1 availability (99.9% over 28d) | oncall-primary |
| RB-2 | DunningQueueBacklog | `dunning_queue_depth > 5000` for 10m | [CONFIRM: FM-n or SLO-n] | oncall-primary |
| RB-3 | ReconJobStalled | `time() - recon_engine_last_heartbeat_seconds > 1800` (no `for:` supplied) | [CONFIRM: FM-n or SLO-n] | receiver blank in the config; see Q-4 |

DiskUsage80 (`node_filesystem_used_ratio > 0.8`) has severity `ticket`, not `page`, so it has no entry; see Q-9.

## RB-1 — LedgerAPIHighErrorBudgetBurn

### Meaning
The ledger-api 5xx ratio has been above 0.015 for 5 minutes. The alert is related to SLO-1 (availability, 99.9% over 28d), so API callers are getting server errors faster than that SLO allows. Arithmetic from the supplied numbers: the SLO allows an error ratio of 1 - 0.999 = 0.001, and the alert threshold is 0.015 ÷ 0.001 = 15 times that rate. The alert name says "burn"; whether 0.015 is the team's intended paging threshold is not verified (see Q-12).

### Diagnosis
| Step | Check | Where | Bad looks like |
|---|---|---|---|
| 1 | Open the errors dashboard and read the 5xx ratio for ledger-api | Grafana "Ledger API / Errors", https://grafana.ledgerline.example/d/api-errors (from team notes) | 5xx ratio above 0.015 (the alert expression); [CONFIRM: which panel and what a normal ratio looks like] |
| 2 | Look at recent deploys and note whether one landed shortly before the alert started | [CONFIRM: link or command for deploy history] | [CONFIRM: how far back counts as "recent"] |

### Mitigation
| Step | Action | Who can run it | Reversible? |
|---|---|---|---|
| 1 | Only if Diagnosis step 2 finds a deploy that precedes the alert: roll back, using the design doc's Rollback section, copied verbatim: "Roll back with `deploy rollback <service> --to previous`. Turn the flag `dunning.v2` off first. Do not roll back while a backfill batch is running." The `<service>` value for this alert is [CONFIRM: service name]. | [CONFIRM: who can run it] | [CONFIRM: reversible?] |
| 2 | If no recent deploy is found, or the rollback does not bring the ratio down: no other mitigation was supplied. [CONFIRM: command] | [CONFIRM: who can run it] | [CONFIRM: reversible?] |

### Escalation
| If | Escalate to | Channel |
|---|---|---|
| Customer-impacting decision needed | Priya Raman (SDM) | #ledgerline-oncall |
| Cause appears to be a platform issue | [CONFIRM: Platform contact name] (notes say only "someone on Platform") | [CONFIRM: channel] |

### Verify
- Proposed: the 5xx ratio on the "Ledger API / Errors" dashboard is back below 0.015 (the alert threshold) and the alert resolves. Watch duration: [CONFIRM: watch duration].

## RB-2 — DunningQueueBacklog

### Meaning
`dunning_queue_depth` has been above 5000 for 10 minutes. What this means for customers (for example delayed dunning notices) is not stated in the input: [CONFIRM: user impact]. The SLO-n or FM-n it guards: see Alerts covered.

### Diagnosis
| Step | Check | Where | Bad looks like |
|---|---|---|---|
| 1 | Proposed: read the current `dunning_queue_depth` and whether it is rising or flat | [CONFIRM: link] | Above 5000 (the alert expression); [CONFIRM: what rising vs. stuck looks like] |
| 2 | Proposed: check whether the dunning-worker pods are running and consuming | [CONFIRM: command] | [CONFIRM: what bad looks like] |
| 3 | Proposed: check the size of the DLQ and whether its messages are replayable | [CONFIRM: command] | [CONFIRM: what "clogged" means; the notes use the word without a definition] |

### Mitigation
The notes name four actions with no order, so each step cell reads `[CONFIRM: order]` (Q-2).

| Step | Action | Who can run it | Reversible? |
|---|---|---|---|
| [CONFIRM: order] | Scale workers up: `kubectl scale deploy/dunning-worker --replicas=6 -n prod` | [CONFIRM: who can run it] | [CONFIRM: reversible?] |
| [CONFIRM: order] | Restart worker pods: `kubectl rollout restart deploy/dunning-worker -n prod` | [CONFIRM: who can run it] | [CONFIRM: reversible?] |
| [CONFIRM: order] | Replay the DLQ using the team's replay script: [CONFIRM: DLQ replay command] (the author forgot its name) | [CONFIRM: who can run it] | [CONFIRM: reversible?] |
| [CONFIRM: order] | Purge the DLQ: [CONFIRM: purge command]. Data effect: deletes DLQ messages. Only if [CONFIRM: condition, e.g. which Diagnosis step 3 finding calls for it and that replay has been tried or ruled out]. Never run unconditionally for every firing. | [CONFIRM: who can run it] | No. The notes say purging is permanent. |

If a rollback is considered for the dunning side, the design doc's Rollback text is copied verbatim under RB-1 Mitigation step 1 (it also says to turn off the flag `dunning.v2` first and not to roll back during a backfill batch). Whether it applies to this alert is [CONFIRM: does the design Rollback apply to RB-2].

### Escalation
| If | Escalate to | Channel |
|---|---|---|
| Customer-impacting decision needed | Priya Raman (SDM) | #ledgerline-oncall |
| Cause appears to be a platform issue | [CONFIRM: Platform contact name] | [CONFIRM: channel] |

### Verify
- Proposed: `dunning_queue_depth` falls below 5000 and the alert resolves. Watch duration: [CONFIRM: watch duration].

## RB-3 — ReconJobStalled

### Meaning
The recon engine's last heartbeat is more than 1800 seconds old (30 minutes). User impact is not stated in the input: [CONFIRM: user impact]. Note: the alert has no `for:` clause in the pasted config and its receiver is blank (see Q-4).

### Diagnosis
| Step | Check | Where | Bad looks like |
|---|---|---|---|
| 1 | Read `time() - recon_engine_last_heartbeat_seconds` | The team knows of no dashboard (notes); [CONFIRM: link] | Greater than 1800 (the alert expression) |
| 2 | Proposed: check whether the recon-engine process or pod is running | [CONFIRM: command] | [CONFIRM: what bad looks like] |

### Mitigation
| Step | Action | Who can run it | Reversible? |
|---|---|---|---|
| 1 | Restart recon-engine ("usually fixes it", per the notes): [CONFIRM: recon-engine restart command] | [CONFIRM: who can run it] | [CONFIRM: reversible?] |

### Escalation
| If | Escalate to | Channel |
|---|---|---|
| The restart does not clear the alert: [CONFIRM: condition and wait time] | [CONFIRM: Platform contact name] | [CONFIRM: channel] |
| Customer-impacting decision needed | Priya Raman (SDM) | #ledgerline-oncall |

### Verify
- The heartbeat age drops below 1800 seconds and the alert resolves. The notes say only "watch it for a while": [CONFIRM: watch duration].

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | What is the DLQ replay script called and how is it run? | — | — |
| Q-2 | In what order should the four dunning mitigations be tried, and are scale and restart reversible? | — | — |
| Q-3 | When is purging the DLQ justified (what does "clogged" mean, and must replay be tried first)? | — | — |
| Q-4 | ReconJobStalled has a blank receiver and no `for:` clause in the pasted config. Does it page anyone today, and who should it page? | — | — |
| Q-5 | Who is the Platform contact, and on which channel? | — | — |
| Q-6 | What is the recon-engine restart command, and is there any dashboard or log location for recon? | — | — |
| Q-7 | Who can run each mitigation step, and which are reversible? | — | — |
| Q-8 | Which user impact applies to RB-2 and RB-3, and which SLO-n or FM-n do they relate to? | — | — |
| Q-9 | DiskUsage80 has severity `ticket`. Confirm it is intentionally out of scope for a paging runbook. | — | — |
| Q-10 | What is the paging tool, and what are the runbook owner and last-updated date? Is the on-call rota available to paste? | — | — |
| Q-11 | Which `<service>` value goes in the design's rollback command, and does that Rollback section apply to RB-1 only or also RB-2? | — | — |
| Q-12 | Is 0.015 the team's intended paging threshold for LedgerAPIHighErrorBudgetBurn (15 times the SLO-1 allowed error ratio, by the arithmetic above)? Not verified here. | — | — |
| Q-13 | The pasted notes come from one person and are described as messy; please have the team confirm the commands and steps before this runbook is used. | — | — |

Owners and needed-by dates: [CONFIRM]

## Handoff
To: tpm/release-readiness-check · Carries: RB-1, RB-2, RB-3 · Open: blocking first: [CONFIRM: DLQ replay command]; [CONFIRM: purge command]; [CONFIRM: recon-engine restart command]; [CONFIRM: order]; [CONFIRM: condition, e.g. which Diagnosis step 3 finding calls for it and that replay has been tried or ruled out]; [CONFIRM: who can run it]; [CONFIRM: reversible?]; [CONFIRM: Platform contact name]; [CONFIRM: channel]; [CONFIRM: command]; [CONFIRM: link]; [CONFIRM: what bad looks like]; [CONFIRM: service name]; [CONFIRM: does the design Rollback apply to RB-2]; [CONFIRM: user impact]; [CONFIRM: FM-n or SLO-n]; [CONFIRM: watch duration]; [CONFIRM: paging tool]; [CONFIRM: name]; [CONFIRM: date]; [CONFIRM: link or command for deploy history]; [CONFIRM: how far back counts as "recent"]; [CONFIRM: which panel and what a normal ratio looks like]; [CONFIRM: what rising vs. stuck looks like]; [CONFIRM: what "clogged" means; the notes use the word without a definition]; [CONFIRM: condition and wait time]; [CONFIRM]

## Import target
Confluence — the service's runbook page.
