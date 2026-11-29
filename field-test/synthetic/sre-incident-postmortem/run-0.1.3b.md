# Postmortem: INC-1 — Duplicate invoice reminder emails

Kit 0.1.3 · Skill sre/incident-postmortem · Schema postmortem@0.1.3

> Status: Draft · Incident date: 2026-11-18 · Severity: [CONFIRM: severity] · Incident lead: [CONFIRM: name] · Last updated: [CONFIRM: date] · Blameless

## Summary

After dunning-worker v2.31.0 was deployed to 100% of pods at 2026-11-18 14:02Z, invoice reminder emails were sent more than once: 12,270 extra emails across 4,090 invoices, with "send_count>1 for invoice" log lines from 14:09Z to 15:52Z. Customers reported it before any monitoring fired. It was mitigated by rolling back to v2.30.4 at 15:51Z, and the responders called it resolved at 16:30Z.

## Impact

| Measure | Value | Source |
|---|---|---|
| Extra reminder emails sent | 12,270 | Log query ("send_count>1 for invoice", 14:09Z to 15:52Z) |
| Invoices affected | 4,090 (3 extra emails each; 4,090 x 3 = 12,270) | Log query |
| Window of duplicate log lines | 2026-11-18 14:09Z to 2026-11-18 15:52Z | Log query |
| Support tickets | 37 (SUP-8812 to SUP-8848) | Ticket export |
| API 5xx responses | 0 throughout | API dashboards, as stated in the request |
| Distinct customers affected | not measured (counts are per invoice, not per customer) | see Q-2 |
| Spam complaints / unsubscribes | not measured ("nobody has looked") | see Q-2 |

## Timeline

Slack is Pacific time (UTC-8); each Slack time is converted to UTC and the original is shown in brackets.

| Time (zone) | Event | Source |
|---|---|---|
| 2026-11-18 14:02Z | dunning-worker v2.31.0 deployed to 100% of pods. Release note: "LDG-421 dedupe: drop DB unique index on (invoice_id, step), use in-memory set" | Deploy log |
| 2026-11-18 14:09Z | First "send_count>1 for invoice" log line | Log query |
| 2026-11-18 14:44Z | First support ticket, SUP-8812: "I got the same invoice reminder 3 times" | Ticket export |
| 2026-11-18 14:51Z (06:51 PT) | Esi Mensah raises in #oncall: customers emailing about triple reminders | Slack #oncall |
| 2026-11-18 14:55Z | Page sent to Aisha Okafor (Callum Reid: "paging Aisha, she is on call", 06:55 PT) | Pager export; Slack #oncall |
| 2026-11-18 14:58Z | Page acknowledged by Aisha Okafor (06:58 PT) | Pager export; Slack #oncall |
| 2026-11-18 15:03Z (07:03 PT) | Aisha Okafor: queue depth normal, nothing stuck | Slack #oncall |
| 2026-11-18 15:05Z (07:05 PT) | Jun Park asks whether the SMTP provider is retrying | Slack #oncall |
| 2026-11-18 15:07Z (07:07 PT) | Aisha Okafor: provider delivery log shows one accepted per message id | Slack #oncall |
| 2026-11-18 15:10Z (07:10 PT) | Mateus Carvalho asks whether the Redis lock expired | Slack #oncall |
| 2026-11-18 15:12Z (07:12 PT) | Aisha Okafor: cannot tell from the logs; TTL looks fine but not sure | Slack #oncall |
| 2026-11-18 15:14Z (07:14 PT) | Mateus Carvalho asks whether it is that morning's deploy, v2.31.0 | Slack #oncall |
| 2026-11-18 15:14Z to 15:54Z | No messages found in the channel or DMs (see Q-7) | Requester statement |
| 2026-11-18 15:51Z | dunning-worker rolled back to v2.30.4 by Aisha Okafor | Deploy log |
| 2026-11-18 15:52Z | Last "send_count>1 for invoice" log line | Log query |
| 2026-11-18 15:54Z (07:54 PT) | Aisha Okafor: rolled back to 2.30.4, duplicate log lines stopped | Slack #oncall |
| 2026-11-18 16:30Z (08:30 PT) | Priya Raman: calling it resolved; will send customers an apology | Slack #oncall |
| 2026-11-18 16:32Z | Support status set to "resolved" | Ticket export |

## Durations

