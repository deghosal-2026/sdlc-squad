# Postmortem: INC-1 — Customers received duplicate invoice reminder emails

Kit 0.1.3 · Skill sre/incident-postmortem · Schema postmortem@0.1.3

> Status: Draft · Incident date: 2026-11-18 · Severity: [CONFIRM: severity] · Incident lead: [CONFIRM: name] · Last updated: [CONFIRM: date] · Blameless

## Summary

From 14:09Z to 15:52Z on 2026-11-18, 4,090 invoices each received 3 extra reminder emails (12,270 extra emails). Customers reported it first (first ticket 14:44Z); on-call acknowledged the page at 14:58Z. The duplicates stopped after dunning-worker was rolled back from v2.31.0 to v2.30.4 at 15:51Z. Why v2.31.0 produced the duplicates is not yet established (see Q-5).

## Impact

| Measure | Value | Source |
|---|---|---|
| Extra emails sent | 12,270 | Log query (UTC), line "send_count>1 for invoice", 14:09Z to 15:52Z |
| Invoices affected | 4,090, each with 3 extra emails (4,090 × 3 = 12,270) | Log query (UTC) |
| Support tickets | 37 (SUP-8812 to SUP-8848) | Ticket export (UTC) |
| API 5xx | 0 throughout | API dashboards, as pasted by the user |
| Distinct customers affected | not measured | Not in the paste; invoices are counted, customers are not |
| Spam complaints / unsubscribes | not measured | User: "nobody has looked" (see Q-3) |

## Timeline

Slack #oncall times are Pacific (UTC-8) in the paste; they are converted here by adding 8 hours. All times below are UTC (Z).

| Time (zone) | Event | Source |
|---|---|---|
| 2026-11-18 14:02Z | dunning-worker v2.31.0 deployed to 100% of pods. Deploy notes: "LDG-421 dedupe: drop DB unique index on (invoice_id, step), use in-memory set" | Deploy log (UTC) |
| 2026-11-18 14:09Z | First log line "send_count>1 for invoice" | Log query (UTC) |
| 2026-11-18 14:44Z | First support ticket, SUP-8812: "I got the same invoice reminder 3 times" | Ticket export (UTC) |
| 2026-11-18 14:51Z | Esi Mensah in #oncall: customers emailing about triple reminders | Slack #oncall 06:51 PT |
| 2026-11-18 14:55Z | Page sent to Aisha Okafor (Callum Reid: "paging Aisha, she is on call") | Pager export (UTC); Slack #oncall 06:55 PT |
| 2026-11-18 14:58Z | Page acknowledged by Aisha Okafor | Pager export (UTC); Slack #oncall 06:58 PT |
| 2026-11-18 15:03Z | Aisha Okafor: queue depth normal, nothing stuck | Slack #oncall 07:03 PT |
| 2026-11-18 15:05Z | Jun Park asks whether the SMTP provider is retrying | Slack #oncall 07:05 PT |
| 2026-11-18 15:07Z | Aisha Okafor: provider delivery log shows one accepted per message id | Slack #oncall 07:07 PT |
| 2026-11-18 15:10Z | Mateus Carvalho asks whether the Redis lock expired | Slack #oncall 07:10 PT |
| 2026-11-18 15:12Z | Aisha Okafor: cannot tell from the logs; TTL looks fine but not sure | Slack #oncall 07:12 PT |
| 2026-11-18 15:14Z | Mateus Carvalho asks whether the cause is that morning's deploy, v2.31.0 | Slack #oncall 07:14 PT |
| 2026-11-18 15:14Z to 15:51Z | No messages found in the channel or DMs in this span | User statement; no record |
| 2026-11-18 15:51Z | dunning-worker rolled back to v2.30.4 (by Aisha Okafor) | Deploy log (UTC) |
| 2026-11-18 15:52Z | Last log line "send_count>1 for invoice" | Log query (UTC) |
| 2026-11-18 15:54Z | Aisha Okafor posts: rolled back to 2.30.4, duplicate log lines stopped | Slack #oncall 07:54 PT |
| 2026-11-18 16:30Z | Priya Raman: calling it resolved; will send customers an apology | Slack #oncall 08:30 PT |
| 2026-11-18 16:32Z | Support status "resolved" set | Ticket export (UTC) |

