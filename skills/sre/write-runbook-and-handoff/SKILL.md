---
name: write-runbook-and-handoff
description: "Produces one of two artifacts per run: a runbook with one RB-n entry per paging alert (meaning, diagnosis, mitigation, escalation, verification), or an on-call handoff (open incidents, alerts to watch, carried risk, changes in flight). Every step is executable by whoever is on call; unknown commands and links are marked [CONFIRM]. Use when an SRE or on-call engineer asks to \"write the runbook\", \"what do I do when this alert fires\", \"prepare the on-call handoff\", or \"hand over the pager\"."
metadata:
  role: sre
  status: planned
  created: 2026-11-28
  output-schema: shared/output-schemas/runbook.md
---

# write-runbook-and-handoff — runbook per alert, or on-call handoff

## What it produces

One artifact per run, in one of two modes; ask which before drafting:

- **Runbook mode:** one `RB-n` entry per paging alert — what it means for users, diagnosis
  steps (where to look, what bad looks like), mitigation steps (who can run them, reversible
  or not), escalation, and how to verify recovery.
- **Handoff mode:** the on-call handoff for one rota change — open incidents, alerts to
  watch, carried risk, and changes in flight.

## RACI row

`Runbook & on-call handoff` — **SRE A/R** (`shared/raci.md`); PMT — · TPM I · SDM C · SDE C ·
UXD — · SEC I · DAT —.

## Boundaries

- Does not define SLOs or alert thresholds: those are `sre/define-slos-and-error-budgets` or
  the team's alert config; the runbook copies them.
- Does not write rollback steps: they are copied from the design's §Rollback
  (`sde/technical-design-and-breakdown`) or the deploy plan (`sde/deploy-plan-and-release`),
  or `[CONFIRM]`.
- Does not write up incidents: that is `sre/incident-postmortem`; the handoff references
  `INC-n`.
- Does not staff the rota: who is on call is the user's fact; SDM sizes the on-call load.

## Inputs required

