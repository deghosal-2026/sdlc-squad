---
name: pr-plan-and-rollback-notes
description: "Produces a GitHub pull-request description for a risky change: the REQ-n/T-n it serves, a merge-order checklist, verification commands with expected outputs, migration order, and rollback steps copied from the design including what rollback does not undo. Use when opening a PR that touches data, flags or contracts, or an SDE asks to \"write the PR description\" or \"add rollback notes\"."
metadata:
  role: sde
  status: built
  created: 2026-11-22
  output-schema: shared/output-schemas/pr-description.md
---

# pr-plan-and-rollback-notes — GitHub PR description

## What it produces

One PR description for one concern, shaped to the kit's PR template
(`docs/GITHUB-TEMPLATES.md`): what it changes and which `REQ-n`/`T-n` it serves, the
implementation checklist in merge order, verification keyed by `TC-n` (command, expected
output, where it runs), migration/backfill order, rollback copied verbatim from the design
with what it does not undo, the deploy/release lines, and the review checklist — pasted
straight into a GitHub PR body.

## RACI row

`PR description & rollback notes` — **SDE A/R** (`shared/raci.md`); PMT — · TPM C · SDM I · UXD — · SRE — · SEC — · DAT —.

## Boundaries

- Does not write rollback: it copies the design's §Rollback
  (`sde/technical-design-and-breakdown`) verbatim, or writes `[CONFIRM]`.
- Does not mint tasks or test cases: checklist items are the design's `T-n`, verification
  rows the test plan's `TC-n` (`sde/generate-test-ideas-and-cases`).
- Does not plan the rollout: the Deploy / release lines copy from
  `sde/deploy-plan-and-release` or are `[CONFIRM]`.
- Does not review the PR — that is `sde/design-and-code-reviews`.

## Inputs required

- The change being PR'd: the design's sub-tasks (`T-n`) or a diff summary (paste)
- The design's §Rollback, if a design was run (paste)
- The verification that proves it works: the test plan's `TC-n`, commands, pasted output
  (paste)
- Migration/backfill steps, if data moves (paste)
- The flag name and default, and the deploy plan's release lines, if they exist (paste or
  user's facts)

## Clarifying questions when inputs are missing

Ask up to 3, then draft with `[CONFIRM]`:

1. Can you paste the design's sub-tasks (`T-n`) and §Rollback — or, with no design, the
   diff summary?
2. Which commands prove this works, and what did their output look like (or which test-plan
   `TC-n` do they run)?
3. Does data move in this change, and is there a flag — its name and default?

## Steps

0. **Redact first.** Never as a note outside the artifact: if the paste still carries personal data, add a `Q-n` inside the artifact asking the user to remove credentials, customer data and internal
   hostnames from diffs and command output before pasting (`docs/EXPORTS.md` §Redaction).
1. **Pin the change.** One line: what this PR does, which `REQ-n`/`T-n` it serves. One
   concern per PR — a PR serving two concerns is two PRs, and the description says which
   concern goes in the other PR.
2. **Write the checklist in merge order,** not authoring order: migrations → code with its
   tests → flag wiring (default off). Each item is a `T-n` from the design, or
   `[CONFIRM: T-n]` when the design has no task for it.
3. **Verification table.** One row per `TC-n` (from the test plan, or `[CONFIRM: TC-n]`):
   the runnable command, its expected output when the change is good (from the paste, or
   `[CONFIRM: expected output]`), and where it runs (local / CI / staging). "Should work" is
   not verification.
4. **Migration/backfill order.** If data moves: the order, the verification per step and
   reversibility — copied from the design, never re-derived here. No data movement → the
   section says so.
5. **Rollback, copied verbatim from the design's §Rollback** (or
   `[CONFIRM: rollback from design §Rollback]` if no design was run). Ordered, named steps —
   plus **what rollback does not undo**, and the blast radius (one-way or two-way door) from
   the design or `[CONFIRM]`. The does-not-undo line is required; its absence is the classic
   drift.
6. **Deploy / release lines.** Deploy step, release gate, flag owner and removal date —
   copied from the deploy plan, or `[CONFIRM]` each.
7. **Out of scope and review checklist.** What this PR deliberately does not contain, so the
   reviewer knows the boundary without asking; the template's review boxes, ticked only on
   evidence.
