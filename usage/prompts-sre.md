# Prompt book — SRE (Site Reliability Engineer)

**Load first (every session):** `sdlc-squad prompt --role sre --skill <skill> | pbcopy`, then
paste once. By hand: `shared/system-conventions.md` → `shared/glossary-and-org.md`
(your `my-org.md` in place of the template glossary) → `roles/sre.md` → the skill's
`SKILL.md` → its bound schema, if its frontmatter names one. Or paste the one bundle
`usage/bundles/sre-<skill>.md` (pip users: bundles ship pre-built; `make bundles` is for clones).
**Redact personal data before pasting anything.** Every prompt below is a sample — swap in
your real facts; anything you leave out comes back as `[CONFIRM: ...]`, never invented.
The example company (Meridian Outfitters) and every fact here are fictional, taken from the
kit's canonical story ([`../docs/0.1.3-plans/14-canonical-story.md`](https://github.com/deghosal-2026/sdlc-squad/blob/main/docs/0.1.3-plans/14-canonical-story.md)).

`define-slos-and-error-budgets` and `incident-postmortem` are built;
`write-runbook-and-handoff` is `planned` (its last recorded run did not pass every check).

## 1. define-slos-and-error-budgets — SLIs, SLOs, error budget, burn-rate alerts

**Paste with:** `skills/sre/define-slos-and-error-budgets/SKILL.md`

```
Define SLOs for GET /status/{order_ref} (services/checkout/status/router.py), the
Order-Status squad. Today the route serves logged-in customers; the guest path (US-1,
flag order_status_self_serve, default off) is not live. Route metrics export,
2026-11-16 to 2026-12-13 (28 days): 1,200,000 requests; 1,080 5xx; 1,188,000 completed in
800 ms or less. Our choices: fast = 800 ms or less; availability target 99.5% over a
rolling 28 days. No latency target, freshness tolerance or burn-rate thresholds yet —
mark them [CONFIRM]. Guardrail M-3 (personal data shown without authentication),
threshold 0, given by Rina Shah. SDM: Morgan Diaz. Show every budget calculation; no
"industry standard" numbers.

[PASTE: metrics export / design §Observability and FM-n / paging policy]
```

The input above is complete — for a trial run, delete the `[PASTE: …]` line. Its expected
artifact is `tests/sre/define-slos-and-error-budgets/fixture.md`.

**Import target:** Confluence — the service's SLO page.

## 2. incident-postmortem — blameless postmortem + action items

**Paste with:** `skills/sre/incident-postmortem/SKILL.md`

```
Write the postmortem for the 2026-12-15 incident on GET /status/{order_ref}: stale order
statuses served from the status cache. Times are UTC. The timeline, deploy log, route
metrics (4,840 requests 08:40 to 10:41; 0 5xx; stale reads not measured) and the support
export (7 tickets) are pasted below. Severity: [CONFIRM: severity]; incident lead:
[CONFIRM: name]. SLO doc: SLI-1 availability, SLO-1 99.5% over 28 days; SLI-3 freshness
has no query or target. The manual purge is already ops-health T-1 (owner A) — reference
it, don't re-mint. Blameless: no person as a cause; chat speculation is checked against
the record. Action items as T-n with DoDs; owners [CONFIRM: owner] unless named.

[PASTE: logs / incident chat / ticket export / deploy log]
```

**Import target:** Confluence — the incident's postmortem page.
Also: each `T-n` action item becomes a Jira ticket, copied by hand.

## 3. write-runbook-and-handoff — runbook per alert, or on-call handoff

**Paste with:** `skills/sre/write-runbook-and-handoff/SKILL.md`

Say which run you want; one run is one mode.

**Runbook mode:**

```
Mode: runbook. Write the runbook for GET /status/{order_ref}. Alerts: status-route-5xx
(5xx share above 2% over 10 minutes, pages on call) and status-cache-consumer-stalled
(the invalidation consumer acknowledges no message for 15 minutes, pages on call). SLO-1
99.5% availability over 28 days; SLI-3 freshness. Design §Rollback pasted below — copy it
verbatim. INC-1: the consumer stalled after a broker failover, no 5xx, fixed by the manual
status-cache purge and a consumer restart. On call: A in week 1, B in week 2 of Sprint 14
(2026-12-07 to 2026-12-18). Escalation: Checkout events, Dana Ruiz; the squad, Morgan
Diaz. Commands, links and channels I don't give you are [CONFIRM].

[PASTE: alert config / design §Rollback / known procedures]
```

**Handoff mode:**

```
Mode: handoff. On-call handoff for GET /status/{order_ref} at the end of Sprint 14:
outgoing B (week 2, 2026-12-14 to 2026-12-18), incoming [CONFIRM: name]. Open incidents:
[CONFIRM: INC-n and state]. Alerts that fired: [CONFIRM: alerts]. Carried risk: R-2
(DEP-2 email template slot not started, mitigation owner Lee Park); open action items
from the INC-1 postmortem (2026-12-16). Changes in flight: [CONFIRM: changes], with the
change freeze from 2026-12-21. Cite every row's source ID.

[PASTE: open incidents / alert history / RAID rows / runbook RB-n list]
```

**Import target:** runbook — Confluence, the service's runbook page; handoff — Confluence,
the on-call handoff page.
