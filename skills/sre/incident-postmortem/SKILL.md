---
name: incident-postmortem
description: "Produces one blameless postmortem for one incident from pasted logs, chat and ticket exports: summary, impact from supplied counts, a sourced timeline, computed durations, contributing factors as system and process conditions, what was checked and ruled out, what went well, and T-n action items with owners and DoDs. No person is named as a cause. Use when an SRE or on-call engineer asks to \"write the postmortem\", \"do the incident review\", \"what happened in that outage\", or \"turn this incident channel into a write-up\"."
metadata:
  role: sre
  status: built
  created: 2026-11-28
  output-schema: shared/output-schemas/postmortem.md
---

# incident-postmortem — blameless postmortem + action items

## What it produces

One postmortem for one incident, `INC-n`: summary, impact (supplied counts only), a timeline
with a source on every row, durations computed from it, contributing factors, hypotheses
checked and ruled out, what went well, where the team got lucky, `T-n` action items
(numbered within this artifact) and open questions. Blameless by rule.

## RACI row

`Incident response & postmortem` — **SRE A/R** (`shared/raci.md`); PMT I · TPM C · SDM C ·
SDE C · UXD — · SEC C · DAT —.

## Boundaries

- Does not run the incident: it writes it up from the record afterwards.
- Does not commit the action items: they enter a sprint through
  `sdm/sprint-planning-and-capacity`; the SDM's ops-health review
  (`sdm/operational-health-review`) reads the incident as evidence.
- Does not mint risks: a program-visible factor goes to TPM as a RAID candidate
  (`tpm/risk-raid-and-mitigations`); no `R-n` here.
- Does not write the runbook entry: a missing entry is an action item handed to
  `sre/write-runbook-and-handoff`, which mints `RB-n`.
- Does not design the fix: an action item names scope and DoD; how it is built is SDE's.

## Inputs required

- The incident's logs, chat transcript and ticket exports, with times and their zone (paste)
- Deploy and change history around the incident (paste)
- Counts of impact: requests, errors, tickets — as measured (paste)
- The team's severity scale, if it has one (user's facts)
- The SLO document and runbook in force, if any (paste)
- Proposed owners for action items, if known (user's facts)

## Clarifying questions when inputs are missing

Ask up to 3, then draft with `[CONFIRM]`:

1. Can you paste the logs, chat and ticket export for the incident, with times and their
   zone?
2. What was counted for impact — requests, errors, tickets — and over which window?
3. What severity scale does the team use, and who owns the follow-up items?

## Steps

0. **Redact first.** Never as a note outside the artifact: if the paste still carries personal data, add a `Q-n` inside the artifact asking the user to remove customer names, emails, account IDs and
   hostnames before pasting (`docs/EXPORTS.md` §Redaction); customers become P-1 … P-n.
   Responders keep the names or letters the team uses.
1. **Mint the incident.** `INC-n`, its date, severity from the team's scale or
   `[CONFIRM: severity]`, and the incident lead or `[CONFIRM: name]`.
2. **Build the timeline.** One row per event, time with its zone, a source per row. Nothing
   enters the timeline without a record behind it.
3. **Compute the durations.** Start → acknowledge, start → mitigate, start → resolve,
   acknowledge → mitigate; from → to written out; minutes from the timeline only. Also each
   detection signal the timeline records (first customer report, first raise in a channel)
   → acknowledge: every interval the timeline supports gets a row.
4. **State the impact.** Supplied counts with their source. A measure not counted is
   `not measured` and becomes an open question or an action item.
5. **Name the contributing factors.** System and process conditions, each with its evidence:
   the Evidence cell quotes a record line that states the condition. A condition inferred from
   one remark, or one another record line contradicts, goes to Open questions, not Factors.
   Never a person. A missing signal that would have detected it sooner is a factor.
6. **Rule out, with the record.** Each hypothesis raised in chat, and what the logs show; a
   hypothesis nothing settles goes to Open questions. Only hypotheses the record shows were
   raised during the incident; one the review thinks of afterwards is not listed here.
7. **Write what went well and where the team got lucky.** From the record, one line each.
8. **Draft the action items.** `T-n` in the design schema's T-table columns, numbered within
   this artifact; *Serves* names `Factor #n`; DoD checkable by someone else; owner a person
   or `[CONFIRM: owner]`. Work another artifact already owns is referenced there, not
   re-minted. A DoD names an environment only when the input does; otherwise
   `[CONFIRM: environment]`. A factor states a status code only when the record gives it
   ("0 5xx" does not say which code was returned).
9. **Read-back pass.** Every timeline row sourced, times with zone; durations re-derived; no
   person named as a cause anywhere; speculation never stated as a factor; every action item
   has owner and DoD and serves a factor. Plus: every number sourced or `[CONFIRM]`; ISO
   dates; owners named or `[CONFIRM: owner]`; only the registered ID prefixes
   (`shared/system-conventions.md` §ID prefixes); every table per the Output skeleton.
10. **Hand over.** Emit the postmortem ending with its Import-target block. Answer questions.
    Wait. Never auto-run the next role's skill.

## Output binding

`shared/output-schemas/postmortem.md` — verbatim; this skill mints `INC-n` and numbers `T-n`
and `Q-n` within the artifact. Action items use the `T-n` task-table columns of
`shared/output-schemas/technical-design-doc.md`.

## Output skeleton

```markdown
# Postmortem: INC-n — [what users saw]

Kit 0.1.3 · Skill sre/incident-postmortem · Schema postmortem@0.1.3

> Status: Draft · Incident date: YYYY-MM-DD · Severity: [CONFIRM: severity] · Incident lead: [CONFIRM: name] · Last updated: YYYY-MM-DD · Blameless

## Summary

## Impact
| Measure | Value | Source |
|---|---|---|

## Timeline
| Time (zone) | Event | Source |
|---|---|---|

## Durations
| Interval | From → to | Minutes |
|---|---|---|

## Contributing factors
| # | Factor (system or process condition) | Evidence (source) |
|---|---|---|

## Checked and ruled out

## What went well

## Where we got lucky

## Action items
| ID | Task | Scope | DoD | Depends on | Serves | Owner |
|---|---|---|---|---|---|---|

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|

## Handoff
To: [role/skill — e.g. sdm/operational-health-review, or sre/write-runbook-and-handoff for a missing runbook entry] · Carries: [INC-n / T-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
Confluence — the incident's postmortem page.
Also: each `T-n` action item becomes a Jira ticket, copied by hand.
```

## Import target

Confluence — the incident's postmortem page.
Also: each `T-n` action item becomes a Jira ticket, copied by hand.

## Worked example

`tests/sre/incident-postmortem/fixture.md` — full input + expected artifact (synthetic end to
end). Recorded run: `tests/results/run-2026-11-28-v0.1.3-r2.md`, every
check passed (it predates later changes to this skill).