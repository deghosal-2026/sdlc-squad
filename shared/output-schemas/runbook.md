# Output schema — Runbook and on-call handoff

Version: 0.1.3

Bound by: `sre/write-runbook-and-handoff`. One run emits **one** of the two shapes below —
the runbook (per alert) or the on-call handoff — and names which. The deploy plan and the
launch checklist reference its `RB-n`; they do not bind this schema.

## Canonical shape — runbook

```markdown
# Runbook — [service]

Kit 0.1.3 · Skill [role/skill] · Schema runbook@0.1.3

> Mode: runbook · Status: Draft · Owner: [CONFIRM: name] · Last updated: YYYY-MM-DD · On-call: [rota or CONFIRM] · Paging: [tool or CONFIRM: paging tool]

## Alerts covered
| ID | Alert | Fires when | Relates to | Pages |
|---|---|---|---|---|

## RB-n — [alert name]

### Meaning
[What is true for users when this fires; the SLO-n or FM-n it guards.]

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
- [What shows the mitigation worked, and for how long it is watched.]

[One `## RB-n` block per alert, in the order of the Alerts covered table.]

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|

## Handoff
To: [role/skill — e.g. tpm/release-readiness-check, or sde/deploy-plan-and-release] · Carries: [RB-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
Confluence — the service's runbook page.
```

## Canonical shape — on-call handoff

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

## Rules

- **One mode per run.** The header's `Mode:` names it. A runbook and a handoff are two runs.
- **One `RB-n` per paging alert.** An alert with no entry is listed in *Open questions*.
- **Executable by whoever is on call.** Every diagnosis step names where to look and what bad
  looks like; every mitigation names who can run it and whether it is reversible. A command,
  link or dashboard not supplied is `[CONFIRM: command]` / `[CONFIRM: link]`, never invented.
- **Mitigation before root cause.** Steps restore users first; investigation follows.
- **Rollback steps are copied** from the design's §Rollback or the deploy plan, verbatim, or
  `[CONFIRM]`.
- **Escalation names people or `[CONFIRM: name]`**, never a bare team as if it were a person.
- **Handoff rows cite their source:** an incident by `INC-n`, a risk by `R-n`, an action item
  by its artifact and `T-n`, an alert by its `RB-n`.
- IDs follow `shared/system-conventions.md` §ID prefixes: the runbook mints `RB-n`; both modes
  reference `SLI-n`, `SLO-n`, `INC-n`, `FM-n`, `R-n` verbatim. Open questions are `Q-n`,
  numbered within the artifact.
- **Handoff.** The `## Handoff` line, immediately before the Import target, names the next
  skill (`usage/RELAY.md` transitions), the IDs it carries, and every distinct `[CONFIRM]`
  item in the artifact, verbatim — never silently dropped (`usage/RELAY.md`).
