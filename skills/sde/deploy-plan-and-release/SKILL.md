---
name: deploy-plan-and-release
description: "Produces a deploy and release plan: deploy vs release split, ordered pre-deploy gates and migrations, a canary ladder with promote criteria, bake times and approvers, automatic-first rollback triggers per guardrail, a flag ledger with owner and removal date, and the on-call runbook order. Use when an SDE asks for a rollout or canary plan, a flag rollout, or \"how do we ship this safely\"."
metadata:
  role: sde
  status: built
  created: 2026-11-22
  output-schema: none
---

# deploy-plan-and-release — deploy plan + execution checklist

## What it produces

One deploy and release plan: the deploy/release split (what ships dark behind a flag), the
pre-deploy gates (migrations, smoke as `TC-n`), the rollout ladder (audience % or cohort,
bake, measurable promote criteria, an approver per promote step), the rollback triggers per
guardrail metric — automatic triggers preferred over a human noticing — the flag ledger
(owner + removal date per flag; a flag is a loan, not a gift), comms, the on-call runbook
order, and the post-promote checks.

## RACI row

`Deploy plan & release execution` — **SDE A/R** (`shared/raci.md`); PMT I · TPM C · SDM C · UXD — · SRE C · SEC C · DAT I.

## Boundaries

- Does not gate the launch: the go/no-go recommendation is
  `tpm/release-readiness-check`; this plan aligns its stages to that checklist's blocking
  rows.
- Does not write rollback steps: deploy rollback is copied from the design's §Rollback
  (`sde/technical-design-and-breakdown`), or `[CONFIRM]`.
- Does not mint test cases or failure modes: smoke rows are the test plan's `TC-n`, triggers
  reference the design's `FM-n`.
- Executes nothing: the plan is run by the people it names.

## Inputs required