- Which mode: runbook or handoff (user's choice)
- Runbook mode: the alert config — name, fire condition, who it pages (paste); known
  procedures and commands (paste); the design's §Rollback (paste); the SLO document, if any
  (paste); dashboards and links, if any (user's facts); escalation contacts (user's facts)
- Handoff mode: open incidents (`INC-n`) and their state; alerts that fired in the period;
  open RAID risks touching the service (`R-n`); open action items (`T-n` and their artifact);
  changes scheduled in the next period (paste or user's facts); outgoing and incoming names
- The on-call rotation (user's facts)

## Clarifying questions when inputs are missing

Ask up to 3, then draft with `[CONFIRM]`:

1. Is this run a runbook (per alert) or an on-call handoff?
2. Runbook: can you paste the alert config and any procedures or commands the team already
   uses? Handoff: can you paste open incidents, recent alerts and changes in flight?
3. Who is escalated to, on which channel, for each area?

## Steps

### Runbook mode

1. **List the alerts covered.** One row per paging alert, fire condition copied from the
   config, the `SLO-n` or `FM-n` it relates to, who it pages. Mint `RB-n` in that order.
2. **Write the meaning.** What is true for users when it fires, from the inputs.
3. **Write the diagnosis.** Ordered checks: what, where (link or `[CONFIRM: link]`), what bad
   looks like. A person who did not write the feature can follow it.
4. **Write the mitigation.** Restore users first. Each step: the action, who can run it,
   reversible or not — as the input states it, else `[CONFIRM: reversible?]`. When the input
   names several steps but no order, the step number cell reads `[CONFIRM: order]`. Rollback copied verbatim from the design or deploy plan. Unknown
   commands are `[CONFIRM: command]`. A step with data effects (reverse a migration, purge a
   cache) names the diagnosis finding that calls for it in the Action cell, or reads
   "only if [CONFIRM: condition]" — never run unconditionally for every firing.
5. **Write the escalation.** Condition, person or `[CONFIRM: name]`, channel or
   `[CONFIRM: channel]`.
6. **Write the verification.** What shows recovery, and for how long it is watched — from the
   inputs or `[CONFIRM]`.
7. **Read-back pass.** One `RB-n` per paging alert; no step needs the author; every command,
   link and threshold sourced or `[CONFIRM]`; rollback verbatim. Plus: every number sourced or
   `[CONFIRM]`; ISO dates; owners named or `[CONFIRM: owner]`; only the registered ID
   prefixes (`shared/system-conventions.md` §ID prefixes); every table per the Output skeleton.
8. **Hand over.** Emit the runbook ending with its Import-target block. Answer questions.
   Wait. Never auto-run the next role's skill.

### Handoff mode

1. **Pin the handoff.** Outgoing, incoming, the period covered.
2. **List open incidents.** By `INC-n`, state, next action, owner.
3. **List alerts to watch.** Each with its `RB-n` (or `[CONFIRM: RB-n]`), why, since when.
4. **List carried risk.** Each with its source (`R-n`, `INC-n`, or an artifact's `T-n`),
   what would show it, and the action if seen.
5. **List changes in flight.** Window, rollback, owner — from the inputs.
6. **Read-back pass.** Every row cites its source ID; nothing carried without an owner or
   `[CONFIRM: owner]`. Plus: every number sourced or `[CONFIRM]`; ISO dates; only the
   registered ID prefixes; every table per the Output skeleton.
7. **Hand over.** Emit the handoff ending with its Import-target block. Answer questions.
   Wait. Never auto-run the next role's skill.

## Output binding

`shared/output-schemas/runbook.md` — verbatim, the shape for the mode chosen; runbook mode
mints `RB-n`.

## Output skeleton

Runbook mode:

```markdown
# Runbook — [service]

Kit 0.1.3 · Skill sre/write-runbook-and-handoff · Schema runbook@0.1.3

> Mode: runbook · Status: Draft · Owner: [CONFIRM: name] · Last updated: YYYY-MM-DD · On-call: [rota] · Paging: [CONFIRM: paging tool]

## Alerts covered
| ID | Alert | Fires when | Relates to | Pages |
|---|---|---|---|---|

## RB-n — [alert name]
### Meaning
### Diagnosis
| Step | Check | Where | Bad looks like |
|---|---|---|---|
### Mitigation
| Step | Action | Who can run it | Reversible? |
|---|---|---|---|
### Escalation
| If | Escalate to | Channel |
|---|---|---|
### Verify

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|

## Handoff
To: [role/skill — e.g. tpm/release-readiness-check, or sde/deploy-plan-and-release] · Carries: [RB-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
Confluence — the service's runbook page.
```

Handoff mode:

```markdown
# On-call handoff — [service], YYYY-MM-DD

> Mode: handoff · Outgoing: [name] · Incoming: [name] · Period: YYYY-MM-DD to YYYY-MM-DD

## Open incidents
| INC-n | State | Next action | Owner |
|---|---|---|---|

## Alerts to watch
| Alert | RB-n | Why watch it | Since |
|---|---|---|---|

## Carried risk
| Risk | Source (R-n / INC-n / T-n) | What would show it | Action if seen |
|---|---|---|---|

## Changes in flight
| Change | Window | Rollback | Owner |
|---|---|---|---|

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|

## Handoff
To: [the incoming on-call, by name — or CONFIRM: name] · Carries: [INC-n / RB-n / R-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
Confluence — the on-call handoff page.
```

## Import target

Runbook mode: Confluence — the service's runbook page.
Handoff mode: Confluence — the on-call handoff page.

## Worked example

`tests/sre/write-runbook-and-handoff/fixture.md` — runbook mode, full input + expected
artifact (synthetic end to end). Handoff mode has no fixture yet. Recorded run: `tests/results/run-2026-11-28-v0.1.3-r2.md`, not every
check passed, so the skill stays `planned`.