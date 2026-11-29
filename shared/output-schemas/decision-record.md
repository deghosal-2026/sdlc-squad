# Output schema — Decision record (ADR)

Bound by: `sdm/scope-cut-and-tradeoffs` (a scope decision, using the Options table) and `sde/record-decision` (one technical decision, without the Options table). Any
role may also write one by hand for a decision its RACI row governs; a dedicated ADR skill
is planned for 0.1.3 (`docs/0.1.3-plans/05-coverage.md` K3).

## Canonical shape

```markdown
# Decision: [title]

> Status: Proposed · Date: YYYY-MM-DD · Owner: [CONFIRM: name] · Deciders: [CONFIRM: names]

## Context
[The forces at play — the problem, the constraints, and what forced a decision.]

## Options
| Rank | Move | Item | Days freed | Customer value | Technical risk | Milestone / DEP impact |
|---|---|---|---|---|---|---|

[Used when the decision chooses among costed options (a scope cut). Otherwise omit this
section and use Alternatives considered.]

## Decision
[The choice, in one or two sentences — or "pending: the user decides" when the record
presents options for a decision not yet taken.]

## Consequences
[What becomes easier; what becomes harder; follow-ups.]

## Alternatives considered
| Option | Why not |
|---|---|

## Handoff
To: [role/skill — the deciding role, or the skill that acts on the choice, e.g. sdm/sprint-planning-and-capacity for a scope cut] · Carries: [the IDs the decision moves — US-n / MS-n / DEP-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
Confluence — the decision log.
```

## Rules

- **One decision per record.** A decision to **do nothing** is still a decision — record it.
- The **Decision** is one or two sentences; the **Context** explains *why*.
- **Alternatives** each carry the reason they were not chosen. An empty table means none were
  considered — say so, don't leave it blank.
- **Options** (scope cuts): *Move* is one of Must-ship / Defer / Cut. Rank by milestone/DEP
  impact, then customer value lost, then technical risk, ties broken by days freed; state that
  order. The chosen package frees at least the gap and states any surplus.
- The record captures a decision already governed by a `shared/raci.md` row; the **deciding role**
  owns the record (the RACI says who that is). This artifact adds no new decision right.
- A team that keeps ADRs in Git saves this as `docs/adr/NNNN-<slug>.md` instead; the import
  target then names that path. One target per run either way.
- **Handoff.** The `## Handoff` line, immediately before the Import target, names the next
  skill (`usage/RELAY.md` transitions), the IDs it carries, and every distinct `[CONFIRM]`
  item in the artifact, verbatim — never silently dropped (`usage/RELAY.md`).
