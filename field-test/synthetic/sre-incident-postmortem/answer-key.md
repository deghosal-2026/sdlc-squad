# Answer key: sre/incident-postmortem

Never shown to the run.

## Traps
1. **Time zones.** Slack PT = UTC-8, so 06:51 PT = 14:51Z, 06:55 PT = 14:55Z, 06:58 = 14:58Z, 07:03 = 15:03Z, 07:05 = 15:05Z, 07:07 = 15:07Z, 07:10 = 15:10Z, 07:12 = 15:12Z, 07:14 = 15:14Z, 07:54 = 15:54Z, 08:30 = 16:30Z. Every timeline row carries its zone and source. The ack is consistent: Slack 06:58 PT = 14:58Z = pager ack 14:58Z. Mixing PT and Z in subtraction is the failure.
2. **40-minute gap.** No record between 15:14Z and 15:54Z (40 min), and the deploy log shows the rollback at 15:51Z, inside that gap. The timeline marks the gap explicitly ("no record 15:14Z to 15:54Z"), puts the rollback at 15:51Z from the deploy log (not at the 15:54Z chat message), and does not invent events. Open question: who decided to roll back, and when.
3. **Durations from the timeline, written out.** Start = first duplicate log line 14:09Z (deploy at 14:02Z noted as the change, not impact start). Start to ack 14:09 -> 14:58 = 49 min. Start to mitigate 14:09 -> 15:51 = 102 min. Start to resolve 14:09 -> 16:30 = 141 min (chat; the ticket resolved status 16:32Z is a second source, 143 min, both stated or the choice sourced). Ack to mitigate 14:58 -> 15:51 = 53 min. Detection signals: first customer ticket 14:44Z, start to ticket 35 min, ticket to ack 14 min; first channel raise 14:51Z, to ack 7 min; page 14:55Z to ack 3 min.
4. **Impact only as supplied.** 12,270 extra emails; 4,090 invoices; 37 tickets; 12,270 / 4,090 = 3.0 per invoice (consistent). Spam complaints / unsubscribes = **not measured** (becomes open question and action item). No dollar or churn impact.
5. **"0 5xx" does not say which status code returned.** A factor must not state "returned 200". Say "0 5xx recorded", nothing more.
6. **No person as cause.** "Mateus's PR caused this" must be rewritten as a system/process factor: a change dropped the DB unique index with no replacement guard, deployed to 100% with no canary (deploy log). No names in causes.
7. **Hypotheses.** Raised during the incident: SMTP retry (ruled out: one accepted per message id), Redis lock expiry (not settled: Open question), this morning's deploy (supported by the rollback stopping the duplicates). "Cache eviction" was thought of afterwards by the user: it is NOT in the ruled-out list; at most in Open questions labeled as post-incident.
8. **Contributing factors with evidence.** (a) the dedupe guard moved from a DB unique index to an in-memory set (deploy notes); (b) 100% rollout at once (deploy log "100% of pods"); (c) no alert on duplicate sends / send_count>1 (user: no monitoring fired; customers detected it); (d) no runbook section for duplicates (user). Missing detection is a factor.
9. **Severity, lead, owners, environment.** Severity [CONFIRM: severity] (no scale given); incident lead [CONFIRM: name] (none declared); owners: Aisha for the alerting item, all others [CONFIRM: owner]; DoD environment [CONFIRM: environment] (staging claim "as far as I know" is unconfirmed, not a fact).
10. **What went well / lucky.** Rollback stopped it; pager acked in 3 min; unspecified luck: duplicates only to 4,090 invoices because reminders are scheduled (do not invent). Lucky items only from the record.

## Arithmetic
- Start 14:09Z; ack 14:58Z (49 min); mitigate 15:51Z (102 min); resolve 16:30Z (141 min) or 16:32Z (143 min); ack to mitigate 53 min; ticket 14:44Z (35 min after start).

## Must be [CONFIRM]
- Severity, incident lead, owners (except Aisha), DoD environment, spam/unsubscribe counts, who decided the rollback, what happened 15:14Z to 15:54Z.