8. **Read-back pass.** One concern; checklist in merge order, every item a `T-n` or
   `[CONFIRM: T-n]`; every verification row a runnable command keyed by `TC-n`; rollback
   verbatim and naming what it does not undo; no H1 in the body; paste-clean (no HTML, no
   emoji). Plus: every number sourced or `[CONFIRM]`; ISO dates; owners are people or
   `[CONFIRM: owner]`; only the registered ID prefixes (`shared/system-conventions.md`
   §ID prefixes); every table per the Output skeleton.
9. **Hand over.** Emit the description ending with its Import-target block. Answer
   questions. Wait. Never auto-run the next role's skill.

## Output binding

Bound to `shared/output-schemas/pr-description.md` (`metadata.output-schema`): its sections
are the PR template's in `docs/GITHUB-TEMPLATES.md`, in the same order; the Verification
table references the test plan's `TC-n` IDs (`shared/output-schemas/test-plan-and-cases.md`).
The Output skeleton below is that shape.

## Output skeleton

A PR body has no H1 — GitHub shows the PR title. The body starts at the template's first
heading.

```markdown
## What this changes

Kit 0.1.3 · Skill sde/pr-plan-and-rollback-notes · Schema pr-description@0.1.3

[One line.] Serves: [REQ-n] · [T-n]
Closes #[CONFIRM: issue]
Out of scope: [what this PR deliberately does not contain]

## Implementation checklist (merge order)

- [ ] [T-n] migration: [name]
- [ ] [T-n] code with its tests: [scope]
- [ ] [T-n] flag wiring: [flag], default off

## Verification

| TC-n | Command | Expected output | Where (local / CI / staging) |
|---|---|---|---|

## Migration / backfill order

[Order, verification per step, reversibility — from the design; or "No data movement."]

## Rollback

- Rollback step: [verbatim from the design's §Rollback, in order]
- What rollback does **not** undo: [verbatim from the design]
- Blast radius if this is wrong (one-way or two-way door): [from the design or CONFIRM]

## Deploy / release

- Deploy step:
- Release gate (flag? canary? audience?):
- Flag owner + removal date (if flagged):

## Review

- [ ] Self-reviewed first (small, reviewable diff)
- [ ] Tests cover the change
- [ ] No secrets, no real customer data
- [ ] `nit:` used for non-blocking comments

## Handoff
To: [role/skill — e.g. sde/deploy-plan-and-release, or tpm/release-readiness-check for the rollback] · Carries: [T-n / TC-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
```

## Import target

GitHub — the Pull Request description.

## Worked example

`tests/sde/pr-plan-and-rollback-notes/fixture.md` — full input + expected artifact (synthetic).
Recorded run: `tests/results/run-2026-11-22-v0.1.0.md`. Condensed shape:

```markdown
Input: "A standalone design, pasted (T-1 signed-link branch in router.py; T-2 redaction in
handler.py; migration 0431, reversible; rollback: 1) flag off 2) dual-read window
3) reverse 0431 4) cache purge — does NOT undo: emails sent). Test plan TC-3, TC-5, TC-7.
pytest all green locally (paste). Flag order_status_self_serve, default off."

→ ## What this changes — signed-link branch for guest status reads · Serves REQ-1 · T-1
     One concern: T-2 (redaction) is its own PR.
  ## Implementation checklist (merge order)
     - [ ] [CONFIRM: T-n] migration 0431_add_state
     - [ ] T-1 signed-link branch in router.py, with its tests
     - [ ] [CONFIRM: T-n] flag wiring: order_status_self_serve, default off
  ## Verification
     | TC-3 | pytest services/checkout/status/ | all green (as pasted) | local |
     | TC-5 | [CONFIRM: CI job name] | schema test passes, no PII fields | CI |
     | TC-7 | [CONFIRM: playwright command] | guest link renders status | staging |
  ## Migration / backfill order — 0431 before deploy · verification: [CONFIRM: from the design]
  ## Rollback — 1) flag off 2) dual-read window 3) reverse 0431 4) cache purge
     Does not undo: emails sent · Blast radius: [CONFIRM: one-way or two-way door]
  ## Deploy / release — [CONFIRM: from the deploy plan] · Flag owner [CONFIRM: owner] ·
     removal [CONFIRM: date]
  ## Import target — GitHub PR description
```
