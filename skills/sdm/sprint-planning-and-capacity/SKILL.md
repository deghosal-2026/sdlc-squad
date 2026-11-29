---
name: sprint-planning-and-capacity
description: "Produces a sprint plan from real capacity: per-engineer net focus days (gross − PTO − meetings − on-call/support, every subtraction sourced), a carry-over / core / debt-buffer commitment that never exceeds net focus, and risks flagged with numbers. Use at sprint planning, or when an SDM asks \"how much can we take this sprint\", \"what fits\", or pastes a roster, PTO calendar and backlog."
metadata:
  role: sdm
  status: built
  created: 2026-11-22
  output-schema: shared/output-schemas/sprint-plan-and-capacity.md
---

# sprint-planning-and-capacity — net focus capacity + commitment

## What it produces

One sprint plan bound to `shared/output-schemas/sprint-plan-and-capacity.md`: a per-engineer
capacity table (Gross − PTO − Meetings & ceremonies − On-call / support / toil = Net focus
days, arithmetic shown), a proposed commitment split into Carry-over / Core-milestone /
Tech-debt-buffer with its Total committed and Uncommitted capacity, and flagged risks.

## RACI row

`Sprint commitment (capacity-fit)` — **SDM A/R** (`shared/raci.md`); PMT I · TPM C · SDE C · UXD I · SRE — · SEC — · DAT —.

## Boundaries

- Commits only this team. Cross-team sequencing and milestone dates are TPM's
  (`tpm/program-roadmap-and-deps`); the plan references `MS-n` / `DEP-n`, never re-numbers them.
- Does not choose what to cut. When the candidates do not fit, it states the gap and stops;
  the cut options are `sdm/scope-cut-and-tradeoffs`.
- Does not re-order product value. The order comes from the backlog or PMT's
  `pmt/prioritize-asks`.
- Does not size engineering tasks. Sizes come from the backlog or SDE's
  `sde/technical-design-and-breakdown` `T-n` rows, or are `[CONFIRM: size]`.

## Inputs required

- Team roster (paste)
- Sprint number, length and dates (from the user; never invented)
- Focus hours per working day (needed to turn meeting hours into days)
- PTO / holiday calendar (paste)
- On-call rotation **by week** (who is on call when) and support/interrupt expectations
- Known incident/review overhead this sprint
- Carry-over items, with their sizes
- Candidate backlog items with estimates (or the request to flag them as unestimated)
- Proposed assignee per item, if known (over-allocation % needs it)

## Clarifying questions when inputs are missing

Ask up to 3, then draft with `[CONFIRM]`:

1. How many focus hours make a working day for this team, and how many hours of ceremonies
   and standing meetings does each person carry per week?
2. What carried over, at what size — and does it keep its old size or re-estimate?
3. Who is on call in each week of the sprint, and what support load comes with it?

## Steps

1. **Build the capacity table.** One row per engineer: Gross days (sprint working days)
   − PTO − Meetings & ceremonies − On-call / support / toil = Net focus days. **Show every
   subtraction's input.** Meeting hours become days only with the user's hours-per-day,
   stated. On-call is charged to the engineer on call that week, not spread across the team.
   A cell with no traceable input is `[CONFIRM: input]`, never a guessed average.
2. **Sum the team's net focus.** Write every row's net focus out as an addition on the
   schema's *Team net focus* line. This is the ceiling — everything below it.
3. **Ring-fence carry-over first.** Carried items are committed at their old sizes, or
   explicitly re-estimated — stated either way, never silently resized.
4. **Fit the candidates.** Largest agreed value first (the backlog's own order, or PMT's
   `prioritize-asks` output). Skip any item that would breach the ceiling and continue down
   the order; list skipped items under Flagged risks. Items the input labels "next in backlog" are not
   candidates: name them under Uncommitted capacity as what to pull next. Committed total never exceeds net
   focus — padding capacity to fit a wish is the classic drift. A points estimate becomes
   days only from the team's supplied history, otherwise `[CONFIRM: points-to-days]`.
5. **Flag the unestimated.** Any candidate without a size appears in Flagged risks, not in
   the commitment.
