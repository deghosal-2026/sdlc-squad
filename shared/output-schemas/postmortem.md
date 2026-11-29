# Output schema — Postmortem (blameless)

Version: 0.1.3

Bound by: `sre/incident-postmortem`. The ops-health review, the RAID log and the runbook
reference its `INC-n`; they do not bind this schema.

## Canonical shape

```markdown
# Postmortem: INC-n — [what users saw, in a few words]

Kit 0.1.3 · Skill [role/skill] · Schema postmortem@0.1.3

> Status: Draft · Incident date: YYYY-MM-DD · Severity: [scale value or CONFIRM: severity] · Incident lead: [name or CONFIRM: name] · Last updated: YYYY-MM-DD · Blameless

## Summary
[Two or three sentences: what users experienced, for how long, how it was mitigated.]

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
[Hypotheses raised during the incident and what the record shows. One line each.]

## What went well
- [...]

## Where we got lucky
- [...]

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

## Rules

- **Blameless by rule.** No person is named as a cause, in any section. People appear only as
  responders (what they did, from the record). A factor is a system or process condition: a
  missing alert, a manual step, a behavior the software lacks.
- **Every timeline row has a source** (log, export, chat, ticket). Times carry their zone.
  Chat speculation is not evidence: it goes to *Checked and ruled out* with what the record
  shows, or to *Open questions*.
- **Durations are arithmetic** on timeline rows, from → to written out.
- **Impact uses supplied numbers only.** A measure the paste did not count is written
  `not measured` and becomes an open question or an action item, never an estimate.
- **Severity** comes from the team's scale or is `[CONFIRM: severity]`.
- **Action items** use the `T-n` task-table columns of
  `shared/output-schemas/technical-design-doc.md`, numbered within this artifact. *Serves*
  names the factor it addresses (`Factor #n`). Work another artifact already owns is
  referenced by that artifact and its ID, not re-minted.
- IDs follow `shared/system-conventions.md` §ID prefixes: this artifact mints `INC-n` and
  numbers `T-n` and `Q-n` within itself; it references `SLI-n`, `SLO-n`, `FM-n`, `RB-n`
  verbatim. A runbook entry it needs is proposed for `sre/write-runbook-and-handoff`, not
  minted here.
- **Handoff.** The `## Handoff` line, immediately before the Import target, names the next
  skill (`usage/RELAY.md` transitions), the IDs it carries, and every distinct `[CONFIRM]`
  item in the artifact, verbatim — never silently dropped (`usage/RELAY.md`).