The deploy log gives the rollback at 15:51Z; the Slack post reporting it is at 15:54Z (see Q-8). The deploy log time is used for durations.

## Durations

"Start" is the first duplicate log line (14:09Z). "Mitigate" is the rollback deploy (15:51Z). "Resolve" is the 16:30Z call of resolved.

| Interval | From → to | Minutes |
|---|---|---|
| Start → acknowledge | 14:09Z → 14:58Z | 49 |
| Start → mitigate | 14:09Z → 15:51Z | 102 |
| Start → resolve | 14:09Z → 16:30Z | 141 |
| Acknowledge → mitigate | 14:58Z → 15:51Z | 53 |
| Deploy → start | 14:02Z → 14:09Z | 7 |
| Deploy → mitigate | 14:02Z → 15:51Z | 109 |
| Start → first customer ticket | 14:09Z → 14:44Z | 35 |
| First customer ticket → acknowledge | 14:44Z → 14:58Z | 14 |
| First raise in #oncall → acknowledge | 14:51Z → 14:58Z | 7 |
| Page → acknowledge | 14:55Z → 14:58Z | 3 |
| Deploy first named as a suspect → mitigate | 15:14Z → 15:51Z | 37 |
| Mitigate → last duplicate log line | 15:51Z → 15:52Z | 1 |

## Contributing factors

| # | Factor (system or process condition) | Evidence (source) |
|---|---|---|
| 1 | The duplicate-send guard changed in v2.31.0: the DB unique index on (invoice_id, step) was dropped and replaced by an in-memory set, so the database no longer rejects a second send for the same (invoice_id, step). The mechanism by which duplicates got through is not established. | Deploy log notes for v2.31.0 (14:02Z); first duplicate log line 14:09Z; last duplicate log line 15:52Z, one minute after the rollback at 15:51Z |
| 2 | No signal on duplicate sends found this before customers did. The "send_count>1 for invoice" line was being written from 14:09Z, 35 minutes before the first ticket; the user states no monitoring fired. The alert config was not supplied. | Log query (14:09Z); ticket export (14:44Z); user statement "No monitoring fired; customers found it"; [CONFIRM: alert config] |
| 3 | The runbook has no entry for duplicate sends, so the on-call engineer worked through hypotheses in chat (15:03Z to 15:14Z) without a documented first check. | User statement "Our runbook has nothing on duplicate sends"; the runbook itself was not supplied, [CONFIRM: runbook] |
| 4 | A change that removed a data-level guard reached 100% of pods in one deploy. Whether v2.31.0 passed any pre-production step is not recorded; the user believes staging was not used. | Deploy log ("deployed to 100% of pods"); user statement "Staging was not used for v2.31.0 as far as I know" |
| 5 | The incident was not formally declared, so no severity, incident lead or severity scale was recorded at the time. | User statement: "Nobody formally declared the incident", "I don't have a severity scale written down" |

## Checked and ruled out

- SMTP provider retrying (raised 15:05Z): Aisha Okafor reported at 15:07Z that the provider delivery log shows one accepted per message id. The provider log itself was not in the paste; this rests on the chat report.
- Stuck queue (checked 15:03Z): queue depth normal, nothing stuck, per Slack #oncall.
- Redis lock expired (raised 15:10Z): not settled. At 15:12Z the TTL "looks fine but not sure", and the logs did not decide it. Goes to Q-6.
- Deploy v2.31.0 (raised 15:14Z): duplicate log lines stopped after the rollback to v2.30.4 (last line 15:52Z). This shows the duplicates are tied to v2.31.0; it does not show the mechanism (Q-5).

## What went well

- The page was acknowledged 3 minutes after it was sent (14:55Z to 14:58Z).
- The SMTP-provider hypothesis was checked against the provider delivery log within 2 minutes of being raised (15:05Z to 15:07Z).
- Esi Mensah raised the customer reports in #oncall within 7 minutes of the on-call acknowledgement window opening (14:51Z), and Callum Reid paged the on-call engineer 4 minutes later (14:55Z).
- v2.30.4 was available to roll back to, and duplicate log lines stopped after the rollback.

## Where we got lucky

- Each invoice got 3 extra emails and the count did not grow past that over 103 minutes (14:09Z to 15:52Z). The record does not show what bounded it, so this was not a designed limit as far as the paste shows.
- API dashboards showed 0 5xx throughout, so the failure was invisible to API health checks. Detection depended on customers writing in.

