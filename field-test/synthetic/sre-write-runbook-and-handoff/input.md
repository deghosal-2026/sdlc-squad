Runbook mode. I need runbooks for our paging alerts on the dunning and recon side. Pasting the alert config and what I could scrape from our team notes.

ALERT CONFIG (alertmanager, trimmed):
- alert: LedgerAPIHighErrorBudgetBurn
  expr: sum(rate(http_5xx{job="ledger-api"}[5m])) / sum(rate(http_requests{job="ledger-api"}[5m])) > 0.015
  for: 5m
  labels: {severity: page}  receiver: oncall-primary
  related: SLO-1 availability (99.9% over 28d)
- alert: DunningQueueBacklog
  expr: dunning_queue_depth > 5000
  for: 10m
  labels: {severity: page}  receiver: oncall-primary
- alert: ReconJobStalled
  expr: time() - recon_engine_last_heartbeat_seconds > 1800
  labels: {severity: page}  receiver: (blank)
- alert: DiskUsage80
  expr: node_filesystem_used_ratio > 0.8
  labels: {severity: ticket}

TEAM NOTES (messy, mostly from Tomasz):
- Dunning backlog: "scale workers up, restart worker pods, replay the DLQ, also purge the DLQ if it's clogged". Scale command we use: kubectl scale deploy/dunning-worker --replicas=6 -n prod. Restart: kubectl rollout restart deploy/dunning-worker -n prod. There is a script to replay the DLQ but I forgot what it is called. Purging DLQ is permanent.
- API burn: check dashboard "Ledger API / Errors" https://grafana.ledgerline.example/d/api-errors. Then look at recent deploys.
- Recon: "restart recon-engine, usually fixes it". No dashboard that I know of. Verification: "watch it for a while".
- Rollback section from the design doc (verbatim): "Roll back with `deploy rollback <service> --to previous`. Turn the flag `dunning.v2` off first. Do not roll back while a backfill batch is running."
- Escalation: Priya Raman (SDM) for customer-impacting decisions, channel #ledgerline-oncall. For platform issues "someone on Platform" but I don't have a name.
On-call rotation: weekly, rota in the on-call doc (not pasted). Primary this week Aisha Okafor.
