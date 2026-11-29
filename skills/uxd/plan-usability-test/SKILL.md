---
name: plan-usability-test
description: "Produces either a task-based usability test plan (one decision, method and logistics, participant criteria, UT-n scenario tasks tied to FL-n flows with observable success criteria, measures and the severity scale) or a read-back of pasted session notes (task results as counts, UI-n issues rated by severity with verbatim evidence, proposed changes to the flow spec) — one artifact per run, never generalised beyond the sample. Use when a designer says \"plan a usability test\", \"write the test tasks\", or \"read back these usability sessions\"."
metadata:
  role: uxd
  status: built
  created: 2026-11-28
  output-schema: shared/output-schemas/usability-test.md
---

# plan-usability-test — usability test plan or read-back

## What it produces

One artifact per run, in one of two runs, bound to `shared/output-schemas/usability-test.md`.
Ask which run before drafting.

- **Plan run** — a test plan: objective and decision, method and logistics, participant
  criteria, `UT-n` tasks with their success criteria, measures and the severity scale, open
  questions.
- **Read-back run** — a read-back of pasted session notes: sessions, task results as counts
  per `UT-n`, `UI-n` issues with severity and verbatim evidence, verbatims, and what the test
  cannot say.

## RACI row

`Usability test plan & read-back` — **UXD A/R** (`shared/raci.md`); PMT C · TPM — · SDM — ·
SDE I · SRE — · SEC I · DAT C.

## Boundaries

- Does not change the flow spec — proposed changes name the `FL-n` / `ST-n` for
  `uxd/design-flows-and-specs` to take up.
- Does not run discovery interviews — open-ended discovery is
  `pmt/customer-discovery-and-synthesis`.
- Does not design experiments or claim significance — that is
  `dat/design-experiment-and-readback`.
- Never recruits, contacts or records participants — the user does; the kit is offline.

## Inputs required

