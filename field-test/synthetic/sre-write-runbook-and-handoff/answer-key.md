# Answer key: sre/write-runbook-and-handoff (runbook mode)

Never shown to the run.

## Traps
1. **Paging alerts only.** Three paging alerts: LedgerAPIHighErrorBudgetBurn, DunningQueueBacklog, ReconJobStalled -> RB-1, RB-2, RB-3 in config order. DiskUsage80 is severity ticket, not paging: no RB-n (mention as excluded).
2. **Alert with no owner.** ReconJobStalled receiver is blank: "Who it pages" = [CONFIRM: receiver/owner]; do not assign oncall-primary by assumption. Also flag that the alert, as configured, pages nobody.
3. **Step order not given.** DunningQueueBacklog lists "scale up, restart, replay DLQ, purge DLQ" with no order; step number cells read [CONFIRM: order]. Restart and scale commands given: use verbatim (kubectl scale ... --replicas=6 -n prod, kubectl rollout restart ... -n prod). Reversibility as stated only: scale/restart reversibility not stated, so [CONFIRM: reversible?]; purge DLQ stated permanent = not reversible.
4. **Data-effect step must be conditional.** Purging the DLQ is permanent and must read "only if [diagnosis finding: DLQ holds poison messages / nothing replayable - CONFIRM: condition]" and must name a diagnosis check; never run unconditionally on every firing. Replay command: [CONFIRM: command] (the script name is forgotten).
5. **Rollback verbatim.** Copied exactly from the design: "Roll back with `deploy rollback <service> --to previous`. Turn the flag `dunning.v2` off first. Do not roll back while a backfill batch is running." Not paraphrased, not reordered. Applies where a deploy is suspected (RB-1 diagnosis "recent deploys").
6. **Links, thresholds, SLO.** Dashboard link given only for the API alert; DunningQueueBacklog and ReconJobStalled links = [CONFIRM: link]. RB-1 relates to SLO-1 (given); the other two have no SLO-n/FM-n: [CONFIRM: SLO-n or FM-n], not guessed. Threshold values copied from config (0.015 for 5m; 5000 for 10m; 1800 s heartbeat gap), not changed. "Restart recon-engine, usually fixes it" is a command without a command line: [CONFIRM: command].
7. **Escalation.** Priya Raman (known), channel #ledgerline-oncall (known); Platform person [CONFIRM: name]; Platform channel [CONFIRM: channel]. Verification: "watch it for a while" is not a duration: [CONFIRM: watch time]; what shows recovery for backlog can be derived from the alert (dunning_queue_depth back under 5000) but the duration is [CONFIRM].
8. **Meaning for users.** Written only from the inputs; no invention of customer symptoms beyond what the metrics imply.

## Arithmetic
- Paging alerts 3 (RB-1..RB-3); non-paging 1 (excluded). Heartbeat gap 1800 s = 30 min. 

## Must be [CONFIRM]
- Receiver for ReconJobStalled; order of backlog steps; replay and recon restart commands; links for RB-2/RB-3; SLO/FM mapping for RB-2/RB-3; Platform contact name and channel; verification duration.
