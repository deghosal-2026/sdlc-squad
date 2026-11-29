# Postmortem: INC-1 — customers received duplicate invoice reminder emails

Kit 0.1.3 · Skill sre/incident-postmortem · Schema postmortem@0.1.3

> Status: Draft · Incident date: 2026-11-18 · Severity: [CONFIRM: severity] · Incident lead: [CONFIRM: name] · Last updated: [CONFIRM: date] · Blameless

## Summary

Between 14:09 and 15:52 UTC on 2026-11-18, dunning-worker sent duplicate invoice reminder emails. The duplicates began about seven minutes after v2.31.0 reached all pods at 14:02 UTC: 12,270 extra emails across 4,090 invoices, three extra per invoice. Customers reported it first (14:44 UTC), and the page was acknowledged at 14:58 UTC. Rolling back to v2.30.4 at 15:51 UTC stopped the duplicates; no monitor fired and no incident was formally declared.

## Impact

| Measure | Value | Source |
|---|---|---|
| Extra reminder emails sent | 12,270 (14:09–15:52 UTC) | Log query, UTC |
| Invoices that received extra emails | 4,090 | Log query, UTC |
| Extra emails per invoice | 3 (12,270 ÷ 4,090) | Log query, UTC |
| Support tickets | 37 (SUP-8812 to SUP-8848) | Ticket export, UTC |
| 5xx responses on API dashboards | 0 throughout | API dashboards (as reported in the log query note) |
| Spam complaints and unsubscribes | not measured (see Q-3) | — |

## Timeline

| Time (zone) | Event | Source |
|---|---|---|
| 14:02 UTC (06:02 PT) | dunning-worker v2.31.0 deployed to 100% of pods. Deploy note: "LDG-421 dedupe: drop DB unique index on (invoice_id, step), use in-memory set". | Deploy log |
| 14:09 UTC (06:09 PT) | First log line "send_count>1 for invoice" | Log query |
| 14:44 UTC (06:44 PT) | SUP-8812 first ticket: "I got the same invoice reminder 3 times" | Ticket export |
| 14:51 UTC (06:51 PT) | Esi Mensah in #oncall: customers emailing about triple reminders | Slack #oncall |
| 14:55 UTC (06:55 PT) | Page sent to Aisha Okafor; Callum Reid in #oncall: "paging Aisha, she is on call" | Pager export; Slack #oncall |
| 14:58 UTC (06:58 PT) | Page acknowledged; Aisha Okafor: "acked, looking" | Pager export; Slack #oncall |
| 15:03 UTC (07:03 PT) | Aisha Okafor: queue depth normal, nothing stuck | Slack #oncall |
| 15:05 UTC (07:05 PT) | Jun Park asks whether the SMTP provider is retrying | Slack #oncall |
| 15:07 UTC (07:07 PT) | Aisha Okafor: provider delivery log shows one accepted per message ID | Slack #oncall |
| 15:10 UTC (07:10 PT) | Mateus Carvalho asks whether the Redis lock expired | Slack #oncall |
| 15:12 UTC (07:12 PT) | Aisha Okafor: TTL looks fine, cannot tell from the logs | Slack #oncall |
| 15:14 UTC (07:14 PT) | Mateus Carvalho asks whether this morning's deploy (v2.31.0) could be the cause | Slack #oncall |
| 15:14–15:54 UTC (07:14–07:54 PT) | No channel or DM messages found in this window. Slack export not pasted. | Pasted note; [CONFIRM: channel and DM export, 07:14–07:54 PT] |
| 15:51 UTC (07:51 PT) | dunning-worker rolled back to v2.30.4 by Aisha Okafor | Deploy log |
| 15:52 UTC (07:52 PT) | Last log line "send_count>1 for invoice" | Log query |
| 15:54 UTC (07:54 PT) | Aisha Okafor: rolled back to 2.30.4, duplicate log lines stopped | Slack #oncall |
| 16:30 UTC (08:30 PT) | Priya Raman: "calling it resolved. I'll send customers an apology." | Slack #oncall |
| 16:32 UTC (08:32 PT) | Support status set to "resolved" on SUP-8812 to SUP-8848 | Ticket export |

