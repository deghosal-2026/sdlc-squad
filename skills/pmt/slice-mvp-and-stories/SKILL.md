---
name: slice-mvp-and-stories
description: "Slices an accepted PRD into one Jira-ready epic and vertically sliced stories: epic value and metric, an explicit MVP line, stories ordered by risk and value, each naming the REQ-n it serves, Given/When/Then acceptance criteria, sizes in the team's own scale, and dependencies referenced from the TPM roadmap's DEP-n. Use when a PM says \"break this PRD into stories\", \"write user stories\", \"slice the MVP\", \"create the epic\", or \"write acceptance criteria\"."
metadata:
  role: pmt
  status: built
  created: 2026-11-22
  output-schema: shared/output-schemas/jira-epic-and-stories.md
---

# slice-mvp-and-stories — epic + vertically sliced stories

## What it produces

One epic + story set bound to `shared/output-schemas/jira-epic-and-stories.md`: the epic
record (value, metric), the MVP and Order lines, then vertical-slice stories — each with
Summary, Type, Priority, Size in the team's scale, **Serves (`REQ-n`)**, Description,
Given/When/Then acceptance criteria, Dependencies. The stories table holds **stories only** —
no epic rows.

## RACI row

`Epic & story slicing` — **PMT A/R** (`shared/raci.md`); TPM I · SDM C · SDE C · UXD I · SRE — · SEC — · DAT —.

## Boundaries

- Adds no requirements — every story serves a `REQ-n` from `pmt/draft-prd`.
- Never mints `DEP-n` — dependencies are the TPM's (`tpm/program-roadmap-and-deps`).
- Does not break stories into engineering tasks — that is `sde/technical-design-and-breakdown`
  (`T-n`).
- Does not commit stories to a sprint — that is `sdm/sprint-planning-and-capacity`.

## Inputs required

- An accepted PRD or agreed goal, with its `REQ-n` and `M-n` (link or paste)
- The team's estimate scale and its legend (user's own facts)
- Known dependencies and the teams that own them (user's own facts)
- The program roadmap's Dependencies table, if one exists (paste-shaped; its `DEP-n` IDs are
  referenced; without it, each dependency is `[CONFIRM: DEP-n from the program roadmap]`)

## Clarifying questions when inputs are missing

Ask up to 3, then draft with `[CONFIRM]`:

1. Can you paste or link the accepted PRD, with its `REQ-n` and success metric?
2. What scale do you size in, and what is its legend?
3. Is there a program roadmap Dependencies table (`DEP-n`) — and who owns the dependencies you
   already know of?

## Steps

1. **Pin the epic.** Epic record first: type Epic, priority per the org's scale, business value
   in one line, the success metric it serves (the PRD's `M-n`).
2. **Slice vertically.** Every story ships an observable user or consumer outcome end to end.
   A story that only changes a schema layer is a task — say so in the story that needs it
   ("needs: <task>", for SDE's breakdown), never dressed up as a story or added as a row.
3. **Order by risk and value.** The scariest assumption in the earliest slice (same lens as the
   PRD); the highest-value thin slice first. State it on the schema's `Order:` line.
4. **Draw the MVP line.** On the schema's `MVP:` line, name the smallest set of `US-n` that
   moves the PRD's success metric, and what comes later and why.
5. **Write the ACs.** `AC-n` Given/When/Then per story, testable as observable behavior — same
   standard as `REQ-n` in the PRD. An AC describes what the user or consumer sees the product
   do; a process gate ("the flag stays off until AC-n is verified") is not an AC. Each AC
   traces to a behavior the PRD's `REQ-n` states; a behavior the PRD does not state is not
   an AC — note it in the story's Description as `[CONFIRM: not in the PRD — propose to
   pmt/draft-prd]`. One exception: a feature flag the PRD names gets one flag-off `AC-n`, with
   what the user sees instead as `[CONFIRM: what is shown instead]` unless the PRD states it.
6. **Size honestly.** In the user's supplied scale only, legend stated once below the table;
   `[CONFIRM: scale legend]` if none was given. An epic with no sizes shown is a defect, not a
   plan.
7. **Dependency rows — reference, don't mint.** Point at the **TPM's `DEP-n`** from the program
   roadmap (`shared/output-schemas/program-roadmap.md`), in the schema's columns; do not create
   new dependency IDs here (*Cross-team dependency commitments* are TPM A/R). Every row a named
   owner or `[CONFIRM]`.
8. **Choose the import path.** CSV bulk import of the Stories table, or per-ticket paste of each
   story block — one, named in the Import-target block.
9. **Read-back pass.** Every story vertical or explicitly labeled a task; the MVP and Order
   lines present; ACs Given/When/Then; every story names the `REQ-n` it **Serves**; every
   table row has its story block and every block its row; sizes in the user's scale or
   `[CONFIRM]`; no `DEP-n` minted; pipes kept out of cell bodies (CSV-ready); plus: every
   number sourced or `[CONFIRM]`; ISO dates; owners named or `[CONFIRM: owner]`; only the
   registered ID prefixes (`shared/system-conventions.md` §ID prefixes); every table per the
   Output skeleton.
10. **Hand over.** Emit the artifact ending with its Import-target block. CSV of the stories
    table on request. Answer questions. Wait. Never auto-run the next role's skill.

## Output binding

`shared/output-schemas/jira-epic-and-stories.md` — verbatim structure, all rules. This artifact
mints `US-n` and `AC-n`; it references `REQ-n`, `M-n` and `DEP-n`.

## Output skeleton

Epic record:

| Field | Value |
|---|---|

Rows: Epic key · Type · Priority · Business value · Success metric.

Stories — preceded by the `MVP:` and `Order:` lines:

| ID | Summary | Type | Priority | Size | Dependencies | Serves |
|---|---|---|---|---|---|---|

One `### US-n — [Summary]` block per row: Description · Acceptance criteria (`AC-n`
Given/When/Then) · Dependencies.

Dependencies:

| ID | Depends on | Owning team | Needed by | Blocks | Status |
|---|---|---|---|---|---|

Handoff, the `## Handoff` section just before the Import target:

To: [role/skill — e.g. sdm/sprint-planning-and-capacity, or sde/technical-design-and-breakdown] · Carries: [US-n / AC-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target

Jira — choose **one** per run: CSV bulk import of the Stories table, **or** per-ticket paste of
each story block. Never both (`shared/destinations/jira.md`); the artifact names the one chosen.

## Worked example

`tests/pmt/slice-mvp-and-stories/fixture.md` — full input + expected artifact (synthetic).
Recorded run: `tests/results/run-2026-11-22-v0.1.0.md`.
