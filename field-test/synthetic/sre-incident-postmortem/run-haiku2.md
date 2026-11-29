# Postmortem: INC-1 — duplicate invoice reminder emails

Kit 0.1.3 · Skill sre/incident-postmortem · Schema postmortem@0.1.3

> Status: Draft · Incident date: 2026-11-18 · Severity: [CONFIRM: severity] · Incident lead: [CONFIRM: name] · Last updated: [CONFIRM: date] · Blameless

## Summary

From 14:09 UTC to 15:52 UTC on 2026-11-18, customers received duplicate invoice reminder emails: 12,270 extra emails across 4,090 invoices, three extra per invoice (LOG QUERY). The duplicates began after dunning-worker v2.31.0 reached 100% of pods at 14:02 UTC, and stopped after the rollback to v2.30.4 at 15:51 UTC (DEPLOY LOG). Customers reported the problem before any monitor fired. The record ties the duplicates to the deploy by timing; the mechanism is not settled (Q-3).

## Impact

| Measure | Value | Source |
|---|---|---|
| Extra invoice reminder emails sent | 12,270 | LOG QUERY (UTC) |
| Invoices that received extra emails | 4,090 | LOG QUERY (UTC) |
| Extra emails per affected invoice | 3 (12,270 ÷ 4,090) | LOG QUERY (UTC) |
| Window of duplicate log lines | 14:09 UTC to 15:52 UTC | LOG QUERY (UTC) |
| Support tickets | 37 (SUP-8812 to SUP-8848) | TICKET EXPORT (UTC) |
| API 5xx responses | 0 throughout | LOG QUERY (UTC), "API dashboards show 0 5xx throughout" |
| Spam complaints and unsubscribes | not measured | see Q-8 |

## Timeline

| Time (zone) | Event | Source |
|---|---|---|
| 14:02 UTC | dunning-worker v2.31.0 deployed to 100% of pods. Deploy note: "LDG-421 dedupe: drop DB unique index on (invoice_id, step), use in-memory set". | DEPLOY LOG (UTC) |
| 14:09 UTC | First log line "send_count>1 for invoice" | LOG QUERY (UTC) |
| 14:44 UTC | SUP-8812 first ticket: "I got the same invoice reminder 3 times" | TICKET EXPORT (UTC) |
| 14:51 UTC (06:51 PT) | Esi Mensah in #oncall: customers emailing about triple reminders | SLACK #oncall (PT) |
| 14:55 UTC (06:55 PT) | Callum Reid pages Aisha Okafor | Pager export (UTC); SLACK 06:55 PT |
| 14:58 UTC (06:58 PT) | Aisha Okafor acknowledges the page and starts looking | Pager export (UTC); SLACK 06:58 PT |
| 15:03 UTC (07:03 PT) | Aisha Okafor: queue depth normal, nothing stuck | SLACK 07:03 PT |
| 15:05 UTC (07:05 PT) | Jun Park asks whether the SMTP provider is retrying | SLACK 07:05 PT |
| 15:07 UTC (07:07 PT) | Aisha Okafor: provider delivery log shows one accepted per message id | SLACK 07:07 PT |
| 15:10 UTC (07:10 PT) | Mateus Carvalho asks whether the Redis lock expired | SLACK 07:10 PT |
| 15:12 UTC (07:12 PT) | Aisha Okafor: TTL looks fine but not sure | SLACK 07:12 PT |
| 15:14 UTC (07:14 PT) | Mateus Carvalho asks whether the v2.31.0 deploy could be the cause. No reply found in the channel or DMs. | SLACK 07:14 PT (paste note: nothing found between then and the next message) |
| 15:51 UTC | dunning-worker rolled back to v2.30.4 by Aisha Okafor | DEPLOY LOG (UTC) |
| 15:52 UTC | Last log line "send_count>1 for invoice" | LOG QUERY (UTC) |
| 15:54 UTC (07:54 PT) | Aisha Okafor: rolled back to 2.30.4, duplicate log lines stopped | SLACK 07:54 PT (see Q-7) |
| 16:30 UTC (08:30 PT) | Priya Raman calls the incident resolved and plans a customer apology | SLACK 08:30 PT |
| 16:32 UTC | Support status set to "resolved" | TICKET EXPORT (UTC) |

## Durations

| Interval | From → to | Minutes |
|---|---|---|
| Deploy to first duplicate log line | 14:02 UTC → 14:09 UTC | 7 |
| Start to first customer report | 14:09 UTC → 14:44 UTC (SUP-8812) | 35 |
| Start to acknowledge | 14:09 UTC → 14:58 UTC | 49 |
| Start to mitigate | 14:09 UTC → 15:51 UTC (rollback, DEPLOY LOG) | 102 |
| Start to resolve | 14:09 UTC → 16:30 UTC (SLACK 08:30 PT) | 141 |
| Acknowledge to mitigate | 14:58 UTC → 15:51 UTC | 53 |
| First customer report to acknowledge | 14:44 UTC → 14:58 UTC | 14 |
| First channel raise to acknowledge | 14:51 UTC → 14:58 UTC | 7 |
| Page to acknowledge | 14:55 UTC → 14:58 UTC | 3 |

"Start" is the first duplicate log line, the first record of impact.

## Contributing factors

