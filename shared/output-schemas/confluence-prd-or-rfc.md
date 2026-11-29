# Output schema — Confluence PRD page

Version: 0.1.3

Bound by: `pmt/draft-prd`, and `pmt/define-success-metrics` for its §Rollout & metrics block.

## Canonical shape

```markdown
# [Title]

Kit 0.1.3 · Skill [role/skill] · Schema confluence-prd-or-rfc@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: YYYY-MM-DD ·
> Reviewers: [CONFIRM: names]

## Problem & context
[What hurts, for whom, how often. The evidence behind the claim, each piece sourced.]

## Target users
[Who, described by behavior, not persona fluff, and what they do today instead.]

## Goals
- **G-1** [outcome, with its metric and direction; target from the user or [CONFIRM: target]]

## Non-goals
- [Explicitly out of scope for this phase, and why it stays out. Phasing goes in Rollout.]

## User journeys
| Step | User action | System behavior | Notes |
|---|---|---|---|

[Every row names a **user action**. A step with no user action is a **system note** — put those
in a short **System flow** paragraph below the table, not as a journey row.]

## Requirements
### Functional
- **REQ-1** [requirement, testable as an observable behavior]
### Non-functional
- **REQ-n** [performance, privacy, cost, compliance — each with its source or [CONFIRM]]

## Edge cases
| ID | Trigger | Expected behavior |
|---|---|---|
| EC-1 | ... | ... |

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | ... | [name or CONFIRM: owner] | YYYY-MM-DD |

## Rollout & metrics
[Phasing, flags, and the **product** metric this ships against (`M-n`, with baseline or
[CONFIRM: baseline]) and the guardrail that must not degrade. **Milestones are owned by the
TPM**: reference the program roadmap's `MS-n` (`program-roadmap.md`); do not assert release
dates here. The **engineering** metric (latency, error rate, saturation) belongs in the
design (`technical-design-doc.md` §Observability), not here.]

## Handoff
To: [role/skill — e.g. pmt/slice-mvp-and-stories, tpm/program-roadmap-and-deps or uxd/design-flows-and-specs for a PRD; pmt/draft-prd for a metrics block] · Carries: [REQ-n / G-n / EC-n / M-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
Confluence — the PRD page for this initiative.
```

## Rules

- Every number, name, and date in the body carries its source or a `[CONFIRM: ...]`.
- "Goals" name outcomes; "Non-goals" are first-class content, not a courtesy section.
- **Edge cases are required.** If none are known after asking, the table holds one row:
  `EC-1 | none identified yet | [CONFIRM: edge cases]`. Never drop the section.
- **Journey rows require a user action.** A row whose *User action* cell is `—` is a system
  note — move it to a **System flow** paragraph.
- **Milestones are TPM-owned.** The Rollout section **references** the program roadmap's
  `MS-n`; it does not assert release dates (RACI: *Program roadmap & milestone sequence* is
  **TPM A/R**).
- **The metric is the product outcome.** The engineering metric lives in the design's
  Observability section; the PRD carries the user/outcome metric (RACI: *Success metrics &
  guardrails* is **PMT A/R**).
- IDs follow `shared/system-conventions.md` §ID prefixes: this page mints `G-n`, `REQ-n`,
  `EC-n` and `Q-n`.
- **Handoff.** The `## Handoff` line, immediately before the Import target, names the next
  skill (`usage/RELAY.md` transitions), the IDs it carries, and every distinct `[CONFIRM]`
  item in the artifact, verbatim — never silently dropped (`usage/RELAY.md`).
