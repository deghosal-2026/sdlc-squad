---
name: design-and-code-reviews
description: "Produces a review kit for one pull request: the author's pre-open gate (one concern, self-review, stranger-readable description, both flag states verified) and the reviewer's ordered pass with findings as file:line comments marked blocking or nit, ending in a verdict. Use when preparing a PR for review, pasting a diff to review, or asking \"review this PR\", \"is this PR too big\", or \"what should a reviewer check\"."
metadata:
  role: sde
  status: built
  created: 2026-11-22
  output-schema: none
---

# design-and-code-reviews — review kit for one pull request

## What it produces

One review artifact per run:

- **PR review** (the default run) — for **one** pull request: the author's pre-open gate,
  the reviewer's ordered pass as file:line findings marked blocking or nit, and a verdict
  for the user to ratify.
- **Design-doc review** (optional run, only when a design doc is pasted) — findings against
  the design and a verdict.

When both a diff and a design doc are pasted, ask which run before drafting.

## RACI row

`Design & code reviews` — **SDE A/R** (`shared/raci.md`); PMT I · TPM I · SDM C · UXD — · SRE I · SEC I · DAT —.

## Boundaries

- Reviews one PR; no separate review guide ships; the PR template's Review checkboxes
  (`docs/GITHUB-TEMPLATES.md`) are the floor.
- Does not write the PR description — that is `sde/pr-plan-and-rollback-notes`; the gate
  checks it.
- Does not redesign: a design disagreement is a finding, and the design itself is changed in
  `sde/technical-design-and-breakdown`.
- Recommends a verdict; does not approve, merge or post anything. The user does.

## Inputs required

- The diff or PR paste, or paths (unread code is `[CONFIRM]`) — paste
- The PR description — paste
- The design doc the change implements, if one exists — paste (enables the design-fit check
  and the design-doc review run)
- The team's review standards: CODEOWNERS, size norm, turnaround norm (user's facts)
- CI or test output for the PR, if any — paste

## Clarifying questions when inputs are missing

Ask up to 3, then draft with `[CONFIRM]`:

1. Can you paste the diff (or its paths) and the PR description?
2. What are the team's size and turnaround norms, and who must review (CODEOWNERS)?
3. Is there a design doc this PR implements — may I have it?

## Steps

### PR review

0. **Redact first.** Never as a note outside the artifact: if the paste still carries personal data, add a `Q-n` inside the artifact asking the user to remove customer data, credentials and internal
   hostnames from the diff and logs before pasting (`docs/EXPORTS.md` §Redaction).
1. **Author gate: one concern.** One concern per PR; a refactor PR sets the stage before the
   feature PR. More than one concern fails the gate, with the split and its merge order
   stated.
2. **Author gate: size.** Measured against the team's size norm, or
   `[CONFIRM: size norm]` when none was supplied. The size is read from the paste, never
   estimated.