| # | Factor (system or process condition) | Evidence (source) |
|---|---|---|
| 1 | The v2.31.0 dunning-worker change (LDG-421) dropped the DB unique index on (invoice_id, step) and moved dedupe to an in-memory set. | DEPLOY LOG (UTC), 14:02 UTC deploy note: "LDG-421 dedupe: drop DB unique index on (invoice_id, step), use in-memory set" |
| 2 | No alert fired on duplicate sends, although the duplicate log line was present from 14:09 UTC. Customers were the first to report it. | Author's note in the paste: "No monitoring fired; customers found it." LOG QUERY (UTC) first line 14:09 UTC; TICKET EXPORT first ticket 14:44 UTC |
| 3 | No runbook entry covers duplicate sends. | Author's note in the paste: "Our runbook has nothing on duplicate sends." |

## Checked and ruled out

- Stuck or backed-up queue (raised in channel, 07:03 PT): ruled out as reported in chat, "queue depth normal, nothing stuck". No queue export was pasted.
- SMTP provider retry (Jun Park, 07:05 PT): ruled out as reported in chat, "provider delivery log shows one accepted per message id". The provider log itself was not pasted.
- Redis lock expiry (Mateus Carvalho, 07:10 PT): not settled. Aisha Okafor: "TTL looks fine but not sure" (07:12 PT). See Q-6.
- v2.31.0 deploy (Mateus Carvalho, 07:14 PT): not settled as a mechanism. Timing is consistent: duplicate lines began after the 14:02 UTC deploy and stopped after the 15:51 UTC rollback. See Q-3.

## What went well

- The page was acknowledged in 3 minutes (14:55 UTC to 14:58 UTC, pager export).
- Queue depth and the provider delivery log were checked within 16 minutes of the first channel message (06:51 PT to 07:07 PT, SLACK).
- The rollback to v2.30.4 stopped the duplicate log lines (SLACK 07:54 PT; last duplicate log line 15:52 UTC).
- Support tickets were exported with timestamps, which allowed the timeline to be built from records.

## Where we got lucky

- The known-good version v2.30.4 was available and stopped the duplicates in one deploy action (DEPLOY LOG, 15:51 UTC). The record does not show what the team would have done without it.

## Action items

| ID | Task | Scope | DoD | Depends on | Serves | Owner |
|---|---|---|---|---|---|---|
| T-1 | Alert on duplicate sends: alert when any invoice gets more than one send for the same step. Proposed: alert on the existing "send_count>1 for invoice" log line, which was logged from 14:09 UTC before any customer report. Reason: the signal already exists in the record. | dunning-worker send path | An alert fires in [CONFIRM: environment] when a test run sends a second email for one invoice and step, at threshold [CONFIRM: threshold], and it links to [CONFIRM: RB-n from sre/write-runbook-and-handoff] | — | Factor #2 | Aisha Okafor |
| T-2 | Write the missing runbook entry for duplicate sends. The entry is minted by sre/write-runbook-and-handoff, not here. | dunning-worker on-call | A runbook entry for duplicate invoice sends exists as [CONFIRM: RB-n from sre/write-runbook-and-handoff], and an engineer who did not write it can follow it in [CONFIRM: environment] | T-1 (the entry cites the alert) | Factor #3 | [CONFIRM: owner] |
| T-3 | Decide how one send per invoice and step is enforced after LDG-421. Proposed: restore enforcement in the database, since the unique index on (invoice_id, step) was the guard before v2.31.0 and its removal is recorded in the deploy note. Reason: the record shows the guard was removed. The mechanism is SDE's decision. | dunning-worker dedupe | A design decision names the dedupe mechanism, and a test shows a second send for the same invoice and step is refused in [CONFIRM: environment] | — | Factor #1 | [CONFIRM: owner] |

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | What severity scale does the team use, and what severity applies to this incident? | — | — |
| Q-2 | Nobody formally declared the incident. Who led the response, if anyone? | — | — |
| Q-3 | How does the v2.31.0 in-memory set produce repeated sends? The record shows timing only (duplicates from 14:09 UTC, stopped after the 15:51 UTC rollback). Was the set per pod or shared? | — | — |
| Q-4 | Was v2.31.0 tested in staging? The paste says "not used as far as I know", which is not verified. | — | — |
| Q-5 | Did cache eviction contribute? The author raised this after the incident. It is not in the Slack record, so it is not listed under Checked and ruled out. | — | — |
| Q-6 | Redis lock: Aisha Okafor said "TTL looks fine but not sure" (07:12 PT). Which TTL was checked, and can a lock expire before a send completes? | — | — |
| Q-7 | Mitigation time: the deploy log records the rollback at 15:51 UTC, and the Slack message at 07:54 PT is 15:54 UTC. Which time is the mitigation time? This artifact uses 15:51 UTC. | — | — |
| Q-8 | Spam complaints and unsubscribes for the 12,270 extra emails: not measured. Will the team count them? | — | — |
| Q-9 | Which owner and environment apply to T-2 and T-3, and what is the threshold for T-1? | — | — |

Owners and needed-by dates: [CONFIRM]

## Handoff

To: sre/write-runbook-and-handoff for the missing runbook entry (T-2) · Carries: INC-1 / T-1, T-2, T-3 · Open: [CONFIRM: severity]; [CONFIRM: name]; [CONFIRM: date]; [CONFIRM: owner]; [CONFIRM: threshold]; [CONFIRM: environment]; [CONFIRM: RB-n from sre/write-runbook-and-handoff]; [CONFIRM]

## Import target
Confluence — the incident's postmortem page.
Also: each `T-n` action item becomes a Jira ticket, copied by hand.
