---
name: program-roadmap-and-deps
description: "Builds one program plan for a multi-team initiative: a milestones table with each owning team's own dates, the DEP-n cross-team dependency table with owners, needed-by dates and slack, the critical path with zero- or unknown-slack links flagged, and top program risks with early-warning signals; it owns the milestone and DEP-n IDs others reference. Use when a TPM says \"build the roadmap\", \"map dependencies\", \"what is the critical path\", or \"sequence these teams\"."
metadata:
  role: tpm
  status: built
  created: 2026-11-22
  output-schema: shared/output-schemas/program-roadmap.md
---

# program-roadmap-and-deps — program plan + dependency graph

## What it produces

One program plan bound to `shared/output-schemas/program-roadmap.md`: a **Milestones** table,
a **Dependencies** table, the **critical path** named end to end, and the top **program
risks**. This page mints the `MS-n` and `DEP-n` IDs every other artifact references.

## RACI row

`Program roadmap & milestone sequence` — **TPM A/R** (`shared/raci.md`); PMT C · SDM C ·
SDE I · UXD I · SRE I · SEC I · DAT I.
`Cross-team dependency commitments` — **TPM A/R** (`shared/raci.md`); PMT I · SDM C · SDE C · UXD — · SRE I · SEC — · DAT —.
One skill, two rows.

## Boundaries

- Sequences milestones and dependencies; does not rate or mint risks — `R-n` comes from
  `tpm/risk-raid-and-mitigations`, and this page carries only the top ones by those IDs.
- Does not commit sprint capacity — that is `sdm/sprint-planning-and-capacity`.
- Does not set requirements; the PRD (`pmt/draft-prd`) references `MS-n`, it does not assert
  release dates.

## Inputs required

- The initiative's PRDs/designs (link or paste)
- Participating teams and their calendars/PTO windows/freeze dates (user's facts)
- Known dependencies, with owners and dates where they exist (user's facts)
- Each team's own duration or ready date for its move (slack is computed only from these)
- The RAID log, if one exists (paste; its `R-n` IDs are reused for the top risks)

## Clarifying questions when inputs are missing

Ask up to 3, then draft with `[CONFIRM]`:

1. Which teams must move before the first milestone — and who, by name, owns each move?
2. What ready date or duration has each team given for its move?
3. Which known dependencies have no owner or no date yet?

## Steps

1. **Pin the initiative.** Name it from the PRD; list participating teams. If teams are
   unknown, ask before drafting — the whole artifact is team-shaped.
2. **Enumerate milestones.** `MS-n` from the PRD's phasing, per the schema's columns: milestone,
   target date, owning team, definition of done, source. A date with no team behind it
   is `[CONFIRM: date from <team>]`.
3. **Build the dependency table.** A `DEP-n` is work owned by a team other than the one
   delivering the milestone; the delivering team's own work is a milestone, not a dependency.
   `DEP-n` per the schema's columns: depends on · owning team
   (team name or `[CONFIRM: team]`) · needed by (ISO date) · blocks (which `MS-n`) · status
   (`agreed / in-conversation / not-started`) · slack · notes. Every row an owner or
   `[CONFIRM]`; "TBD" is not a status.
4. **Trace the critical path.** The longest dependent chain through the milestones. Name it
   end to end (`MS-1 → MS-2 → MS-3`), and say what it blocks. Use only edges the input
   supplies (a `DEP-n`'s "blocks", a stated "after"); a link the input does not give is
   written `[CONFIRM: edge MS-n → MS-n]`, never asserted.
5. **Compute slack per link.** Slack = target − earliest ready date, **only** when both dates
   were supplied; otherwise `[CONFIRM: slack]` and the link is flagged **unknown slack**.
   Zero-slack links are flagged every time — silently accepting zero slack is the classic
   drift — but a link is called zero-slack only from supplied dates.
6. **Cross-check against risks.** Open risks that touch the path go in the Program risks table
   by their RAID log `R-n` (`risk-raid-and-mitigations` mints them); with no RAID log yet, the
   ID cell is `[CONFIRM: R-n once the RAID log exists]`. Likelihood, impact, owner,
   early-warning signal, mitigation and fallback are each copied from its RAID row, or
   `[CONFIRM]` per field when no RAID log exists.
7. **Read-back pass.** No date without a team behind it; every `DEP` has an owner; every
   zero-slack and unknown-slack link called out; no slack figure without both dates; no
   invented team names or calendar facts. Plus: every number sourced or `[CONFIRM]`; ISO
   dates; owner cells (the status line, risk owners) are people or `[CONFIRM: owner]`, never
   team names — teams belong in the Owning team column only; only the registered ID prefixes
   (`shared/system-conventions.md` §ID prefixes); every table per the Output skeleton.
8. **Hand over.** Emit the roadmap ending with its Import-target block. Answer questions.
   Wait. Never auto-run the next role's skill.

## Output binding

`shared/output-schemas/program-roadmap.md` — verbatim structure, all rules. This page **owns**
the milestone (`MS-n`) and `DEP-n` IDs; the PRD and downstream artifacts reference them.

## Output skeleton

Verbatim from `shared/output-schemas/program-roadmap.md`:

```markdown
# Program plan — [initiative]

Kit 0.1.3 · Skill tpm/program-roadmap-and-deps · Schema program-roadmap@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: YYYY-MM-DD

## Milestones
| ID | Milestone | Target | Owning team | Definition of done | Source |
|---|---|---|---|---|---|

## Dependencies
| ID | Depends on | Owning team | Needed by | Blocks | Status | Slack | Notes |
|---|---|---|---|---|---|---|---|

## Critical path
[The ordered chain of `MS-n` / `DEP-n`, end to end; each zero-slack and unknown-slack link
named, and what it blocks.]

## Program risks
| ID | Risk | Likelihood | Impact | Owner | Early-warning signal | Mitigation | Fallback |
|---|---|---|---|---|---|---|---|

## Handoff
To: [role/skill — e.g. sde/technical-design-and-breakdown for the DEP-n contracts, or sdm/sprint-planning-and-capacity] · Carries: [MS-n / DEP-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
```

## Import target

Confluence — the program page.
Also: each Dependencies row becomes a Jira issue link on the epics, by hand.

## Worked example

`tests/tpm/program-roadmap-and-deps/fixture.md` — full input + expected artifact (synthetic:
the same order-status initiative). Recorded run:
`tests/results/run-2026-11-22-v0.1.0.md`. Condensed shape:

```markdown
Input: "PRD accepted. Checkout owns status events, Notifications owns the guest
email template. Launch before the change freeze."

→ # Program plan — order-status self-service
  ## Milestones — MS-1 status events (Checkout, [CONFIRM: date]) → MS-2 guest email
     template (Notifications, [CONFIRM: date]) → MS-3 launch (before freeze [CONFIRM: freeze date])
  ## Dependencies — DEP-1 status events · Checkout · blocks MS-2 · slack [CONFIRM: slack]
  ## Critical path — MS-1 → MS-2 → MS-3; MS-2 → MS-3 is unknown slack
     [CONFIRM: Notifications date] — flagged
  ## Program risks — [CONFIRM: R-n once the RAID log exists] · owner [CONFIRM: owner]
  ## Import target — Confluence program page; Also: Jira dependency links
```
