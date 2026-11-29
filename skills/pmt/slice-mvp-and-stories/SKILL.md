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

One epic + story set bound to `shared/output-schemas/jira-epic-and-stories.md`: epic summary
(value, metric), then vertical-slice stories — each with Summary, Type, Priority, Size, story
points or T-shirt, **Serves (`REQ-n`)**, Description, Given/When/Then acceptance criteria,
Dependencies. The stories table holds **stories only** — no epic rows.

## RACI row

`Epic & story slicing` — **PMT A/R** (`shared/raci.md`); TPM I · SDM C · SDE C.

## Inputs required

- A PRD or agreed goal (link or paste)
- The user's estimate scale, if any
- Known dependencies and the teams that own them
- The program roadmap's Dependencies table, if one exists (its `DEP-n` IDs are referenced;
  without it, each dependency is `[CONFIRM: DEP-n from the program roadmap]`)

## Clarifying questions when inputs are missing

1. What is the smallest slice a user would call valuable on its own?
2. Which stories are enabled by others — and which only look ordered?
3. What scale do you size in, and what is its legend?

## Steps

1. **Pin the epic.** Summary table first: type Epic, priority per the org's scale,
   business value in one line, the success metric it serves (from the PRD).
2. **Slice vertically.** Every story ships an observable user or consumer outcome end to end.
   A story that only changes a schema layer is a task — say so in the story that needs it
   ("needs: <task>", for SDE's breakdown), never dressed up as a story or added as a row.
3. **Order by risk and value.** The scariest assumption in the earliest slice (same lens as
   the PRD); the highest-value thin slice first. State it on the schema's `Order:` line.
3a. **Draw the MVP line.** On the schema's `MVP:` line, name the smallest set of `US-n` that
   moves the PRD's success metric, and what comes later and why.
4. **Write the ACs.** `AC-n` Given/When/Then per story, testable as observable behavior —
   same standard as `REQ-n` in the PRD.
5. **Size honestly.** In the user's supplied scale only; `[CONFIRM: scale legend]` if none
   was given. An epic with no sizes shown is a defect, not a plan.
6. **Dependency rows — reference, don't mint.** Point at the **TPM's `DEP-n`** from the program
   roadmap (`shared/output-schemas/program-roadmap.md`), in the schema's columns (depends on ·
   owning team · needed by · blocks `US-n` · status); do not create new dependency IDs here
   (*Cross-team dependency commitments* are TPM A/R). Every row a named owner or `[CONFIRM]`.
7. **Read-back pass.** Every story vertical or explicitly labeled a task; the MVP line drawn;
   ACs Given/When/Then; every story names the `REQ-n` it **Serves**; every table row has its
   story block; sizes in the user's scale or CONFIRM; no `DEP-n` minted; pipes kept out of
   cell bodies (CSV-ready).
8. **Hand over.** Emit the artifact ending with its Import-target block. CSV of the story
   table on request. Wait.

## Output binding

`shared/output-schemas/jira-epic-and-stories.md`.

## Import target

Jira — choose **one** per run: CSV bulk import of the Stories table, **or** per-ticket paste of
each story block. Never both (`shared/destinations/jira.md`); the artifact names the one chosen.

## Worked example

`tests/pmt/slice-mvp-and-stories/fixture.md` — full input + expected artifact (synthetic).
Recorded run: `tests/results/run-2026-11-22-v0.1.0.md`.