## Action items

| ID | Task | Scope | DoD | Depends on | Serves | Owner |
|---|---|---|---|---|---|---|
| T-1 | Alert when a duplicate send is logged | A paging alert on the "send_count>1 for invoice" log line or its rate. The threshold is the team's paging policy. | Given a log line "send_count>1 for invoice" is written, when it crosses [CONFIRM: threshold], then on-call is paged; verified by someone other than the author in [CONFIRM: environment] | None | Factor #2 | Aisha Okafor (proposed by the user) |
| T-2 | Runbook entry for duplicate sends | Hand to `sre/write-runbook-and-handoff`, which mints the `RB-n`. Entry names where to look and what bad looks like, including the provider delivery log check and the deploy-history check. | Given the T-1 alert fires, when the on-call engineer opens its link, then it leads to a runbook entry [CONFIRM: RB-n from sre/write-runbook-and-handoff] that someone other than the author can follow | T-1 | Factor #3 | [CONFIRM: owner] |
| T-3 | Re-establish a guard against a second send for the same (invoice_id, step) | The LDG-421 dedupe intent, redone so that a duplicate send is prevented. How it is built is SDE's call. | Given two send attempts for the same (invoice_id, step), when both run, then only one email is sent; verified by someone other than the author in [CONFIRM: environment] | None | Factor #1 | [CONFIRM: owner] |
| T-4 | Staged rollout or pre-production check for changes to the send path | A release step that a change to the dunning send path must pass before 100% of pods. Which step is the team's decision. | Given a change that touches the dunning send path, when it is released, then it first runs in [CONFIRM: environment] and the result is recorded before 100% of pods | None | Factor #4 | [CONFIRM: owner] |
| T-5 | Write down a severity scale and how an incident is declared | A severity scale and a named way to declare an incident and its lead, linked from the on-call page. | Given an incident is raised in #oncall, when a responder follows the page, then a severity and a lead are recorded; the scale exists in writing and is linked from the on-call page | None | Factor #5 | [CONFIRM: owner] |

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | What severity does the team assign to this incident, and on which scale? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | Who was the incident lead? Nobody declared the incident, so none is recorded. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | How many spam complaints and unsubscribes followed the extra emails? Not measured. Who checks, and over which window? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | Is there any record (channel, DM, call notes) of 15:14Z to 15:51Z: when was the rollback decided and on what evidence? None was found. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | Why did the in-memory set in v2.31.0 let duplicates through, and why exactly 3 extra per invoice? The paste has no log or code showing the mechanism. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-6 | Did the Redis lock expire? Aisha Okafor could not tell from the logs at 15:12Z. Which log or export would settle it? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-7 | The user suggests cache eviction may have contributed. No log, export or chat message in the paste mentions it, so it is not listed as a factor. Is there a record? If one is supplied it can be added as a factor. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-8 | The deploy log gives the rollback at 15:51Z; the Slack post reporting it is at 15:54Z. Is the deploy log time the rollback time? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-9 | Was the DB unique index on (invoice_id, step) dropped in the database or only no longer relied on by v2.31.0, and is it present now? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-10 | Can you paste the alert config and the runbook in force? Factors #2 and #3 rest on your statements, not on those files. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-11 | Was the customer apology Priya Raman said she would send actually sent, and when? Not recorded. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-12 | Which environment should the action-item DoDs check? The user has not decided. | [CONFIRM: owner] | [CONFIRM: date] |

## Handoff

To: sdm/operational-health-review (reads INC-1 as evidence and the debt buffer for T-1 to T-5); sre/write-runbook-and-handoff (T-2, the missing runbook entry); TPM as a RAID candidate (the change reached 100% of pods with no recorded pre-production step, Factor #4) · Carries: INC-1 / T-1, T-2, T-3, T-4, T-5 · Open: [CONFIRM: severity] · [CONFIRM: name] · [CONFIRM: date] · [CONFIRM: owner] · [CONFIRM: environment] · [CONFIRM: threshold] · [CONFIRM: alert config] · [CONFIRM: runbook] · [CONFIRM: RB-n from sre/write-runbook-and-handoff]

## Import target
Confluence — the incident's postmortem page.
Also: each `T-n` action item becomes a Jira ticket, copied by hand.
