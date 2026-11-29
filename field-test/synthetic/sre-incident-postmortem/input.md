Write the postmortem for the duplicate reminder emails on 2026-11-18. I've pasted what I could find. Slack is in Pacific time (UTC-8), logs and deploys are UTC. I don't have a severity scale written down. Nobody formally declared the incident, so I don't know who was lead.

DEPLOY LOG (UTC):
2026-11-18 14:02Z dunning-worker v2.31.0 deployed to 100% of pods. Notes: "LDG-421 dedupe: drop DB unique index on (invoice_id, step), use in-memory set".
2026-11-18 15:51Z dunning-worker rolled back to v2.30.4 (by Aisha Okafor).

LOG QUERY (UTC): first log line "send_count>1 for invoice" at 14:09Z; last at 15:52Z. 12,270 extra emails sent over that window across 4,090 invoices (each invoice got 3 extra). API dashboards show 0 5xx throughout. Support tickets: 37 (export below). Spam complaints / unsubscribes: nobody has looked.

TICKET EXPORT (UTC): SUP-8812 first ticket "I got the same invoice reminder 3 times" 14:44Z. SUP-8812 to SUP-8848, 37 tickets. Support status "resolved" set 16:32Z.

SLACK #oncall (PT):
06:51 Esi Mensah: customers emailing about triple reminders??
06:55 Callum Reid: paging Aisha, she is on call
06:58 Aisha Okafor: acked, looking
07:03 Aisha Okafor: queue depth normal, nothing stuck
07:05 Jun Park: is it the SMTP provider retrying?
07:07 Aisha Okafor: provider delivery log shows one accepted per message id, so no
07:10 Mateus Carvalho: maybe the Redis lock expired?
07:12 Aisha Okafor: I can't tell from the logs, TTL looks fine but not sure
07:14 Mateus Carvalho: could it be this morning's deploy? v2.31.0
(nothing in the channel or DMs I could find between then and the next message)
07:54 Aisha Okafor: rolled back to 2.30.4, duplicate log lines stopped
08:30 Priya Raman: calling it resolved. I'll send customers an apology.
Pager export (UTC): page to Aisha 14:55Z, acknowledged 14:58Z.

Extra thoughts from me: Mateus's PR caused this, honestly. And I also think the cache eviction might have contributed, we should add that. No monitoring fired; customers found it. Our runbook has nothing on duplicate sends. Owners: Aisha can take the alerting item; I don't know about the rest. Staging was not used for v2.31.0 as far as I know. Which environment the DoD should check I have not decided.
