# Output schema — Experiment design and read-back

Version: 0.1.3

Bound by: `dat/design-experiment-and-readback`, in two runs: a **design run** (before the
experiment starts) and a **read-back run** (after results are pasted). One artifact per run;
the run is named in the title. The PRD rollout, the deploy plan and the metrics block
reference its `EXP-n`; they do not bind this schema.

## Canonical shape — design run

```markdown
# Experiment design: EXP-1 [title]

Kit 0.1.3 · Skill [role/skill] · Schema experiment@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: YYYY-MM-DD ·
> Decider: [CONFIRM: name] · Run: design

## Decision this informs
[The product decision, in one sentence, and who takes it. Written before anything runs.]

## Hypothesis
**EXP-1:** If [change], then [M-n] will [direction] for [population], because [evidence].

## Metrics
| Role | Metric | Name (verbatim from the metrics block) | Unit of analysis | Baseline | Source |
|---|---|---|---|---|---|
| Primary | M-n | ... | ... | ... | ... |
| Guardrail | M-n | ... | ... | threshold: ... | ... |

## Design
| Field | Value | Source |
|---|---|---|
| Unit of randomization | ... | ... |
| Arms and split | ... | ... |
| Eligibility | ... | ... |
| Exposure mechanism | ... | ... |
| Start date | YYYY-MM-DD or [CONFIRM: start date] | ... |
| Planned analysis | ... | ... |

## Sample size
| Input | Value | Source |
|---|---|---|
| Baseline rate | ... | ... |
| Smallest effect worth acting on | ... | ... |
| Significance level | ... | ... |
| Power | ... | ... |
| Eligible units per arm per period | ... | ... |

Formula: [the formula used, named].
Computation: [every step written out, so a reader can re-run it].
Result: [n per arm] per arm, [total] in all; [duration as arithmetic on the traffic input].

## Stop rules
| Rule | Trigger | Action | Decider |
|---|---|---|---|

## Risks to validity
| Risk | Effect on the read-back | Mitigation or [CONFIRM] |
|---|---|---|

## Handoff
To: [role/skill — e.g. sde/deploy-plan-and-release for the split, then this skill's read-back run] · Carries: [EXP-n / M-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
Confluence — the experiment page for this initiative.
```

## Canonical shape — read-back run

```markdown
# Experiment read-back: EXP-1 [title]

> Status: Draft · Owner: [CONFIRM: name] · Last updated: YYYY-MM-DD ·
> Decider: [CONFIRM: name] · Run: read-back · Ran: YYYY-MM-DD to YYYY-MM-DD

## Results
| Metric | Arm | Units | Count | Rate | Source |
|---|---|---|---|---|---|

## Difference
| Metric | Control rate | Treatment rate | Absolute difference | Relative difference | Test and result | Source |
|---|---|---|---|---|---|---|

## Guardrails
| Metric | Threshold | Observed | Held? | Source |
|---|---|---|---|---|

## Validity checks
| Check | Expected | Observed | Pass? |
|---|---|---|---|

## What the data cannot say
[Labeled limits: no significance claim without the inputs, no extrapolation beyond the
population and period that ran.]

## Recommendation for the decider
[One or two sentences. A recommendation, never the decision: the decider named in the
header takes it.]

## Handoff
To: [role/skill — the PMT, who decides; pmt/define-success-metrics for the metrics block] · Carries: [EXP-n / M-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
Confluence — the experiment page for this initiative.
```

## Rules

- **Metrics are referenced, never minted.** Every metric is an `M-n` from the PMT's metrics
  block (`pmt/define-success-metrics`), named verbatim. A metric the experiment needs and the
  block lacks is listed as a proposal for the PMT, not numbered here.
- **Sample size comes from the user's own numbers.** Baseline, traffic, smallest effect,
  significance level and power are user-supplied. When any one is missing, the result is
  `[CONFIRM: sample size — needs the missing input]` and the formula is still shown. Never an
  "industry standard" effect size, baseline or duration.
- **The formula and its computation are written out** in the design run, step by step, so a
  reader can re-run the arithmetic.
- **No significance claim without the numbers to compute it.** The read-back states a test
  result only when the pasted results carry the counts per arm (or the test output itself),
  and names the test. Otherwise the Test and result cell is `[CONFIRM: test inputs]` and the
  difference is described, not tested.
- **Stop rules are fixed before the start.** A guardrail breach stops the experiment at once;
  the primary metric is read at the planned sample size, not on a peek.
- **The read-back recommends; the decider decides.** The Recommendation section never says
  "ship" or "kill" as a decision taken.
- Dates ISO `YYYY-MM-DD`; owners and deciders named or `[CONFIRM: owner]`.
- IDs follow `shared/system-conventions.md` §ID prefixes: this artifact mints `EXP-n` and
  references `M-n`, `REQ-n`, `MS-n` and `DEP-n` verbatim.
- **Handoff.** The `## Handoff` line, immediately before the Import target, names the next
  skill (`usage/RELAY.md` transitions), the IDs it carries, and every distinct `[CONFIRM]`
  item in the artifact, verbatim — never silently dropped (`usage/RELAY.md`).
