---
name: design-experiment-and-readback
description: "Produces either an experiment design (EXP-n hypothesis, primary and guardrail metrics referenced from the PMT's M-n, randomization unit and split, a sample size computed from the user's own baseline and traffic with the formula shown, fixed stop rules, risks to validity) or a read-back of pasted results (rates per arm, difference, guardrails, validity checks, no significance claim without the numbers to compute it) — one artifact per run. Use when someone asks to \"design an A/B test\", \"how many users do we need\", \"set up the experiment for this flag\", or \"read back these experiment results\"."
metadata:
  role: dat
  status: built
  created: 2026-11-28
  output-schema: shared/output-schemas/experiment.md
---

# design-experiment-and-readback — experiment design or results read-back

## What it produces

One artifact per run, in one of two runs, bound to `shared/output-schemas/experiment.md`.
Ask which run before drafting.

- **Design run** — an `EXP-n` design: the decision it informs, the hypothesis, primary and
  guardrail metrics (`M-n`, verbatim), randomization unit and split, a sample size from the
  user's own numbers with its formula and computation shown, stop rules, and risks to
  validity.
- **Read-back run** — a read-back of pasted results for that `EXP-n`: counts and rates per
  arm, the difference, guardrails held or breached, validity checks, what the data cannot
  say, and a recommendation for the named decider.

## RACI row

`Experiment design & read-back` — **DAT A/R** (`shared/raci.md`); PMT C · TPM — · SDM I · SDE C · UXD C · SRE — · SEC I.

## Boundaries

- Never chooses which metric matters or sets its target: metrics and guardrail thresholds are
  the PMT's (`pmt/define-success-metrics`). A missing metric is a proposal for the PMT.
- Never takes the product decision: the read-back recommends, the PMT decides.
- Does not specify the events behind the metrics — that is
  `dat/instrumentation-and-dashboard-spec`.
- Does not author the flag ramp or deploy steps — that is `sde/deploy-plan-and-release`; the
  design names the split, the deploy plan carries it.

## Inputs required

