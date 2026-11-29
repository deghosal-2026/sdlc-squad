---
name: release-readiness-check
description: "Produces one go/no-go launch checklist: feature flags (default, ramp, removal date, both-states evidence), migration order and verification, alerts with thresholds, rollback steps copied from the design, smoke cases, support and comms, named sign-offs with dates, and a GO / NO-GO / GO-WITH-CONDITIONS recommendation for the user to ratify. Use when a TPM says \"launch readiness\", \"go/no-go\", \"are we ready to ship\", or a launch date is near."
metadata:
  role: tpm
  status: built
  created: 2026-11-22
  output-schema: none
---

# release-readiness-check — go/no-go launch checklist

## What it produces

One go/no-go checklist: feature flags (default state, flip plan, removal date, both-states
evidence), backfill/migration readiness (order + verification), monitoring/alerts (queries or
dashboard links, thresholds), rollback steps (ordered, copied, with the abort caller named),
support runbook status, comms, stakeholder sign-offs with owners and dates, smoke
verification, and a recommendation line — `GO / NO-GO / GO-WITH-CONDITIONS` — for the user to
ratify.

## RACI row

`Launch go/no-go checklist` — **TPM A/R** (`shared/raci.md`); PMT C · SDM C · SDE C · UXD C · SRE C · SEC C · DAT I.

## Boundaries

- Gates the launch; does not author the deploy sequence, ramp or release steps — that is
  `sde/deploy-plan-and-release`. The checklist copies the flip plan from it or writes
  `[CONFIRM: ramp from deploy plan]`.
- Does not write rollback steps; they are copied verbatim from the design or
  `sde/pr-plan-and-rollback-notes`.
- Does not mint test cases; smoke rows reuse the test plan's `TC-n`
  (`sde/generate-test-ideas-and-cases`).
- Recommends; does not decide. The user ratifies GO / NO-GO (`shared/raci.md`, the standing
  rule).

## Inputs required

- The release's scope and its design (§Rollback, §Observability) — paste
- The test plan (`TC-n`), the source of both-states flag evidence and smoke cases — paste
- The SDE PR plan and rollback notes, and the deploy plan — paste
- Migration/backfill plan, if any — paste
- The success-metrics block (`M-n`, guardrail thresholds) from `pmt/define-success-metrics`
  (paste)
