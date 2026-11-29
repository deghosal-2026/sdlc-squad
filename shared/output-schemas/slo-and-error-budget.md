# Output schema — SLOs and error budgets

Version: 0.1.3

Bound by: `sre/define-slos-and-error-budgets`. Other skills (design §Observability, deploy
plan rollback triggers, runbook, launch checklist) reference its `SLI-n` and `SLO-n` IDs;
they do not bind this schema.

## Canonical shape

```markdown
# SLOs and error budgets — [service / route]

Kit 0.1.3 · Skill [role/skill] · Schema slo-and-error-budget@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: YYYY-MM-DD · Data window: YYYY-MM-DD to YYYY-MM-DD · Source: [export]

## Scope
[What is covered (route, journey, users), what is out of scope, and what the data window
does not represent (traffic not yet live, for example).]

## SLIs
| ID | SLI | Good event | Valid event | Query (source) | Measured over the data window |
|---|---|---|---|---|---|

## SLOs
| ID | SLI | Target | Window | Target source | Measured attainment |
|---|---|---|---|---|---|

## Error budget
| SLO | Budget (fraction) | Budget (events, at the data window's volume) | Consumed in the data window | Remaining | Burn rate |
|---|---|---|---|---|---|

[Arithmetic written out under the table, from supplied numbers only.]

## Burn-rate alerts
| Alert | SLO | Long window | Short window | Burn-rate threshold | Action | Threshold source |
|---|---|---|---|---|---|---|

## Error-budget policy
| Budget state | Action | Who acts | Consulted |
|---|---|---|---|

## Not SLOs
[Zero-tolerance guardrails (no budget) and where they live instead: the deploy plan's
rollback triggers, the launch checklist.]

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|

## Handoff
To: [role/skill — e.g. sre/write-runbook-and-handoff, or sde/deploy-plan-and-release for rollback triggers] · Carries: [SLI-n / SLO-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
Confluence — the service's SLO page.
```

## Rules

- **An SLI is a ratio:** good events ÷ valid events, both named, with the query or export it
  is counted from, or `[CONFIRM: query]`.
- **Targets come from the user.** The *Target source* cell names who chose it or the input it
  came from; otherwise the target is `[CONFIRM: target]`. Measured attainment is shown beside
  the target, never substituted for it. No "industry standard" figure, ever.
- **Budget arithmetic is shown:** budget = (1 − target) × valid events; consumed = bad events
  ÷ budget; burn rate = observed bad fraction ÷ (1 − target). A budget in events states the
  volume it assumes.
- **Burn-rate thresholds and windows** come from the team's paging policy or are
  `[CONFIRM]`; the formula is written either way.
- **Zero tolerance is not an SLO.** A guardrail with threshold 0 has no budget; it is listed
  under *Not SLOs* with where it is enforced.
- **The policy names actions, not moods:** each budget state has an action, who acts, and who
  is consulted (SDM for capacity, per `shared/raci.md`).
- IDs follow `shared/system-conventions.md` §ID prefixes: this artifact mints `SLI-n` and
  `SLO-n`; it references `M-n`, `FM-n`, `EV-n`, `DB-n` verbatim and never mints them. Open
  questions are `Q-n`, numbered within the artifact.
- **Handoff.** The `## Handoff` line, immediately before the Import target, names the next
  skill (`usage/RELAY.md` transitions), the IDs it carries, and every distinct `[CONFIRM]`
  item in the artifact, verbatim — never silently dropped (`usage/RELAY.md`).