6. **Split the buckets.** Carry-over / Core-milestone work / Tech-debt-buffer, with the
   net focus days per bucket shown, the **Total committed** row written as a sum, and the
   *Uncommitted capacity* line (team net focus − total committed, written out, with what is
   pulled next or why it stays open).
7. **Flag risks with numbers.** Over-allocated engineers (named, with their %: assigned
   days ÷ net focus days, which needs a supplied assignee per item, else
   `[CONFIRM: assignment]`), hidden dependencies, single-point-of-failure tasks (named
   engineer + task). Each risk carries the number that flags it.
8. **Read-back pass.** Every cell traces to an input; **re-add every row and both totals
   (team net focus and total committed) and state both sums**; total committed ≤ team net
   focus; no velocity claims without the team's own supplied history; over-allocation not
   smoothed; sprint number and dates from the user. Plus: every number sourced or
   `[CONFIRM]`; ISO dates; owners are people or `[CONFIRM: owner]`; only the registered ID
   prefixes (`shared/system-conventions.md` §ID prefixes); every table per the Output
   skeleton.
9. **Hand over.** Emit the plan ending with its Import-target block. Answer questions.
   Wait. Never auto-run the next role's skill.

## Output binding

`shared/output-schemas/sprint-plan-and-capacity.md` — verbatim; this skill adds no columns.

## Output skeleton

```markdown
# Sprint [CONFIRM: number] plan — [team], YYYY-MM-DD to YYYY-MM-DD

Kit 0.1.3 · Skill sdm/sprint-planning-and-capacity · Schema sprint-plan-and-capacity@0.1.3

## Capacity
| Engineer | Gross days | − PTO | − Meetings & ceremonies | − On-call / support / toil | = Net focus days |
|---|---|---|---|---|---|

Team net focus: [every row's net focus, added out] = [sum] days.

## Proposed commitment
| Bucket | Items | Net focus days |
|---|---|---|
| Carry-over | [items] | ... |
| Core / milestone work | [items, by US-n / MS-n] | ... |
| Tech debt / reliability / buffer | [items] | ... |
| **Total committed** | | [sum] ≤ [team net focus] |

Uncommitted capacity: [team net focus − total committed, written out] days — [what is
pulled next, or why it stays open].

## Flagged risks
- [risk — the number that flags it]

## Handoff
To: [role/skill — e.g. tpm/program-status-review, or sde/technical-design-and-breakdown for the committed scope] · Carries: [US-n / T-n committed] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
Confluence — the sprint planning note.
Also: the committed items move into the Jira sprint, by hand.
```

## Import target

Confluence — the sprint planning note.
Also: the committed items move into the Jira sprint, by hand.

## Worked example

`tests/sdm/sprint-planning-and-capacity/fixture.md` — full input + expected artifact
(synthetic). Recorded run: `tests/results/run-2026-11-22-v0.1.0.md`. Condensed shape:

```markdown
Input: "6 engineers, 2-week sprint (10 working days). One on PTO Thu–Fri.
Ceremonies+meetings ~6h/wk each. Weekly on-call rotation. 3 stories carried over.
Candidates: order-status MS-1 (est. 8d), flaky-test fix (est. 2d)."

→ # Sprint [CONFIRM: number] plan — Team [CONFIRM: name], [CONFIRM: start date] to [CONFIRM: end date]
  ## Capacity
     Eng A: 10 − 0 − [6h/wk × 2 = 12h ÷ [CONFIRM: hours/day]] − [CONFIRM: on-call/support] = [CONFIRM]
     Eng D (PTO Thu–Fri): 10 − 2 − [12h ÷ [CONFIRM: hours/day]] − [CONFIRM: on-call/support] = [CONFIRM]
     Team net focus: [six rows added out once hours/day and the on-call weeks are supplied]
  ## Proposed commitment — Carry-over: 3 stories [CONFIRM: sizes] · Core: MS-1 order-status 8
     · Debt: flaky-test fix 2 · Total committed: [CONFIRM: carry-over sizes] + 8 + 2
  ## Flagged risks — carry-over unsized, so Total committed cannot yet be checked against
     Team net focus; allocation % needs [CONFIRM: assignment]
  ## Import target — Confluence — the sprint planning note.
     Also: the committed items move into the Jira sprint, by hand.
```