- Which run: design or read-back (user's choice)
- The decision the experiment informs, and who decides (user's own facts)
- The metrics block: `M-n` names, definitions, baselines and guardrail thresholds (paste)
- Design run: the baseline rate and traffic per period for the unit of randomization; the
  smallest effect worth acting on, significance level and power (user's own numbers, or
  `[CONFIRM]`); the flag or mechanism that splits the arms; start date
- Read-back run: pasted results per arm (counts and units, or the test output), run dates,
  and the design run's artifact (paste-shaped, redacted)

## Clarifying questions when inputs are missing

Ask up to 3, then draft with `[CONFIRM]`:

1. Which run is this — a design before launch, or a read-back of results you have — and
   what decision does it inform, decided by whom?
2. (Design) What are the baseline rate and the traffic per period for the unit you will
   randomize, and what smallest effect, significance level and power do you want? I do not
   propose them.
3. (Read-back) Can you paste the counts and units per arm (or the test output), the run dates,
   and the design this experiment ran under?

## Steps

0. **Redact first.** Never as a note outside the artifact: if the paste still carries personal data, add a `Q-n` inside the artifact asking the user to remove customer names, emails, account IDs and order
   numbers before pasting results (`docs/EXPORTS.md` §Redaction).

### Design run

1. **Pin the decision.** State the product decision and its decider before any metric. An
   experiment with no decision behind it is a report waiting to be argued over.
2. **Write the hypothesis.** One `EXP-n`: "If [change], then [M-n] will [direction] for
   [population], because [evidence]", the evidence cited from the input.
3. **Reference the metrics.** One primary `M-n` and every guardrail `M-n`, names verbatim
   from the metrics block, each with its unit of analysis, baseline or threshold and source.
   The *Source* cell names where the metric is measured (an export, an `EV-n`, a query), not
   who set its threshold; a metric with no measured source is `[CONFIRM: source]`.
   A metric that cannot differ between arms (it exists in one arm only) is a diagnostic, and
   says so.
4. **Fix the design.** Unit of randomization, arms and split, eligibility, the exposure
   mechanism (flag or otherwise), start date, and the planned analysis — each sourced or
   `[CONFIRM]`.
5. **Compute the sample size.** For two proportions use n per arm = (z₁₋α/₂ + z₁₋β)² ×
   [p1(1−p1) + p2(1−p2)] / (p1 − p2)², unless the user names another formula; name it; list every input with its source; write the
   computation step by step, using the same z-values you state (same precision) and rounding
   n up from that result; give n per arm, the total, and the duration as arithmetic on
   the traffic input. Any input missing → `[CONFIRM: sample size — needs the missing input]`, formula
   still shown.
6. **Set stop rules.** A guardrail breach stops at once; the primary metric is read at the
   planned sample size, not on a peek; each rule names its action and decider.
7. **List risks to validity.** Interference between units, attribution lag, seasonality
   against the baseline period, dependencies that gate exposure, and any change-freeze
   conflict — each with its effect and a mitigation or `[CONFIRM]`.
8. **Read-back pass.** Every `M-n` verbatim; no target, effect size or threshold proposed; the
   sample-size arithmetic re-run; plus: every number sourced or `[CONFIRM]`; ISO dates;
   owners named or `[CONFIRM: owner]`; only the registered ID prefixes
   (`shared/system-conventions.md` §ID prefixes); every table per the Output skeleton.
9. **Hand over.** Emit the design ending with its Import-target block. Answer questions.
   Wait. Never auto-run the read-back run or the next role's skill.

### Read-back run

1. **Counts from the paste only.** Per metric and arm: units, count and rate, each traced to
   the paste.
2. **State the difference.** Absolute and relative, as arithmetic on the rates. Name the test
   and its result only when the paste carries the inputs to compute it or the test output;
   otherwise `[CONFIRM: test inputs]`.
3. **Check guardrails.** Each guardrail `M-n` against its threshold: observed, held or
   breached.
4. **Check validity.** Split ratio against the planned split, the sample reached against the
   design's n, and the run dates against the plan.
5. **State what the data cannot say** as a labeled section: no extrapolation beyond the
   population and period that ran.
6. **Recommend.** One or two sentences for the named decider; never a decision taken.
7. **Read-back pass.** Every count traces to the paste; every rate re-computed; no
   significance claim without its inputs; plus: every number sourced or `[CONFIRM]`; ISO
   dates; owners named or `[CONFIRM: owner]`; only the registered ID prefixes; every table
   per the Output skeleton.
8. **Hand over.** Emit the read-back ending with its Import-target block. Answer questions.
   Wait. Never auto-run the next role's skill.

## Output binding

`shared/output-schemas/experiment.md` — the design-run and read-back-run shapes, verbatim.
This skill mints `EXP-n`; it references `M-n` from `pmt/define-success-metrics`.

## Output skeleton

Design run:

| Role | Metric | Name (verbatim from the metrics block) | Unit of analysis | Baseline | Source |
|---|---|---|---|---|---|

| Field | Value | Source |
|---|---|---|

| Input | Value | Source |
|---|---|---|

| Rule | Trigger | Action | Decider |
|---|---|---|---|

| Risk | Effect on the read-back | Mitigation or [CONFIRM] |
|---|---|---|

Read-back run:

| Metric | Arm | Units | Count | Rate | Source |
|---|---|---|---|---|---|

| Metric | Control rate | Treatment rate | Absolute difference | Relative difference | Test and result | Source |
|---|---|---|---|---|---|---|

| Metric | Threshold | Observed | Held? | Source |
|---|---|---|---|---|

| Check | Expected | Observed | Pass? |
|---|---|---|---|

Handoff, the `## Handoff` section just before the Import target — one per run:

- (design run) To: [role/skill — e.g. sde/deploy-plan-and-release for the split, then this skill's read-back run] · Carries: [EXP-n / M-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]
- (read-back run) To: [role/skill — the PMT, who decides; pmt/define-success-metrics for the metrics block] · Carries: [EXP-n / M-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target

Confluence — the experiment page for this initiative.

## Worked example

`tests/dat/design-experiment-and-readback/fixture.md` — full input + expected artifact
(synthetic; covers the **design run** only). Recorded run: `tests/results/run-2026-11-28-v0.1.3-r2.md`, not every
check passed, so the skill stays `planned`.