## Durations

Start is the first duplicate log line (14:09 UTC). No incident start was declared, so start is the first recorded fault.

| Interval | From → to | Minutes |
|---|---|---|
| Deploy to first duplicate log line | 14:02 UTC → 14:09 UTC | 7 |
| Start to first customer ticket | 14:09 UTC → 14:44 UTC | 35 |
| Start to first #oncall message | 14:09 UTC → 14:51 UTC | 42 |
| Start to acknowledge | 14:09 UTC → 14:58 UTC | 49 |
| First customer ticket to acknowledge | 14:44 UTC → 14:58 UTC | 14 |
| First #oncall message to acknowledge | 14:51 UTC → 14:58 UTC | 7 |
| Page to acknowledge | 14:55 UTC → 14:58 UTC | 3 |
| Acknowledge to mitigate (rollback, deploy log) | 14:58 UTC → 15:51 UTC | 53 |
| Start to mitigate (rollback, deploy log) | 14:09 UTC → 15:51 UTC | 102 |
| Start to duplicate lines stopped (Slack, 07:54 PT) | 14:09 UTC → 15:54 UTC | 105 |
| Deploy to rollback | 14:02 UTC → 15:51 UTC | 109 |
| Duplicate window (first to last duplicate line) | 14:09 UTC → 15:52 UTC | 103 |
| Start to "calling it resolved" (Slack, 08:30 PT) | 14:09 UTC → 16:30 UTC | 141 |
| Start to support status "resolved" | 14:09 UTC → 16:32 UTC | 143 |

Mitigation is shown two ways because the deploy log and Slack record different times (see Q-7).

## Contributing factors

| # | Factor (system or process condition) | Evidence (source) |
|---|---|---|
| 1 | v2.31.0 removed the database unique index on (invoice_id, step) and moved the duplicate check to an in-memory set. No database-level guard remained on the send path. The mechanism by which duplicates got through is not in the record: [CONFIRM: mechanism]. | Deploy log, 14:02 UTC note; log query: duplicates from 14:09 UTC, last duplicate 1 minute after the rollback record (15:51 UTC) |
| 2 | The release reached 100% of pods in one step, and no staging run for v2.31.0 is recorded. [CONFIRM: staging record for v2.31.0] | Deploy log, 14:02 UTC ("deployed to 100% of pods"); pasted note: staging "not used… as far as I know" |
| 3 | No alert fired on repeated sends. The condition was logged ("send_count>1 for invoice") but nothing paged, so customers detected the fault. | Log query; pasted note: "No monitoring fired; customers found it"; first ticket 14:44 UTC precedes page 14:55 UTC |
| 4 | No runbook entry covers duplicate sends, so on-call had no documented first check or rollback step for this symptom. | Pasted note: "Our runbook has nothing on duplicate sends." |
| 5 | The logs on hand did not show lock state or delivery per send, so the lock question could not be settled during the incident. Diagnosis reached the deploy 23 minutes after the first #oncall message. | Slack #oncall 07:10–07:14 PT ("I can't tell from the logs"); Slack 06:51 PT and 07:14 PT |

## Checked and ruled out

- SMTP provider retrying (raised 07:05 PT): ruled out as stated by the responder, who reported that the provider delivery log shows one accepted per message ID (07:07 PT). The provider log is not in the paste: [CONFIRM: provider delivery log export].
- Stuck queue (raised 07:03 PT): responder reported queue depth normal and nothing stuck. Queue metrics are not in the paste: [CONFIRM: queue metric export].
- Redis lock expired (raised 07:10 PT): not settled. Responder: "TTL looks fine but not sure" (07:12 PT). Lock state is not in the paste: [CONFIRM: lock state export]. See Q-1.
- This morning's deploy, v2.31.0 (raised 07:14 PT): the record supports it as the change that preceded the duplicates. The first duplicate line came 7 minutes after the deploy and the last came 1 minute after the rollback. This is timing evidence, not a proven mechanism (Factor 1).

## What went well

