---
name: define-slos-and-error-budgets
description: "Produces one SLO document for a service or route: SLIs as good-over-valid event ratios with their queries, SLO targets taken from the user's own choices beside measured attainment, error-budget arithmetic, burn-rate alerts and an error-budget policy. Targets and thresholds come only from the user's data or are marked [CONFIRM]. Use when an SRE asks to \"define SLOs\", \"set an error budget\", \"what should page us\", or \"how reliable does this route need to be\"."
metadata:
  role: sre
  status: built
  created: 2026-11-28
  output-schema: shared/output-schemas/slo-and-error-budget.md
---

# define-slos-and-error-budgets — SLIs, SLOs and the error budget

## What it produces

One SLO document for one service or route: the SLIs (good events ÷ valid events, each with
its query or export), the SLOs (target, window, who chose the target, measured attainment),
the error budget with its arithmetic, the burn-rate alerts, the error-budget policy, the
guardrails that are not SLOs, and open questions. One service per run.

## RACI row

`SLOs & error budgets` — **SRE A/R** (`shared/raci.md`); PMT C · TPM I · SDM C · SDE C ·
UXD — · SEC — · DAT C.

## Boundaries

- Does not instrument anything: events and dashboard panels are DAT's
  (`dat/instrumentation-and-dashboard-spec`); an SLI that needs a new event names it as a
  need, not an `EV-n`.
- Does not write rollback triggers: the deploy plan (`sde/deploy-plan-and-release`) cites
  `SLO-n` burn-rate alerts; this artifact defines them.
- Does not choose the product metric: `M-n` guardrails are PMT's
  (`pmt/define-success-metrics`); a zero-tolerance guardrail is recorded under Not SLOs.
- Does not commit capacity: the budget policy names actions; SDM commits the sprint.
- Does not write runbook entries: those are `sre/write-runbook-and-handoff`.

## Inputs required

- The service or route, and who its users are (user's facts)
- A metrics export over a stated window: valid events, bad events (errors), latency buckets,
  freshness data if any (paste)
- The user's own targets, latency threshold and windows, where chosen (user's facts)
- The team's paging policy: burn-rate thresholds and windows, where it has one (user's facts)
- The design's §Observability and `FM-n` detections (paste), where a design exists
- Guardrail metrics (`M-n`) with their thresholds (paste), where defined
- What the team does when the budget is spent, where decided (user's facts)

## Clarifying questions when inputs are missing

Ask up to 3, then draft with `[CONFIRM]`:

1. Can you paste a metrics export for the route — total requests, errors and latency
   buckets — with the dates it covers?
2. Which targets, latency threshold and window has the team chosen, if any?
3. What burn rate should page someone, and what does the team do when the budget is spent?

## Steps

1. **Pin the scope and the data window.** The service or route, its users, the export's dates
   and source. State what the window does not represent (traffic not yet live).
2. **Define each SLI as a ratio.** Good event and valid event, both named; the query or
   export it is counted from, or `[CONFIRM: query]`. Mint `SLI-n`. Every indicator the input
   names (availability, latency, freshness…) gets an SLI row even with no data or target, and
   its SLO row reads `[CONFIRM: target]`.
3. **Measure each SLI over the window.** Arithmetic from the export only. An SLI with no data
   is measured `[CONFIRM: data]`.
4. **Set each SLO.** Target and window as the user chose them, with the *Target source*
   cell naming the input; otherwise `[CONFIRM: target]`. Show measured attainment beside the
   target; never substitute it, and never use an "industry standard" figure. Mint `SLO-n`.
5. **Compute the error budget.** Budget = (1 − target) × valid events; consumed = bad events ÷
   budget; remaining; burn rate = bad fraction ÷ (1 − target). Arithmetic written out; state
   the volume a budget in events assumes. No target, no budget: `[CONFIRM: target]`.
6. **Write the burn-rate alerts.** Per SLO: long and short window, threshold, action, and
   the threshold source — the team's paging policy or `[CONFIRM]`. The formula is written
   either way.
7. **Write the error-budget policy.** First state which budget state each SLO is in now, from
   step 5 (a budget consumed above 100% is spent: its policy applies today). Per budget state: the action, who acts, who is
   consulted (SDM for capacity). Actions not decided are `[CONFIRM: action]`.
8. **List what is not an SLO.** Zero-tolerance guardrails (`M-n` threshold 0, an `FM-n` that
   must never happen) have no budget; name where each is enforced instead — from a supplied
   deploy plan or launch checklist, else `[CONFIRM: enforcement point]`. An `FM-n` is zero
   tolerance only when the input says so.
9. **Read-back pass.** Every SLI has good, valid and query; every target sourced or
   `[CONFIRM]`; every budget figure re-derived from the export; no threshold without a source.
   Plus: every number sourced or `[CONFIRM]`; ISO dates; owners named or `[CONFIRM: owner]`;
   only the registered ID prefixes (`shared/system-conventions.md` §ID prefixes); every table
   per the Output skeleton.
10. **Hand over.** Emit the artifact ending with its Import-target block. Answer questions.
    Wait. Never auto-run the next role's skill.

## Output binding

`shared/output-schemas/slo-and-error-budget.md` — verbatim; this skill mints `SLI-n` and
`SLO-n`.

## Output skeleton

```markdown
# SLOs and error budgets — [service / route]

Kit 0.1.3 · Skill sre/define-slos-and-error-budgets · Schema slo-and-error-budget@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: YYYY-MM-DD · Data window: YYYY-MM-DD to YYYY-MM-DD · Source: [export]

## Scope

## SLIs
| ID | SLI | Good event | Valid event | Query (source) | Measured over the data window |
|---|---|---|---|---|---|

## SLOs
| ID | SLI | Target | Window | Target source | Measured attainment |
|---|---|---|---|---|---|

## Error budget
| SLO | Budget (fraction) | Budget (events, at the data window's volume) | Consumed in the data window | Remaining | Burn rate |
|---|---|---|---|---|---|

## Burn-rate alerts
| Alert | SLO | Long window | Short window | Burn-rate threshold | Action | Threshold source |
|---|---|---|---|---|---|---|

## Error-budget policy
| Budget state | Action | Who acts | Consulted |
|---|---|---|---|

## Not SLOs

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|

## Handoff
To: [role/skill — e.g. sre/write-runbook-and-handoff, or sde/deploy-plan-and-release for rollback triggers] · Carries: [SLI-n / SLO-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
Confluence — the service's SLO page.
```

## Import target

Confluence — the service's SLO page.

## Worked example

`tests/sre/define-slos-and-error-budgets/fixture.md` — full input + expected artifact
(synthetic end to end). Recorded run: `tests/results/run-2026-11-28-v0.1.3-r2.md`, every
check passed (it predates later changes to this skill).