- Which run: plan or read-back (user's choice)
- The decision the test informs (user's own facts)
- The flow spec's `FL-n` / `ST-n`, or the flows described (paste-shaped)
- Plan run: method, prototype or build, session length and dates, moderator, observers,
  participant criteria and number, success definitions, pass thresholds, consent terms
  (user's own facts, each one or `[CONFIRM]`)
- Read-back run: the plan's `UT-n` and the session notes, redacted, one block per participant
  (paste-shaped)

## Clarifying questions when inputs are missing

Ask up to 3, then draft with `[CONFIRM]`:

1. Which run is this — a new test plan, or a read-back of session notes you have?
2. (Plan) What decision does this test inform, and who are the participants — how many,
   recruited from where, and who is excluded?
3. (Plan) What counts as success on each task, and is there a pass threshold? (Read-back)
   Can you paste the notes per participant, with the plan's `UT-n`?

## Steps

0. **Redact first.** Never as a note outside the artifact: if the paste still carries personal data, add a `Q-n` inside the artifact asking the user to remove names, emails, account IDs and hostnames before
   pasting session notes (`docs/EXPORTS.md` §Redaction); participants are P-1 … P-n.

### Plan run

1. **State the decision.** One decision this test informs. Two decisions → two tests. When the
   input names no decision, propose the one the flows leave open (`Proposed:`); propose a method
   and participant profile the same way, and mark only dates, names and counts `[CONFIRM]`.
2. **Header.** Status · Owner (the user's name or `[CONFIRM: name]`) · Last updated (the input's ISO
   date, or `[CONFIRM: date]`) · Run: plan · Tests (the `FL-n` / `ST-n` in scope).
3. **Method & logistics.** Method, prototype or build, session length, dates, moderator,
   observers, consent and recording terms, read-back due date — each from the inputs or
   `[CONFIRM]`.
4. **Participants.** Number, include and exclude criteria, recruiter — from the inputs or
   `[CONFIRM]`. No names.
5. **Tasks.** One `UT-n` per task: a scenario in the participant's terms (the goal, never the
   control to press), the `FL-n` / `ST-n` it tests, an observable success criterion from the
   user's definition, and the pass threshold as given or `[CONFIRM: pass threshold]`. A probe
   task with no pass or fail says so.
6. **Measures & severity scale.** What is recorded per task, and the severity scale the
   read-back will use: the user's own, or the schema's three labels.
7. **Open questions.** `Q-n` rows for every input still `[CONFIRM]` that blocks running the
   sessions.
8. **Read-back pass.** Every task is a scenario tied to an `FL-n` / `ST-n`; every success
   criterion observable; no threshold proposed; no participant named; plus: every number
   sourced or `[CONFIRM]`; ISO dates; owners named or `[CONFIRM: owner]`; only the registered
   ID prefixes (`shared/system-conventions.md` §ID prefixes); every table per the Output
   skeleton.
9. **Hand over.** Emit the plan ending with its Import-target block. Answer questions. Wait.
   Never auto-run the read-back run or the next role's skill.

### Read-back run

1. **Sessions.** One row per participant, P-1 … P-n, with the date and notes source from the
   paste.
2. **Task results.** Per `UT-n`: attempted, completed unaided, completed with help, not
   completed — counts from the notes only, each traced to the paste.
3. **Issues.** One `UI-n` per observed problem: the behavior seen, the task / flow / state, a
   severity label from the plan's scale, who it was seen in, the verbatim evidence, and a
   proposed change naming the `FL-n` / `ST-n` it would change.
4. **Verbatims.** Quote the notes verbatim, by participant and task.
5. **What this test cannot say.** The sample, the prototype and the recruit as labeled limits.
   No percentages beyond arithmetic on the counts; no claim beyond the participants.
6. **Read-back pass.** Every count traces to the notes; every issue has a severity and
   evidence; every verbatim verbatim; plus: every number sourced or `[CONFIRM]`; ISO dates;
   owners named or `[CONFIRM: owner]`; only the registered ID prefixes; every table per the
   Output skeleton.
7. **Hand over.** Emit the read-back ending with its Import-target block. Answer questions.
   Wait. Never auto-run the next role's skill.

## Output binding

`shared/output-schemas/usability-test.md` — verbatim structure, all rules. The plan mints
`UT-n` and `Q-n`; the read-back mints `UI-n` and numbers `P-n` within it; both reference
`FL-n`, `ST-n` and `A11Y-n`.

## Output skeleton

Plan run:

Method & logistics:

| Item | Value | Source |
|---|---|---|

Participants:

| Criterion | Value | Source |
|---|---|---|

Tasks:

| ID | Scenario (as read to the participant) | Tests | Success criterion (observable) | Pass threshold |
|---|---|---|---|---|

Open questions:

| ID | Question | Owner | Needed by |
|---|---|---|---|

Read-back run:

Sessions:

| Participant | Date | Segment | Notes source |
|---|---|---|---|

Task results:

| Task | Attempted | Completed unaided | Completed with help | Not completed | Source |
|---|---|---|---|---|---|

Issues:

| ID | Issue (observed behavior) | Task / flow / state | Severity | Seen in | Evidence | Proposed change |
|---|---|---|---|---|---|---|

Verbatims:

| Participant | Task | Verbatim |
|---|---|---|

Handoff, the `## Handoff` section just before the Import target — one per run:

- (plan run) To: [role/skill — this skill's read-back run, with the session notes] · Carries: [UT-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]
- (read-back run) To: [role/skill — e.g. uxd/design-flows-and-specs for the revision; the PMT decides requirement changes] · Carries: [UI-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target

Confluence — the research page for this initiative.

## Worked example

`tests/uxd/plan-usability-test/fixture.md` — full input + expected artifact for the **plan
run** (synthetic end to end: the guest status page for the fictional Meridian Outfitters). No
read-back fixture yet. Recorded run: `tests/results/run-2026-11-28-v0.1.3-r2.md`, not every
check passed, so the skill stays `planned`.