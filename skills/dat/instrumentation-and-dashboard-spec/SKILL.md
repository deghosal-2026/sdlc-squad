---
name: instrumentation-and-dashboard-spec
description: "Produces one instrumentation and dashboard spec for a metrics block: EV-n events per M-n (name, trigger, properties, existence-checked, emitting owner), property checks for personal data, DB-n dashboard panels with their definitions and queries, and data-quality checks with thresholds from the user or [CONFIRM]. Use when someone asks \"what do we need to track\", \"write the tracking plan\", \"spec the dashboard for these metrics\", or a metrics block has events marked as needing emitting."
metadata:
  role: dat
  status: built
  created: 2026-11-28
  output-schema: shared/output-schemas/instrumentation-spec.md
---

# instrumentation-and-dashboard-spec — events, panels, data-quality checks

## What it produces

One spec bound to `shared/output-schemas/instrumentation-spec.md`: `EV-n` events behind
every `M-n` numerator and denominator, property checks (what each property is needed for,
and whether it is personal data), `DB-n` dashboard panels with their definitions and
queries, and data-quality checks with actions on failure.

## RACI row

`Instrumentation & dashboard spec` — **DAT A/R** (`shared/raci.md`); PMT C · TPM — · SDM — · SDE C · UXD — · SRE C · SEC I.

## Boundaries

- Never picks which metric matters or its target: the `M-n` list, definitions, baselines and
  thresholds come from the PMT's metrics block (`pmt/define-success-metrics`).
- Does not write the code that emits an event — that is the SDE's task (`T-n` in
  `sde/technical-design-and-breakdown`); the spec states what to emit and when.
- Does not define engineering SLIs or alert thresholds — that is
  `sre/define-slos-and-error-budgets`; latency and error rate are named and handed off.
- Does not decide what personal data may be collected — that is `sec/privacy-review`; the
  spec flags each property and references its `PD-n`.

## Inputs required

- The metrics block: `M-n` names, numerator / denominator, baselines, thresholds, owners
  (paste)
- Events emitted today and their sources: tracking plan, analytics exports, queue exports
  (paste-shaped)
- The design's new events (`T-n`) and response fields, if any (paste)
- The dashboard tool and the warehouse tables queries run against (user's own facts, or
  `[CONFIRM]`)
- Emitting owners, panel owners, data-quality thresholds (user's own facts, or `[CONFIRM]`)
- The privacy review's `PD-n` list, if one exists (paste)

## Clarifying questions when inputs are missing

Ask up to 3, then draft with `[CONFIRM]`:

1. Can you paste the metrics block (`M-n` with numerator / denominator) and the events you
   emit today, with where each one lands?
2. Which dashboard tool and which tables do queries run against — and who owns each event
   and panel?
3. What thresholds do you want on data quality (missing properties, freshness, volume)? I do
   not propose them.

## Steps

0. **Redact first.** Never as a note outside the artifact: if the paste still carries personal data, add a `Q-n` inside the artifact asking the user to remove customer names, emails, account IDs and
   order numbers from any pasted export rows (`docs/EXPORTS.md` §Redaction).
1. **List the measurement needs.** Per `M-n`: its numerator and its denominator, verbatim from
   the metrics block. Each is one need.
2. **Map events to needs.** Pick the source by what is measured. A system or engineering
   measure (a component's outcome, latency, errors, state) comes from that component's own
   metrics, logs or status conditions: reuse the counters, gauges and conditions the design
   names, and propose any missing one as a metric, not an analytics event. An analytics event is
   for a user or customer action in a product. Name the source type in each row. One `EV-n` per event; each with name (or
   `[CONFIRM: event name]`), when it fires, properties, existence ("Yes" with its source, or
   "No — needs emitting"), the `M-n` it serves, and its emitting owner. A need with no event
   is named as a gap.
3. **Check properties.** Per property: the `M-n` it is needed for, and whether it is personal
   data — "No", a `PD-n` from the privacy review, or `[CONFIRM: PD-n from the privacy
   review]`. A property not needed for any `M-n` is dropped or questioned.
4. **Spec the panels.** One `DB-n` per metric view: what it shows, the definition in words,
   the query (the user's, or `[CONFIRM: query]`), the baseline or threshold from the metrics
   block or input, and the owner.
5. **Data-quality checks.** Per event the metrics rely on: missing properties, events firing
   when they should not, freshness of the export. A check tests only properties this spec
   defines (or the input gives); a check that needs one the spec dropped or never added is
   not written — name the missing property as a gap (step 2) instead. Each with a rule, a threshold from the
   user, a metrics-block threshold by `M-n`, or `[CONFIRM: threshold]`, an action on
   failure, and an owner.
6. **Hand off engineering metrics.** Name latency and error rate on one line for the SRE's
   `SLI-n` and the design's §Observability. No panels or thresholds for them here.
7. **Read-back pass.** Every `M-n` numerator and denominator has an `EV-n` or a named gap;
   every event existence-checked; no event name, property name, query or threshold invented;
   every derived number shown as arithmetic; plus: every number sourced or `[CONFIRM]`; ISO
   dates; owners named or `[CONFIRM: owner]`; only the registered ID prefixes
   (`shared/system-conventions.md` §ID prefixes); every table per the Output skeleton.
8. **Hand over.** Emit the spec ending with its Import-target block. Answer questions. Wait.
   Never auto-run the next role's skill.

## Output binding

`shared/output-schemas/instrumentation-spec.md`, verbatim. This skill mints `EV-n` and
`DB-n`; it references `M-n`, `T-n`, `PD-n` and `SLI-n`.

## Output skeleton

| ID | Event name | Fires when | Properties | Exists today? | Serves (M-n) | Emitting owner |
|---|---|---|---|---|---|---|

| Event | Property | Needed for | Personal data? | Source |
|---|---|---|---|---|

| ID | Panel | Shows (M-n) | Definition | Query | Baseline or threshold | Owner |
|---|---|---|---|---|---|---|

| Check | On | Rule | Threshold | Action on failure | Owner |
|---|---|---|---|---|---|

Handoff, the `## Handoff` section just before the Import target:

To: [role/skill — e.g. sde/technical-design-and-breakdown for event tasks, or dat/design-experiment-and-readback] · Carries: [EV-n / DB-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target

Confluence — the analytics spec page for this initiative.
Also: the Events table pastes into the team's tracking plan, by hand.

## Worked example

`tests/dat/instrumentation-and-dashboard-spec/fixture.md` — full input + expected artifact
(synthetic). Recorded run: `tests/results/run-2026-11-28-v0.1.3-r2.md`, every
check passed (it predates later changes to this skill).