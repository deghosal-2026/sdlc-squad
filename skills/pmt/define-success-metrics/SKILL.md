---
name: define-success-metrics
description: "Defines a numbered metrics block for one product outcome: a north-star metric with its denominator, up to three supporting metrics, product guardrails with thresholds, the instrumentation events each metric needs, and a dated post-launch decision rule — baselines and targets from the user or [CONFIRM]. Use when a PM asks \"how do we measure success\", \"define KPIs / north star / guardrails\", \"what should we instrument\", or a PRD's metrics section is empty."
metadata:
  role: pmt
  status: built
  created: 2026-11-22
  output-schema: shared/output-schemas/confluence-prd-or-rfc.md
---

# define-success-metrics — north star, guardrails, instrumentation

## What it produces

One metrics block bound to `shared/output-schemas/confluence-prd-or-rfc.md` §Rollout &
metrics: `M-n` metrics (a north star, up to three supporting, product guardrails), the
instrumentation events each needs, and a dated post-launch decision rule. Engineering
guardrails are named and handed to the design, not thresholded here.

## RACI row

`Success metrics & guardrails` — **PMT A/R** (`shared/raci.md`); TPM C · SDM I · SDE C · UXD I · SRE I · SEC — · DAT C.

## Boundaries

- Writes the PRD's §Rollout & metrics block only; the rest of the PRD is `pmt/draft-prd`.
- Engineering guardrails (latency, error rate) are named and handed to the design's
  §Observability (`sde/technical-design-and-breakdown`, `technical-design-doc.md`); their
  thresholds are set there, not here.
- Never proposes a target or a release date. Milestones are the TPM's `MS-n`
  (`tpm/program-roadmap-and-deps`).

## Inputs required

- The PRD goal (`G-n`) the metrics serve (paste or link)
- Metrics and dashboards the org already tracks, with baselines (user's own facts)
- Targets and guardrail thresholds (user-supplied, or `[CONFIRM]`)
- Events emitted today (paste-shaped: event list or tracking plan)
- The review date and who decides at it (user's own facts)

## Clarifying questions when inputs are missing

Ask up to 3, then draft with `[CONFIRM]`:

1. Which PRD goal (`G-n`) is this for, and which metrics does the org already track for it,
   with baselines?
2. What target do you want on the north star, and what threshold must each product guardrail
   stay within? I do not propose targets.
3. Which events do you emit today — and when is the review, and who decides at it?

## Steps

1. **Pin the outcome.** Restate the PRD goal (`G-n`) the metrics serve — a metric without an
   outcome behind it is a vanity number waiting to happen.
2. **Pick the north star.** One metric, `M-1`, measuring the outcome itself, not restating the
   feature ("X works" is a requirement, not a metric). Propose a definition (`Proposed:`) when
   the input has none. Its denominator stated ("[event] per
   [denominator]", not bare counts), baseline from the user or `[CONFIRM: baseline]`, target
   from the user or `[CONFIRM: target]`.
3. **Supporting metrics.** Up to three, `M-n`, each named with the north-star relationship it
   explains (adoption → volume → outcome). Same denominator rule; same target rule. Every
   metric traces to the input's goal (`G-n`) or a guardrail the input names, measured from a
   source the input names; "up to three" is a ceiling, not a quota.
4. **Product guardrails.** What must not degrade for the user or the business: support load,
   trust signals, cost-to-serve. Each an `M-n` with a threshold the user supplies or
   `[CONFIRM: threshold]` — a guardrail with no threshold is a hope. A guardrail the input
   names keeps the `M-n` it is given upstream (the PRD or the input); never renumber it to
   make room for added metrics.
5. **Engineering guardrails — name and hand off.** List latency, error rate and the like by
   name on one line for the design's §Observability. No thresholds here; no `M-n`.
6. **Instrumentation events.** Per metric: the event name, when it fires, what it carries,
   whether it exists today or needs emitting, and who emits it. *Exists today?* is
   "Yes [source: <export>]" when the input shows the event tracked today and
   "No — needs emitting" when the input calls it new; never `[CONFIRM]` when the input says
   which. Trigger and properties come from the input, else `[CONFIRM: trigger]` /
   `[CONFIRM: properties]`. This table is the SDE handoff;
   its events also hand to DAT's instrumentation spec (`dat/instrumentation-and-dashboard-spec`),
   which mints their `EV-n`. This block names events, never numbers them.
7. **Post-launch decision rule.** Per rule: "if M-n has not moved ≥ [user's target] from
   baseline by [ISO review date] → [action]", with target and date user-supplied or
   `[CONFIRM]`, and the decider named or `[CONFIRM: owner]`. The action is concrete — hold,
   widen or turn off the input's flag, revisit the flow — never `[CONFIRM: action]`; a
   guardrail breach turns the flag off.
8. **Read-back pass.** No metric without its denominator; no product guardrail without a
   threshold; no target or baseline invented; engineering guardrails named, not thresholded;
   every event existence-checked; plus: every number sourced or `[CONFIRM]`; ISO dates; owners
   named or `[CONFIRM: owner]`; only the registered ID prefixes
   (`shared/system-conventions.md` §ID prefixes); every table per the Output skeleton.
9. **Hand over.** Emit the block ending with its Import-target block. Answer questions. Wait.
   Never auto-run the next role's skill.

## Output binding

`shared/output-schemas/confluence-prd-or-rfc.md` §Rollout & metrics. This skill mints `M-n`;
`pmt/draft-prd` and downstream artifacts reference them verbatim. The tables below are this
skill's; the schema fixes only the section.

## Output skeleton

Inside the PRD's `## Rollout & metrics` section:

| ID | Tier | Name | Numerator / denominator | Baseline | Target or threshold | Source | Owner |
|---|---|---|---|---|---|---|---|

Tier is one of: north star, supporting, guardrail.

Engineering guardrails for the design's §Observability: [names the input or design gives; any other is `Proposed:` with a reason, or "none supplied"].

| Event | Fires when | Properties | Exists today? | Serves (M-n) | Emitting owner |
|---|---|---|---|---|---|

| Review date | Decision rule | Decider |
|---|---|---|

Handoff, the `## Handoff` section just before the Import target:

To: [role/skill — e.g. pmt/draft-prd §Rollout & metrics, or dat/instrumentation-and-dashboard-spec] · Carries: [M-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target

Confluence — the PRD page, as its §Rollout & metrics section.

## Worked example

`tests/pmt/define-success-metrics/fixture.md` — full input + expected artifact (synthetic).
Recorded run: `tests/results/run-2026-11-22-v0.1.0.md`.
