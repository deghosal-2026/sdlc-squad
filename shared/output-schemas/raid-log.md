# Output schema — RAID log

Version: 0.1.3

Bound by: `tpm/risk-raid-and-mitigations`.

## Canonical shape

```markdown
# RAID — [program]

Kit 0.1.3 · Skill [role/skill] · Schema raid-log@0.1.3

## Risks
| ID | Risk | Likelihood | Impact | Score | Early-warning signal | Mitigation | Fallback | Owner | Status | Raised | Review by |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R-1 | ... | H / M / L | H / M / L | [L × I, H=3 M=2 L=1] | [observable, or "no early signal"] | [reduces likelihood] | [if it happens anyway] | [name or CONFIRM: owner] | open / mitigating / closed | [YYYY-MM-DD or CONFIRM: date] | [YYYY-MM-DD or CONFIRM: date] |

## Assumptions
| ID | Assumption | If wrong | Verifier | Method | By |
|---|---|---|---|---|---|
| A-1 | ... | [what breaks] | [name or CONFIRM: owner] | [how it is checked] | [YYYY-MM-DD or CONFIRM: date] |

## Issues
| ID | Issue | Impact | Owner | Next action | By |
|---|---|---|---|---|---|
| I-1 | ... | [as the input states, or CONFIRM: impact] | [name or CONFIRM: owner] | ... | [YYYY-MM-DD or CONFIRM: date] |

## Dependencies
| DEP-n (from the roadmap) | Depends on | Owning team | Status |
|---|---|---|---|
| DEP-1 | ... | [team or CONFIRM] | agreed / in-conversation / not-started |

Proposed for the roadmap: [new dependency — unnumbered; `program-roadmap-and-deps` mints its DEP-n]

## Handoff
To: tpm/program-status-review (top risks) · Carries: [R-n / A-n / I-n / DEP-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
Confluence — the program RAID page.
```

## Rules

- **This log mints `R-n`, `A-n` and `I-n`** (`shared/system-conventions.md` §ID prefixes), in
  order, continuing any prior RAID's numbering — prior IDs are kept, never re-numbered.
  `DEP-n` is **referenced** verbatim from the program roadmap
  (`shared/output-schemas/program-roadmap.md`), or written
  `[CONFIRM: DEP-n from the program roadmap]`. A new dependency goes on the
  "Proposed for the roadmap" line, unnumbered.
- **One kind per row.** A row that is a risk and an issue at once is split into two rows.
- **Fixed scales.** Likelihood and impact are H / M / L; Score = likelihood × impact with
  H = 3, M = 2, L = 1. Risks sort by score, descending; ties by the earliest Review-by date.
- **Every risk row is whole:** score, early-warning signal (or "no early signal", carried to
  the roadmap's critical-path notes), mitigation **and** fallback, owner, status, raised and
  review-by dates.
- **Every assumption** names what breaks if it is wrong, its verifier, method and by-when.
- **Every issue** names its impact as the input states it (otherwise `[CONFIRM: impact]`),
  owner, next action and by-when. A gap that belongs to another artifact is a proposal for
  that artifact, not a new `I-n`.
- Owners are real names or `[CONFIRM: owner]`, never a team or role title. Dates are ISO or
  `[CONFIRM: date]`.
- **Handoff.** The `## Handoff` line names the next skill, the IDs it carries, and the
  `[CONFIRM]` items still open — never silently dropped (`usage/RELAY.md`).
- The import target is copied verbatim and is the last block of the reply.