3. **Author gate: self-review and description.** The author has walked the diff line by
   line; the description is one a stranger can follow — what changes, why, how it was
   verified, what is out of scope. Open the PR only when you would approve it yourself
   (GitHub blocks self-approval, so the author's own bar is the first review). The
   description gate's *Pass?* is `yes` or `no`, never "partly": `yes` only when all four
   are in the pasted description; otherwise `no`, naming what is missing.
4. **Author gate: flags and tests.** Both flag states verified — flag on, and flag off
   restores prior behavior — and tests green, with the evidence pasted or
   `[CONFIRM: evidence]`.
5. **Reviewer pass, in order: design fit → correctness → tests → complexity & naming →
   security.** Security joins correctness for any auth or PII path; elsewhere it closes the
   pass. Design disagreements go in comments, not hidden inside a bot failure.
6. **Every confusion is a finding.** "I don't understand this" is a real comment — it means
   the next owner won't either. Each finding cites file:line from the paste, or
   `[CONFIRM: line]`. The file is one in the paste (`router.py:[CONFIRM: line]`), except a finding about a file
   that is missing from it, such as absent tests, which cites `[CONFIRM: path]`; a
   gap in the PR description belongs in its Author gate row, not in Findings.
7. **Label each finding blocking or nit.** Nits carry `nit:` — polish never blocks. Praise
   is never a finding or a nit: the Findings table holds only what should change. The
   standard is what the next owner can change safely,
   not perfection.
8. **Verdict.** Any blocking finding → request changes; nits only → approve; open questions
   with nothing blocking → comment. One line, with the reason. Turnaround is the team's norm
   or `[CONFIRM: turnaround norm]`.
9. **Read-back pass.** Every gate row has evidence or `[CONFIRM]`; every finding has a
   file:line, a category and a label; nits never block; the verdict matches the findings.
   Plus: every number sourced or `[CONFIRM]`; ISO dates; owners are people or
   `[CONFIRM: owner]`; only the registered ID prefixes (`shared/system-conventions.md`
   §ID prefixes); every ID cited appears in the input; every table per the Output skeleton.
10. **Hand over.** Emit the review ending with its Import-target block. Answer questions.
    Wait. Never auto-run the next role's skill.

### Design-doc review (only when a design doc is pasted)

1. **Check the failure modes.** Every `FM-n` has a detection path — a metric, condition, log
   or event; a test is not detection.
2. **Check the sub-tasks.** Every `T-n` has a DoD someone other than its author can check,
   a *Serves* and an *Owner*.
3. **Check the rollback.** §Rollback is ordered and names its data effects — what it does
   not undo.
4. **Record findings and verdict.** Each gap is a finding citing the design section and ID
   (`§Failure modes FM-n`) in the File:line cell; the verdict follows the same rule as the
   PR review.
5. **Read-back pass.** Every `FM-n`, `T-n` and the rollback checked; plus the standard
   checks above.
6. **Hand over.** Emit the review ending with its Import-target block. Answer questions.
   Wait. Never auto-run the next role's skill.

## Output binding

No schema yet (`metadata.output-schema: none`). Tables per `shared/system-conventions.md` table
rules; fixed in the Output skeleton below. The design-doc review run emits only the Findings
table and the Verdict line.

## Output skeleton

```markdown
# Review — PR [number or CONFIRM: number]

Kit 0.1.3 · Skill sde/design-and-code-reviews · Schema none

## Author gate
| Gate | Pass? | Evidence |
|---|---|---|

## Findings
| # | File:line | Category (design / correctness / security / tests / complexity) | Blocking or nit | Comment |
|---|---|---|---|---|

Verdict: approve / request changes / comment — [reason]

## Handoff
To: [the PR author for the blocking findings; once approved, sde/deploy-plan-and-release] · Carries: [the REQ-n / EC-n / TC-n it references, verbatim] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
```

## Import target

GitHub — the pull request under review.
Design-doc review run: Confluence — a comment on the design page.

## Worked example

`tests/sde/design-and-code-reviews/fixture.md` — full input + expected artifact (synthetic).
Recorded run: `tests/results/run-2026-11-22-v0.1.0.md`. Condensed shape:

```markdown
Input: "A 1,400-line PR touching three concerns (router, handler, alerts) with a 40-line
test file. Team norm unknown. CODEOWNERS: [CONFIRM]. Handler has one function a reviewer
could not follow (_redact)."

→ # Review — PR [CONFIRM: number]
  ## Author gate
     | One concern | no | router, handler, alerts → three PRs: router / handler with tests / alert |
     | Size within team norm | [CONFIRM: size norm] | 1,400 lines (from the paste) |
     | Both flag states verified | [CONFIRM: evidence] | not in the paste |
  ## Findings
     | 1 | handler.py:[CONFIRM: line] (_redact) | security | blocking | "I don't understand the session fallback here" |
     | 2 | tests ([CONFIRM: path]) | tests | blocking | one 40-line test file for three concerns |
  Verdict: request changes — three concerns in one PR and an unexplained PII path.
  ## Import target — GitHub, the pull request under review
```
