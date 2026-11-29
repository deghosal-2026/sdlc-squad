---
name: program-status-review
description: "Produces one bi-weekly or monthly program status report: every milestone, epic, dependency and open risk rated red/yellow/green against fixed definitions and the objective it rolls up to, each status backed by evidence from the pasted Jira export, deltas since the last review, and the decisions needed with owners and dates. Use when a TPM says \"write the status report\", \"program review\", \"RYG update\", or pastes a milestone export."
metadata:
  role: tpm
  status: built
  created: 2026-11-22
  output-schema: shared/output-schemas/program-status.md
---

# program-status-review — R/Y/G status of all items

## What it produces

One program status report for the review cadence — bi-weekly or monthly, as the org runs it:
every item in scope (milestones, epics, dependencies, open risks) with a Red/Yellow/Green
status against its objective or Jira milestone, the evidence behind each status, deltas since
the last review, and the asks this review must answer.

## RACI row

`Program status review (bi-weekly/monthly, R/Y/G)` — **TPM A/R** (`shared/raci.md`); PMT I ·
SDM C · SDE I · UXD I · SRE I · SEC I · DAT I.

## Boundaries

- Reports status; does not mint IDs. `MS-n` and `DEP-n` come from `tpm/program-roadmap-and-deps`,
  `R-n` / `A-n` / `I-n` from `tpm/risk-raid-and-mitigations` — referenced verbatim. A new
  dependency or risk spotted here is listed as an ask to the owning artifact.
- Does not re-plan the roadmap or re-rate risks; a status that implies a new sequence is an ask.
- Does not gate a launch — that is `tpm/release-readiness-check`.

## Inputs required

- The cadence (bi-weekly or monthly) and the review date (user's facts)
- Item statuses: a Jira milestones/epics paste or export
- The objectives each item rolls up to
- The last review's report, for deltas (paste; absent on a first review)
- RAID changes since then (paste of the RAID log or its deltas)

## Clarifying questions when inputs are missing

Ask up to 3, then draft with `[CONFIRM]`:

1. Which objectives or Jira milestones does this review report against?
2. Is there a prior report to diff against — and if so, can you paste it?
3. Which decisions are already queued for this meeting, and who owns each?

## Steps

1. **Pin the cadence and window.** Review date, the period covered, and the objectives
   reported against. An epic or ticket with no objective to roll up to is not in scope — say so. Every `MS-n`,
   `DEP-n`, `R-n` and `I-n` in the input is tabled and rated, with `[CONFIRM: objective]` when
   none is named.
2. **Rate against the fixed definitions.** Not vibes:
   - **Green** — on track against the baseline: milestone met, or no slip to the date.
   - **Yellow** — a named risk to date or scope exists; mitigation open, mitigation owner
     named.
   - **Red** — a milestone is missed, or no credible path to it exists today. A named risk
     with no mitigation owner is Red until an owner is named.
   For a risk (`R-n`) only: while its mitigation owner is named and its mitigation is open it
   is Yellow, even if the input says it has happened or worsened — recording that is an ask
   to the RAID log, not a re-rating. This never covers a dependency or milestone: a `DEP-n`
   past its needed-by date and not delivered, or an `MS-n` past its target and not met, is
   Red, and so is a milestone blocked by such a dependency with no other path in the input.
   A risk or issue the input reports closed has the Status `closed`, not a colour, and its
   delta reads "[previous] → closed"; a milestone met or a dependency delivered is Green. An item absent from the last report reads "new since last review".
3. **Table every item.** Per item: `MS-n` / epic / `DEP-n` / `R-n` / `I-n` · objective · owner (or
   `[CONFIRM: owner]`) · status · **evidence** (the fact that makes the status true, with its
   source — "`MS-n` done `[ISO date]`, tagged `[release tag]` [Jira paste]") · delta since
   last review. When the status rests on more than one dated source (the RAID entry and the
   last review that shows its mitigation open), cite every one.
4. **Never status without evidence.** Evidence must predate the review date; a fact dated
   after it is not evidence. A status with no evidence is written `[CONFIRM: evidence]` — never
   a fourth status, never smoothed to green — and the header counts those rows.
5. **Deltas, not a re-run.** What changed since the last report: items that moved status,
   new items, items closed. With no prior report, every delta reads "baseline review". A
   report that re-states the last one with no deltas says so in its header.
6. **Write the asks.** The decisions this review must make, each with its owner, needed-by
   date (`[ISO date]` or `[CONFIRM: date]`), and the cost of not deciding ("yellow `MS-n` →
   needs the staff call by `[ISO date]` or `MS-n` slips").
7. **Roll up honestly.** An overall program status exists only if the org's convention asks
   for one — and it is never greener than its reddest critical-path item.
8. **Read-back pass.** Every status has evidence that predates the review date, or
   `[CONFIRM: evidence]` counted in the header; every named risk without a mitigation owner
   is Red; every delta traces to the last report, "baseline review", or `[CONFIRM]`; every
   ask has an owner and a by-when. Plus: every number sourced or `[CONFIRM]`; ISO dates;
   owners are people or `[CONFIRM: owner]`, never team names; only the registered ID prefixes
   (`shared/system-conventions.md` §ID prefixes); every table per the Output skeleton.
9. **Hand over.** Emit the report ending with its Import-target block. Answer questions.
   Wait. Never auto-run the next role's skill.

## Output binding

Bound to `shared/output-schemas/program-status.md` (`metadata.output-schema`): its canonical
shape fixes the header line, the Items and Asks tables and the Handoff line; its rules fix
the R/Y/G definitions and the evidence rule. The Output skeleton below is that shape.

## Output skeleton

```markdown
# Program status — [initiative], [review date]

Kit 0.1.3 · Skill tpm/program-status-review · Schema program-status@0.1.3

Review date · Period · Cadence · Overall (if the org uses one) · [CONFIRM: evidence] rows: n

## Items
| Item (MS-n / epic / DEP-n / R-n / I-n) | Objective | Owner | Status | Evidence (source) | Δ since last |
|---|---|---|---|---|---|

## Asks
| Ask | Owner | Needed by | Cost of not deciding |
|---|---|---|---|

## Handoff
To: [role/skill — e.g. sdm/sprint-planning-and-capacity for items needing capacity] · Carries: [MS-n / DEP-n / R-n / I-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
```

## Import target

Confluence — the program status page; the review itself runs from it.

## Worked example

`tests/tpm/program-status-review/fixture.md` — full input + expected artifact (synthetic).
Recorded run: `tests/results/run-2026-11-22-v0.1.0.md`.
