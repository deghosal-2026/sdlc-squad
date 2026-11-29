---
name: scope-cut-and-tradeoffs
description: "Produces ranked scope options — must-ship, defer, cut — when committed work exceeds capacity or a date is fixed, each costed on days freed, customer value, technical risk and milestone/DEP-n impact, ending in a decision the user makes. Use when a sprint or milestone does not fit, or an SDM asks \"what do we cut\", \"we can't make the date\", or \"de-scope options\"."
metadata:
  role: sdm
  status: built
  created: 2026-11-22
  output-schema: shared/output-schemas/decision-record.md
---

# scope-cut-and-tradeoffs — ranked keep/defer/cut options

## What it produces

One decision record bound to `shared/output-schemas/decision-record.md`, using its
**Options** table: ranked scope options across three moves — **Must-ship** for the milestone /
**Defer** (to the next sprint, or past the milestone when the fixed constraint is a date) /
**Cut** (de-scope) — each costed on days freed, customer value, technical risk and
`MS-n` / `DEP-n` impact, plus the capacity arithmetic that made the cut necessary. The
Decision reads "pending: the user decides".

## RACI row

`Scope-cut options & costs` — **SDM A/R** (`shared/raci.md`); PMT C · TPM C · SDE C · UXD I · SRE — · SEC — · DAT —.

## Boundaries

- Prices the options; does not take the decision. The user decides.
- Does not recompute capacity. The gap comes from `sdm/sprint-planning-and-capacity`, or is
  `[CONFIRM: gap]`.
- Does not re-rank product value. The value order is PMT's (`pmt/prioritize-asks`); without
  it, customer-value cells are `[CONFIRM]`.
- Does not re-sequence milestones or dependencies. It names which `MS-n` / `DEP-n` moves;
  moving them is TPM's (`tpm/program-roadmap-and-deps`).

## Inputs required

- The current sprint commitment or milestone scope, with item sizes
- The capacity math that does not fit (from `sprint-planning-and-capacity` if run)
- What is fixed: the date, the milestone, or both
- PMT's value order, where it exists
- The program roadmap's `MS-n` / `DEP-n` rows the items touch, where they exist

## Clarifying questions when inputs are missing

Ask up to 3, then draft with `[CONFIRM]`:

1. What is actually fixed — the date, the scope, or neither?
2. Which items have downstream dependents (`DEP-n`) or half-run migrations?
3. What is PMT's value order?

## Steps

1. **Pin the fixed constraint.** Date, milestone, or both — the whole artifact bends around
   it. Stated in the Context, never implied.
2. **Restate the gap in capacity days.** From the sprint plan's arithmetic, written out, or
   `[CONFIRM: gap]` if no plan was run. A cut made without the gap stated is a guess with
   scissors.
3. **Generate options in exactly three moves.** Must-ship / Defer / Cut — every candidate
   item appears in exactly one. An item in two moves is a decision made twice, silently.
   Where the fixed constraint is a date, Defer means past the milestone.
4. **Cost each option.** Per item: customer value (which AC or north-star it touches),
   technical risk (half-built states, stranded migrations, what a half-run change leaves in
   the data), milestone impact (which `MS-n` / `DEP-n` moves, cross-checked with the
   roadmap, else `[CONFIRM: MS-n from the program roadmap]`). With no roadmap rows
   supplied, no `MS-n` or `DEP-n` is named in any impact cell — not as a guess, not before
   the `[CONFIRM]`.
5. **Count the days freed.** Per item, the net focus days its move frees (from the sprint
   plan's sizes, or `[CONFIRM: size]`).
   A consequence states only what the input supplies: never a schedule, sequence or date for
   kept work the input does not give (write "timing [CONFIRM]").
6. **Rank, with the order stated.** The Rank column follows the stated order exactly; a package
   that departs from it says so in the package, not by renumbering. By milestone / `DEP-n` impact, then customer value lost,
   then technical risk; ties broken by days freed. Say that order in the artifact — a rank
   without its basis is a preference.
7. **Present the package.** The recommended set, the days it frees written as a sum (at
   least the gap; any surplus stated), what it costs, and what survives it. The rejected
   packages go in Alternatives considered, each with its reason. The *Decision* reads
   "pending: the user decides". The user decides; SDM prices.
8. **Read-back pass.** No silent cuts; no "small" trim that is not in a move; every item in
   exactly one move; every moved item names all three costs or says which does not apply;
   days freed re-added and compared with the gap; each option says "short by N" or "over by N"
   against the gap; every statement about what a plan includes traces to the input or reads
   `[CONFIRM]`; a Rank that contradicts the stated order is moved, not explained. Plus: every number sourced or
   `[CONFIRM]`; ISO dates; owners and deciders are people or `[CONFIRM: owner]`; only the
   registered ID prefixes (`shared/system-conventions.md` §ID prefixes); every table per
   the Output skeleton.
9. **Hand over.** Emit the record ending with its Import-target block. Answer questions.
   Wait. Never auto-run the next role's skill.

## Output binding

`shared/output-schemas/decision-record.md` — a scope decision, using its **Options** table
(Rank · Move · Item · Days freed · Customer value · Technical risk · Milestone / DEP impact).

## Output skeleton

```markdown
# Decision: [title]

Kit 0.1.3 · Skill sdm/scope-cut-and-tradeoffs · Schema decision-record@0.1.3

> Status: Proposed · Date: YYYY-MM-DD · Owner: [CONFIRM: name] · Deciders: [CONFIRM: names]

## Context
[The fixed constraint; the gap in days, written out; the rank order used.]

## Options
| Rank | Move | Item | Days freed | Customer value | Technical risk | Milestone / DEP impact |
|---|---|---|---|---|---|---|

## Decision
pending: the user decides.

## Consequences
[What the recommended package makes easier; what it makes harder; follow-ups.]

## Alternatives considered
| Option | Why not |
|---|---|

## Handoff
To: [the PMT, who decides; then sdm/sprint-planning-and-capacity or tpm/program-roadmap-and-deps for the chosen moves] · Carries: [the US-n / MS-n / DEP-n the options move] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
Confluence — the decision log.
Also: the chosen option's moves update the Jira epic scope, by hand.
```

## Import target

Confluence — the decision log.
Also: the chosen option's moves update the Jira epic scope, by hand.

## Worked example

`tests/sdm/scope-cut-and-tradeoffs/fixture.md` — full input + expected artifact (synthetic).
Recorded run: `tests/results/run-2026-11-22-v0.1.0.md`.