Start is the first duplicate log line (14:09Z). Mitigate is the rollback time in the deploy log (15:51Z). Resolve is the "calling it resolved" message (16:30Z).

| Interval | From → to | Minutes |
|---|---|---|
| Deploy → first duplicate log line | 14:02Z → 14:09Z | 7 |
| Start → page sent | 14:09Z → 14:55Z | 46 |
| Start → acknowledge | 14:09Z → 14:58Z | 49 |
| Start → mitigate | 14:09Z → 15:51Z | 102 |
| Start → resolve | 14:09Z → 16:30Z | 141 |
| Start → resolve (support status) | 14:09Z → 16:32Z | 143 |
| Acknowledge → mitigate | 14:58Z → 15:51Z | 53 |
| Deploy → mitigate (rollback) | 14:02Z → 15:51Z | 109 |
| Start → first customer report (SUP-8812) | 14:09Z → 14:44Z | 35 |
| Start → first raise in #oncall | 14:09Z → 14:51Z | 42 |
| First customer report → acknowledge | 14:44Z → 14:58Z | 14 |
| First raise in #oncall → acknowledge | 14:51Z → 14:58Z | 7 |
| Page sent → acknowledge | 14:55Z → 14:58Z | 3 |
| Deploy hypothesis raised → mitigate | 15:14Z → 15:51Z | 37 |

## Contributing factors

| # | Factor (system or process condition) | Evidence (source) |
|---|---|---|
| 1 | v2.31.0 (LDG-421) replaced a database unique index on (invoice_id, step) with an in-memory set as the duplicate-send guard. The record does not show why the in-memory set did not prevent the duplicates (see Q-4). | Deploy log, 14:02Z release note; log query shows duplicates from 14:09Z, 7 minutes after the deploy, and ending 15:52Z, 1 minute after the rollback at 15:51Z |
| 2 | No signal alerted on duplicate sends. The "send_count>1 for invoice" log line was written from 14:09Z, but the first signal was a customer ticket at 14:44Z (35 minutes later). | Log query; ticket export; requester statement "No monitoring fired; customers found it" (alert config not pasted, see Q-9) |
| 3 | The runbook has no entry for duplicate sends. Responders worked through SMTP retry (15:05Z) and Redis lock (15:10Z) before the deploy was raised (15:14Z). | Requester statement "Our runbook has nothing on duplicate sends" (runbook not pasted, not verified, see Q-9); Slack #oncall |
| 4 | v2.31.0 went to 100% of pods; the pasted deploy log shows no earlier partial deployment, and no automatic check on duplicate sends is recorded. | Deploy log, 14:02Z |
| 5 | No incident was formally declared, so no severity or lead was assigned. | Requester statement "Nobody formally declared the incident" |

## Checked and ruled out