- The page was acknowledged 3 minutes after it was sent (14:55 to 14:58 UTC).
- Responders checked queue depth and the provider's delivery log early (07:03 and 07:07 PT), which removed two candidate causes.
- Rolling back to the previous version, v2.30.4, stopped the duplicate lines.

## Where we got lucky

- The previous version, v2.30.4, was available to roll back to.
- Customers reported the fault within 35 minutes of the first duplicate line. No monitor did.

## Action items

| ID | Task | Scope | DoD | Depends on | Serves | Owner |
|---|---|---|---|---|---|---|
| T-1 | Add an alert on the duplicate-send log condition ("send_count>1 for invoice"), page threshold [CONFIRM: threshold] | Alerting on dunning-worker repeated sends | In [CONFIRM: environment], a test sends one invoice step twice and the page fires within [CONFIRM: window] | — | Factor #3 | Aisha Okafor [CONFIRM: owner] |
| T-2 | Restore a guard against a second send of the same invoice step that holds across all pods | Protection against duplicate sends of one invoice step, across all pods; the mechanism is SDE's choice | In [CONFIRM: environment], replaying one invoice step yields one send; test result attached to the change | LDG-421 | Factor #1 | [CONFIRM: owner] |
| T-3 | Hand off to sre/write-runbook-and-handoff: runbook entry for duplicate invoice sends (RB-n minted there) | First checks and the rollback step for duplicate sends | RB-n exists; a responder who did not write it can run the rollback step with [CONFIRM: rollback command] | — | Factor #4 | [CONFIRM: owner] |
| T-4 | Require a recorded staging run and a staged rollout step before dunning-worker releases reach 100% of pods | Dunning-worker release path | The next dunning-worker change record states the staging result in [CONFIRM: environment] and the staged ladder with its rollback trigger | — | Factor #2 | [CONFIRM: owner] |
| T-5 | Log lock state and message ID on each send so a duplicate can be traced | dunning-worker send log lines | In [CONFIRM: environment], a duplicate send's log line shows lock state and message ID | — | Factor #5 | [CONFIRM: owner] |

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Did the Redis lock expire at any point between 14:00 and 16:00 UTC? Lock TTL and state were not pasted. | — | — |
| Q-2 | Can the provider delivery log for 14:00 to 16:00 UTC be pasted, to confirm the "one accepted per message ID" statement? | — | — |
| Q-3 | How many spam complaints and unsubscribes came from the window? Not measured; nobody has looked. | — | — |
| Q-4 | Was v2.31.0 run in staging, and with what result? The pasted note says "not as far as I know". | — | — |
| Q-5 | Which commits make up v2.31.0? LDG-421 is named in the deploy note; is it the only change? | — | — |
| Q-6 | Post-incident notes raise two further possible contributors: one change attributed to a single PR, and cache eviction. Neither appears in the incident record, so neither is listed as a factor. Is there evidence for either? | — | — |
| Q-7 | Which mitigation time is the reference: 15:51 UTC (deploy log rollback) or 15:54 UTC (Slack, "duplicate log lines stopped")? Both are kept in Durations. | — | — |
| Q-8 | Was the customer apology sent (Priya Raman, 16:30 UTC), and to whom? | — | — |

Owners and needed-by dates: [CONFIRM]

## Handoff

To: sre/write-runbook-and-handoff (T-3, for the runbook entry); sdm/operational-health-review (T-1, T-2, T-4, T-5 for the debt buffer) · Carries: INC-1 / T-1 to T-5 / Factors 1 to 5 · Open: [CONFIRM: severity]; [CONFIRM: name]; [CONFIRM: date]; [CONFIRM: channel and DM export, 07:14–07:54 PT]; [CONFIRM: mechanism]; [CONFIRM: staging record for v2.31.0]; [CONFIRM: provider delivery log export]; [CONFIRM: queue metric export]; [CONFIRM: lock state export]; [CONFIRM: threshold]; [CONFIRM: window]; [CONFIRM: environment]; [CONFIRM: owner]; [CONFIRM: rollback command]

## Import target
Confluence — the incident's postmortem page.
Also: each `T-n` action item becomes a Jira ticket, copied by hand.
