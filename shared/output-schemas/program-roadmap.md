# Output schema — Program roadmap

Version: 0.1.3

Bound by: `tpm/program-roadmap-and-deps`.

## Canonical shape

```markdown
# Program plan — [initiative]

Kit 0.1.3 · Skill [role/skill] · Schema program-roadmap@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: YYYY-MM-DD

## Milestones
| ID | Milestone | Target | Owning team | Definition of done | Source |
|---|---|---|---|---|---|
| MS-1 | ... | [team's own date, or CONFIRM: date] | [team or CONFIRM] | [observable] | [doc / paste] |

## Dependencies
| ID | Depends on | Owning team | Needed by | Blocks | Status | Slack | Notes |
|---|---|---|---|---|---|---|---|
| DEP-1 | ... | [team or CONFIRM] | YYYY-MM-DD | MS-n | agreed / in-conversation / not-started | [days or CONFIRM: slack] | ... |

## Critical path
[The ordered chain of `MS-n` / `DEP-n`, end to end. Name each zero-slack link (computed from
supplied dates) and each **unknown-slack** link (a date is missing), and what it blocks.]

## Program risks
| ID | Risk | Likelihood | Impact | Owner | Early-warning signal | Mitigation | Fallback |
|---|---|---|---|---|---|---|---|
| R-n | ... | H / M / L | H / M / L | [name or CONFIRM: owner] | ... | ... | ... |

[The top risks only, by their RAID log `R-n`. If no RAID log exists yet, the ID cell is
`[CONFIRM: R-n once the RAID log exists]`.]

## Handoff
To: [role/skill — e.g. sde/technical-design-and-breakdown for the DEP-n contracts, or sdm/sprint-planning-and-capacity] · Carries: [MS-n / DEP-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
Confluence — the program page.
Also: each Dependencies row becomes a Jira issue link on the epics, by hand.
```

## Rules

- **This page owns the milestone (`MS-n`) and dependency (`DEP-n`) IDs.** The PRD
  **references** them; it does not assert release dates (RACI: *Program roadmap & milestone
  sequence* and *Cross-team dependency commitments* are **TPM A/R**). Downstream artifacts
  (`jira-epic-and-stories`, `technical-design-doc`, the RAID log) reference these IDs — they
  never mint their own.
- **Risk IDs are the RAID log's.** `R-n` is minted in the RAID log; this page carries the top
  risks by those IDs.
- Every dependency names its **owning team** or `[CONFIRM]`; **slack** is `target − earliest
  ready date` when both dates are supplied, otherwise `[CONFIRM: slack]` — never assumed.
- The **critical path** is named end to end; **zero-slack** and **unknown-slack** links are
  flagged. A link is called zero-slack only from supplied dates.
- Cross-team by default: a multi-team feature lives **here**, not in one squad's sprint plan
  (see `usage/RELAY.md`, cross-team mode).
- **Handoff.** The `## Handoff` line, immediately before the Import target, names the next
  skill (`usage/RELAY.md` transitions), the IDs it carries, and every distinct `[CONFIRM]`
  item in the artifact, verbatim — never silently dropped (`usage/RELAY.md`).