- SMTP provider retrying: ruled out by the responder; the provider delivery log shows one accepted per message id (Slack #oncall, 15:07Z). The provider log itself was not pasted.
- Stuck or backed-up queue: ruled out by the responder; queue depth normal, nothing stuck (Slack #oncall, 15:03Z). The queue metrics were not pasted.
- Redis lock expired: not settled. The responder could not tell from the logs, "TTL looks fine but not sure" (Slack #oncall, 15:12Z). See Q-5.
- The v2.31.0 deploy: raised at 15:14Z and not ruled out. Duplicate log lines began 7 minutes after the deploy and stopped within 1 minute of the rollback (deploy log, log query). The mechanism is open (Q-4).

## What went well

- The page was acknowledged 3 minutes after it was sent (pager export, 14:55Z to 14:58Z).
- The responder checked the queue and the provider delivery log within 9 minutes of acknowledging, which narrowed the search (Slack #oncall, 15:03Z and 15:07Z).
- A previous version (v2.30.4) was available, and the rollback stopped the duplicate log lines (deploy log, log query).
- The duplicate-send log line existed, so the extra sends could be counted exactly (log query).

## Where we got lucky

- The API dashboards show 0 5xx throughout, so the duplicates did not coincide with API errors (API dashboards, as stated in the request).
- Spam complaints and unsubscribes have not been looked at, so whether the team got lucky there is not known (see Q-2).

## Action items

| ID | Task | Scope | DoD | Depends on | Serves | Owner |
|---|---|---|---|---|---|---|
| T-1 | Alert when duplicate sends are logged. Proposed: alert on the existing "send_count>1 for invoice" log line, because it already identified every duplicate in this incident. | dunning-worker alerting | Given the "send_count>1 for invoice" line is logged [CONFIRM: threshold and window] times, when the window elapses, then the on-call is paged; verified with a test event in [CONFIRM: environment] (Q-10) | — | Factor #2 | Aisha Okafor (proposed by the requester) |
| T-2 | Restore a duplicate-send guard that holds across pods for (invoice_id, step). Proposed: re-instate the database unique index that v2.30.4 relied on, because the duplicates ran only while it was absent. How it is built is SDE's call. | dunning-worker send path | Given a reminder for an (invoice_id, step) has already been sent, when a second send for the same pair is attempted, including concurrently from a second pod, then only one email is sent; verified in [CONFIRM: environment] (Q-10) | LDG-421; Q-4 | Factor #1 | [CONFIRM: owner] |
| T-3 | Request a runbook entry for duplicate reminder sends, from `sre/write-runbook-and-handoff` (it mints the RB-n). | on-call runbook | Given a duplicate-send alert (T-1) fires, when the on-call opens the entry, then it names where to look and what "bad" looks like without the author; the RB-n is cited here | T-1 | Factor #3 | [CONFIRM: owner] |
| T-4 | Roll dunning-worker out to a subset of pods first. Proposed: promote to 100% only when the duplicate-send alert (T-1) is quiet, because this incident reached all pods at once. | dunning-worker deploy | Given a new dunning-worker version, when it is deployed, then it runs on a subset of pods first and is promoted only when [CONFIRM: promote criterion]; verified in [CONFIRM: environment] (Q-10) | T-1 | Factor #4 | [CONFIRM: owner] |
| T-5 | Write down a severity scale and a rule for declaring an incident and naming a lead. Proposed: declare when a page is acknowledged for a customer-facing symptom, because this incident had neither. | on-call process | Given a page for a customer-facing symptom is acknowledged, when the on-call follows the process, then an incident is declared with a severity from the written scale and a named lead; the scale is published at [CONFIRM: location] | — | Factor #5 | [CONFIRM: owner] |

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Before this page is shared, please remove customer names, emails, account IDs and hostnames from any further paste, including the full ticket export (`docs/EXPORTS.md` §Redaction); customers become P-1 … P-n. Only ticket IDs were pasted here. | — | — |
| Q-2 | How many distinct customers were affected (the counts are per invoice), and what are the spam complaints and unsubscribes for the window? Nobody has looked yet; which source holds them? | — | — |
| Q-3 | SUP-8812 says "3 times", while the log query says each invoice got 3 extra emails (4 in total). Which is right? | — | — |
| Q-4 | Why did the in-memory set not prevent duplicates, and why exactly 3 extra per invoice? The record does not say. Proposed: read the v2.31.0 change for LDG-421 and the send logs, because the factor is stated from timing only. | — | — |
| Q-5 | Is the Redis lock part of the send path, and what do its logs show for 14:09Z to 15:52Z? | — | — |
| Q-6 | The requester suspects cache eviction contributed. What log, export or record shows it? It is not listed as a factor without one, and it was not raised during the incident, so it is not in Checked and ruled out. | — | — |
| Q-7 | What happened between 15:14Z and 15:54Z? No messages were found in the channel or DMs. Who decided the rollback, and on what evidence? | — | — |
| Q-8 | Was staging used for v2.31.0? The requester believes not, "as far as I know". Which record shows it? | — | — |
| Q-9 | Please paste the alert config for dunning-worker and the runbook in force, to confirm that no alert and no runbook entry covered duplicate sends. | — | — |
| Q-10 | Which environment should the DoDs of T-1, T-2 and T-4 check? The requester has not decided. | — | — |

Owners and needed-by dates: [CONFIRM]

## Handoff

To: sre/write-runbook-and-handoff (runbook entry for duplicate sends, T-3); sdm/operational-health-review (T-1, T-2, T-4, T-5 as evidence and debt-buffer items) · Carries: INC-1 / T-1, T-2, T-3, T-4, T-5 · Open: [CONFIRM: severity], [CONFIRM: name], [CONFIRM: date], [CONFIRM: owner], [CONFIRM: environment], [CONFIRM: threshold and window], [CONFIRM: promote criterion], [CONFIRM: location], and Q-1 to Q-10

## Import target
Confluence — the incident's postmortem page.
Also: each `T-n` action item becomes a Jira ticket, copied by hand.
