---
name: risk-raid-and-mitigations
description: "Drafts one RAID log: risks rated likelihood × impact on fixed scales with early-warning signals, mitigations, fallbacks and named owners; assumptions with who verifies them, how and by when; issues with next actions; and dependencies referenced from the roadmap's DEP-n. Use when a TPM says \"RAID log\", \"risk register\", \"what could go wrong\", or \"list our assumptions\"."
metadata:
  role: tpm
  status: built
  created: 2026-11-22
  output-schema: shared/output-schemas/raid-log.md
---

# risk-raid-and-mitigations — RAID log

## What it produces

One RAID log: Risks, Assumptions, Issues and Dependencies tables. Each risk row carries
likelihood, impact, score, early-warning signal, mitigation, fallback, owner, status, raised
and review-by dates. This log mints the `R-n`, `A-n` and `I-n` IDs; dependencies are
referenced from the roadmap's `DEP-n`.

## RACI row

`RAID log & risk tracking` — **TPM A/R** (`shared/raci.md`); PMT C · SDM C · SDE I · UXD — · SRE I · SEC I · DAT —.

## Boundaries

- Mints `R-n`, `A-n`, `I-n`; does not mint `DEP-n` — those belong to
  `tpm/program-roadmap-and-deps`. A new dependency found here is listed as a proposal for the
  roadmap, never numbered here.
- Does not rate program status — that is `tpm/program-status-review`, which carries the top
  of this log.
- Does not re-sequence the critical path; a risk with no early signal is handed to the
  roadmap's critical-path notes.

## Inputs required

- Program context: the roadmap (its `MS-n` and `DEP-n`), PRDs — paste
- Prior RAID entries, if any — paste (their IDs are kept, never re-numbered)
- RAID candidates handed over by `sdm/standup-execution` or `sdm/operational-health-review`
  (paste); each becomes an `R-n` here
- Known worries, open issues and in-flight mitigations (user's facts)
- Owners' names (user's facts)

## Clarifying questions when inputs are missing

Ask up to 3, then draft with `[CONFIRM]`:

1. Can you paste the program roadmap (its `MS-n` and `DEP-n`) and any prior RAID entries?
2. Who, by name, owns each known risk, issue and in-flight mitigation?
3. Which assumptions is the plan resting on today, and has anyone checked them?

## Steps

1. **Run the four tables.** Risks (might happen) · Assumptions (believed, unverified) ·
   Issues (already true) · Dependencies (needed from someone). Mint `R-n`, `A-n`, `I-n` in
   order, continuing any prior RAID's numbering; reference `DEP-n` verbatim from the roadmap
   (`[CONFIRM: DEP-n from the program roadmap]` when it was not given). A new dependency goes
   under "Proposed for the roadmap", unnumbered. A row that is two of these at once is split
   into two rows.
2. **Rate each risk.** Likelihood and impact on the fixed H / M / L scale — stated, not
   defended with prose. Score = likelihood × impact, with H = 3, M = 2, L = 1.
3. **Name the early-warning signal.** The observable that fires first, on every risk row. A
   risk with no early signal is marked "no early signal" and carried to the roadmap's
   critical-path notes — a surprise with a nicer name is still a surprise.
4. **Mitigation + fallback, both.** Mitigation reduces the likelihood; fallback answers "and
   if it happens anyway?" A risk row with only a mitigation is half a row.
5. **Owners on every row.** Real names or `[CONFIRM: owner]` — a risk owned by "the team" is
   unowned. Each risk row also carries status (`open / mitigating / closed`), raised date and
   review-by date — ISO, or `[CONFIRM: date]`.
6. **Sort risks by score**, descending; ties by the earliest Review-by date. The top of the
   table is what the next program status report carries (`program-status-review`).
7. **Assumptions get verifiers.** Each assumption names what breaks if it is wrong, who
   verifies it, how, and by when. Unverified assumptions that age are where programs die
   quietly.
8. **Issues get next actions.** Each issue: impact, owner, next action, by when. The impact
   is the fact the input states; a consequence the input does not state is
   `[CONFIRM: impact]`, never inferred. A gap that belongs to another artifact (an unnamed
   rollback step, a missing dependency) is a proposal for that artifact, not a new `I-n`.
9. **Read-back pass.** Every risk row has score, signal (or "no early signal", carried to the
   roadmap), mitigation, fallback, owner, status, raised and review-by; every assumption a
   verifier, method and by-when; no rating defended with adjectives alone; no `DEP-n` minted
   here. Plus: every number sourced or `[CONFIRM]`; ISO dates; owners are people or
   `[CONFIRM: owner]`, never team names; only the registered ID prefixes
   (`shared/system-conventions.md` §ID prefixes); every table per the Output skeleton.
10. **Hand over.** Emit the RAID ending with its Import-target block. Answer questions. Wait.
    Never auto-run the next role's skill.

## Output binding

Bound to `shared/output-schemas/raid-log.md` (`metadata.output-schema`): its canonical shape
fixes the four tables, the "Proposed for the roadmap" line and the Handoff line; its rules
fix the scales, the sort and the ID discipline (`R-n`, `A-n`, `I-n` minted here; `DEP-n`
referenced). The Output skeleton below is that shape.

## Output skeleton

```markdown
# RAID — [program]

Kit 0.1.3 · Skill tpm/risk-raid-and-mitigations · Schema raid-log@0.1.3

## Risks
| ID | Risk | Likelihood | Impact | Score | Early-warning signal | Mitigation | Fallback | Owner | Status | Raised | Review by |
|---|---|---|---|---|---|---|---|---|---|---|---|

## Assumptions
| ID | Assumption | If wrong | Verifier | Method | By |
|---|---|---|---|---|---|

## Issues
| ID | Issue | Impact | Owner | Next action | By |
|---|---|---|---|---|---|

## Dependencies
| DEP-n (from the roadmap) | Depends on | Owning team | Status |
|---|---|---|---|

Proposed for the roadmap: [new dependency — unnumbered; `program-roadmap-and-deps` mints its DEP-n]

## Handoff
To: tpm/program-status-review (top risks) · Carries: [R-n / A-n / I-n / DEP-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
```

## Import target

Confluence — the program RAID page.

## Worked example

`tests/tpm/risk-raid-and-mitigations/fixture.md` — full input + expected artifact (synthetic).
Recorded run: `tests/results/run-2026-11-22-v0.1.0.md`.