- The design's §Rollback and migration order (paste)
- The test plan's `TC-n` for smoke and both-flag-states evidence (paste)
- The TPM go/no-go checklist, with its blocking rows (paste), where one exists
- Deploy window and freeze calendar (user's facts)
- Promotion approver per stage (user's facts)
- Monitoring/alerting state: which dashboards exist, which alerts fire (paste or user's
  facts)
- The flag platform and its rollback mechanics, including whether it can act automatically
  (user's facts)
- The team's ramp percentages, bake times and guardrail thresholds, if it has them (user's
  facts)
- On-call rotation: who can flip the flag at 2am (user's facts)
- The SRE's SLO doc (`SLO-n`, burn-rate alerts; `sre/define-slos-and-error-budgets`), where
  one exists (paste)
- Comms: who must be told, on which channel, when (user's facts)

## Clarifying questions when inputs are missing

Ask up to 3, then draft with `[CONFIRM]`:

1. Can you paste the design's §Rollback and migration order, and the TPM go/no-go
   checklist?
2. What are the deploy window and freeze dates, and who approves each promote step?
3. Which dashboards and alerts exist today, and does the team have ramp, bake and threshold
   values — or shall each be `[CONFIRM]`?

## Steps

1. **Split deploy from release.** What ships in the deploy dark behind a flag; what the flag
   exposes. Deploy ≠ release — the artifact states which is which for every change.
   A change's dark/released cells come from the design's flag or gate rows; when the design
   does not say whether a change is gated, write `[CONFIRM: gated or not]` — never state
   "not flag-gated", "inert" or any behaviour at rest the input does not give.
2. **Pin the window and the gates.** The deploy window inside the freeze calendar (or
   `[CONFIRM: deploy window]`), and which blocking rows of the TPM go/no-go checklist must be
   green before each stage, named as the checklist names them.
3. **Order the pre-deploy gates.** Migrations in the design's order, each with its
   verification and reversibility; smoke checks for the canary target as `TC-n` rows from
   the test plan, named by risk (`smoke: checkout can start payment`, not `test 14`). A
   smoke check with no `TC-n` is `[CONFIRM: TC-n from the test plan]`.
4. **Stage the rollout.** Use the release mechanism the project has: a percentage flag, a
   cohort, a config switch, or a versioned feature gate (alpha → beta → GA, off by default,
   per release). Do not assume percentage ramps when the input names a feature gate or none;
   with none named, propose one (`Proposed:`). Audience % or cohort per stage, the bake, measurable promote
   criteria (metric, comparison, value) and the approver for each promote step. Every
   percentage, bake and threshold comes from the inputs or is `[CONFIRM]`; the bake is
   matched to the slowest signal that matters, not the fastest.
5. **Wire the rollback triggers.** Per guardrail metric: its `FM-n` from the design (or
   `[CONFIRM: FM-n]`), threshold, action, whether it acts
   automatically, and the executor. When the SLO doc is supplied, a trigger may reference an
   `SLO-n` burn-rate alert verbatim, its threshold copied from the doc, never set here;
   without the doc, an SLO-based trigger's threshold is `[CONFIRM: threshold]`. Automatic preferred — a canary that needs a human to
   notice has traded a fast failure for a slow one. On a deploy that ran a migration, the
   trigger flips the flag to 0% and never auto-reverses the deploy: deploy rollback is
   manual, per the design's §Rollback. Every `FM-n` trigger's action names that flag
   action ("`<flag>` to 0%"), not a `[CONFIRM]` choice between actions. Every trigger executable by whoever is on call,
   without the author.
6. **Write the flag ledger.** Per flag: owner, removal date, both-states-tested evidence (a
   `TC-n` or `[CONFIRM: evidence]`). A flag with no removal date is flagged in the plan as
   debt.
7. **Write the comms.** Who is told, on which channel, at which stage, by whom — from the
   inputs, or `[CONFIRM]`. A team the input names as a party to the launch (a `DEP-n`'s
   owning team) is named in its row; only the channel, stage or sender it lacks is
   `[CONFIRM]`.
8. **Order the on-call runbook.** What is checked, in what order, with the links, by the
   person paged at 2am who did not write the feature.
9. **Post-promote checks.** What the promoted state must show, and the flag-removal
   reminder with its date.
10. **Read-back pass.** Every stage has measurable criteria and an approver; every trigger
    has an executor, and none auto-reverses a migrating deploy; every flag has an owner and
    a date; every ramp, bake and threshold sourced or `[CONFIRM]`; nothing requires the
    author at 2am. Plus: every number sourced or `[CONFIRM]`; ISO dates; owners are people
    or `[CONFIRM: owner]`; only the registered ID prefixes (`shared/system-conventions.md`
    §ID prefixes); every table per the Output skeleton.
11. **Hand over.** Emit the plan ending with its Import-target block. Answer questions.
    Wait. Never auto-run the next role's skill.

## Output binding

No schema yet (`metadata.output-schema: none`). Tables per `shared/system-conventions.md` table
rules; the smoke table references the test plan's `TC-n` IDs
(`shared/output-schemas/test-plan-and-cases.md`); its own columns are fixed in the Output
skeleton below.

## Output skeleton

```markdown
# Deploy & release plan — [release]

Kit 0.1.3 · Skill sde/deploy-plan-and-release · Schema none

## Deploy / release split
[Per change: deploys dark / released by which flag.]

## Window and gates
[Deploy window · freeze dates · TPM go/no-go rows that must be green, per stage.]

## Pre-deploy gates
[Migrations in order: verification · reversible?]

| ID | Smoke check | Expected | Verification |
|---|---|---|---|

## Rollout ladder
| Stage | Audience % / cohort | Bake | Promote criteria | Approver |
|---|---|---|---|---|

## Rollback triggers
| Metric | FM-n | Threshold | Action | Automatic? | Executor |
|---|---|---|---|---|---|

## Flag ledger
| Flag | Owner | Removal date | Both states tested (evidence) |
|---|---|---|---|

## Comms
[Who · channel · stage · sender.]

## On-call runbook order
[Numbered: check · link · executor.]

## Post-promote checks
[What the promoted state shows · flag-removal reminder with date.]

## Handoff
To: [role/skill — e.g. tpm/release-readiness-check, or sre/write-runbook-and-handoff] · Carries: [the TC-n / FM-n / SLO-n it references, verbatim] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
```

## Import target

GitHub — the release issue.
Also: the runbook-order section pastes into the Confluence runbook page.

## Worked example

`tests/sde/deploy-plan-and-release/fixture.md` — full input + expected artifact (synthetic).
Recorded run: `tests/results/run-2026-11-22-v0.1.0.md`. Condensed shape:

```markdown
Input: "Launch: order-status self-serve. Flag order_status_self_serve (default off).
Monitoring: queue-volume dashboard, web-latency dashboard, outbox alert. On-call: weekly
rotation. Launch checklist (TPM) supplied. Migration 0431 pre-deploy, reversible."

→ # Deploy & release plan — order-status self-serve
  ## Deploy / release split — deploys dark: router branch, handler redaction, 0431 ·
     released by: order_status_self_serve
  ## Window and gates — [CONFIRM: deploy window] · TPM checklist blocking rows green before canary
  ## Pre-deploy gates — 0431 (verify: [CONFIRM: from the design]; reversible: yes)
     | [CONFIRM: TC-n] | smoke: guest can render order status | 200, no PII fields | [CONFIRM: verification] |
  ## Rollout ladder
     | Canary | [CONFIRM: audience %] | [CONFIRM: bake, matched to the outbox signal] | web-latency [CONFIRM: percentile] ≤ [CONFIRM: threshold] and outbox alert silent through the bake | [CONFIRM: approver] |
     | Full | 100% | — | canary criteria held | [CONFIRM: approver] |
  ## Rollback triggers
     | web-latency [CONFIRM: percentile] | [CONFIRM: FM-n] | [CONFIRM: threshold] | flag to 0% | [CONFIRM: flag platform can act] | on-call, [CONFIRM: name] |
     | outbox alert | [CONFIRM: FM-n] | fires | flag to 0% | [CONFIRM: flag platform can act] | on-call, [CONFIRM: name] |
     Deploy rollback (reverse 0431): manual, per the design's §Rollback.
  ## Flag ledger
     | order_status_self_serve | [CONFIRM: owner] | [CONFIRM: removal date] | [CONFIRM: TC-n] |
  ## Import target — GitHub release issue · Also: runbook order into the Confluence runbook page
```