- Current alerting/monitoring state, as the user reports it (user's facts)
- The SRE's SLO doc (`SLO-n`), runbook (`RB-n`) and on-call rota, and the SEC threat model
  (`TM-n`) and privacy review (`PD-n`), where they exist (paste)
- Sign-off list: who must sign, and by when (user's facts)

## Clarifying questions when inputs are missing

Ask up to 3, then draft with `[CONFIRM]`:

1. Can you paste the design's §Rollback, the PR rollback notes and the deploy plan?
2. Who calls the abort, and what is the last safe moment to abort?
3. Who is on call for the launch window, and from which runbook?

## Steps

1. **Pin the launch.** What ships, to whom, on what date, behind which flag. If the flag
   state is unknown, the checklist starts `[CONFIRM]` — a launch with no named flag is a
   checklist about a different launch. Every date constraint in the input (launch date, change
   freeze, sign-off deadlines) is stated here and, if it bears on go/no-go, in the recommendation.
2. **Enumerate the sections, every one.** Flags · Migrations/backfill · Monitoring/alerts ·
   Rollback · Support runbook · Comms · Sign-offs · Verification. A section with nothing in
   it says "none — <reason>", never silently missing.
3. **Flags.** Per flag: default state, flip plan copied from the deploy plan (or
   `[CONFIRM: ramp from deploy plan]`), removal date, and both-states evidence from the test
   plan's `TC-n` (or `[CONFIRM: both-states TC-n]`). A flag without a removal date is flagged
   as debt.
4. **Migrations.** Order, verification per step (row-count / checksum / canary of the data),
   and reversibility stated. A migration with no verification is a hope with a SQL file.
5. **Monitoring.** Each launch guardrail by its `M-n`; threshold from the block or
   `[CONFIRM: threshold]`; dashboard or query, and the alert that fires. "We'll watch it" is not monitoring.
6. **Rollback.** The ordered steps copied verbatim from the design's §Rollback or the PR
   rollback notes, or `[CONFIRM: rollback steps from design §Rollback]`; the last safe abort
   moment; who calls the abort, by name or `[CONFIRM: name]`. The source's "It does **not**
   undo: …" line is part of the copied rollback, kept in the same row as the steps, not a
   separate row.
7. **Support + comms.** Runbook link/status, who staffs the launch window, what customers
   are told, when, and who sends it.
8. **Sign-offs.** Name · role · what they sign for · by when · written or not. Verbal
   sign-offs are `[CONFIRM: verbal → written]` until they are written. The list always
   carries an SRE row (signs for SLOs, runbook, on-call) and a SEC row (signs for threat
   model / privacy review); a signer the user's list does not name is `[CONFIRM: name]`, not
   written. For every other signer, "what they sign for" comes from the input or is
   `[CONFIRM: scope of sign-off]`.
9. **Verification.** Smoke checks as `TC-n` rows from the test plan — check, expected result,
   how it is verified. A smoke check with no `TC-n` is `[CONFIRM: TC-n from the test plan]`.
   Every `TC-n` the input names for the launch gets a Verification row, even when it also
   appears as flag evidence.
10. **Recommend.** Mark each checklist row blocking or not. The line reads
    `Recommendation: GO / NO-GO / GO-WITH-CONDITIONS`: NO-GO while any blocking row —
    rollback, a monitoring alert, a required sign-off (the SRE and SEC rows included) — is
    `[CONFIRM]` or a named gap;
    GO-WITH-CONDITIONS lists each non-blocking gap with its owner and by-when. A milestone
    the input puts at risk is named in the recommendation by its `MS-n`, with the dependency
    and the source note that puts it there. The user decides.
11. **Read-back pass.** No section skipped; every row has evidence or `[CONFIRM]`; rollback
    copied, not written; the abort caller named or `[CONFIRM: name]`; the recommendation
    consistent with the blocking rows. Plus: every number sourced or `[CONFIRM]`; ISO dates;
    owners are people or `[CONFIRM: owner]`, never team names; only the registered ID prefixes
    (`shared/system-conventions.md` §ID prefixes); every table per the Output skeleton.
12. **Hand over.** Emit the checklist ending with its Import-target block. Answer questions.
    Wait. Never auto-run the next role's skill.

## Output binding

No schema yet (`metadata.output-schema: none`). Tables per `shared/system-conventions.md` table rules;
Verification references the test plan's `TC-n` IDs (`shared/output-schemas/test-plan-and-cases.md`);
its own columns are fixed in the Output skeleton below.

## Output skeleton

```markdown
# Go/no-go — [release], [launch date]

Kit 0.1.3 · Skill tpm/release-readiness-check · Schema none

## Checklist
| Section | Item | State | Evidence / source | Owner | By | Blocking? |
|---|---|---|---|---|---|---|

## Sign-offs
| Name | Role | Signs for | By | Written? |
|---|---|---|---|---|

## Verification
| ID | Smoke check | Expected | Verification |
|---|---|---|---|

Recommendation: GO / NO-GO / GO-WITH-CONDITIONS

## Handoff
To: [role/skill — e.g. sde/deploy-plan-and-release for the blocking gates, or sre/write-runbook-and-handoff / sec/threat-model-and-security-review for open sign-off rows] · Carries: [the TC-n / M-n / MS-n / DEP-n / RB-n it references, verbatim] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
```

## Import target

Confluence — the launch doc.
Also: the decision line and open blockers are copied to the Jira release ticket.

## Worked example

`tests/tpm/release-readiness-check/fixture.md` — full input + expected artifact (synthetic).
Recorded run: `tests/results/run-2026-11-22-v0.1.0.md`.
