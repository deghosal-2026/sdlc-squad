# Output schema — Jira epic and stories

Version: 0.1.3

Bound by: `pmt/slice-mvp-and-stories`.

## Canonical shape

```markdown
# Epic: [Summary]

Kit 0.1.3 · Skill [role/skill] · Schema jira-epic-and-stories@0.1.3

| Field | Value |
|---|---|
| Epic key | [CONFIRM: assigned by Jira on import] |
| Type | Epic |
| Priority | [a value on the org's scale, or [CONFIRM: priority]] |
| Business value | [the outcome it serves, one line] |
| Success metric | [the PRD's M-n, linked or inline] |

## Why
[Two to four sentences from the PRD. No new claims.]

## Stories

MVP: [US-n … US-n — the smallest set that moves the success metric; later: US-n …, with the
reason.]
Order: [one line — why the stories run in this order.]

[**Stories only.** An Epic — or any non-story — goes in its own epic record, never a row here.
Each story names the **requirement (`REQ-n`)** it serves.]

| ID | Summary | Type | Priority | Size | Dependencies | Serves |
|---|---|---|---|---|---|---|
| US-1 | ... | Story | ... | [user's scale or CONFIRM: size] | DEP-1 | REQ-1 |
| US-2 | ... | Story | ... | ... | — | REQ-2 |

### US-1 — [Summary]
**Description:** [user-valued outcome, one paragraph, no implementation.]
**Acceptance criteria:**
- **AC-1** Given [precondition] when [action] then [observable result].
**Dependencies:** DEP-1 [what and from whom]

## Dependencies

[**Reference the TPM's `DEP-n`** from the program roadmap (`program-roadmap.md`) — do not mint
new dependency IDs here. *Cross-team dependency commitments* are **TPM A/R**. Columns match the
roadmap's, with *Blocks* naming stories.]

| ID | Depends on | Owning team | Needed by | Blocks | Status |
|---|---|---|---|---|---|
| DEP-1 | ... | [team or CONFIRM] | YYYY-MM-DD | US-1 | agreed / in-conversation / not-started |

## Handoff
To: [role/skill — e.g. sdm/sprint-planning-and-capacity, or sde/technical-design-and-breakdown] · Carries: [US-n / AC-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
Jira — choose **one** per run: CSV bulk import of the Stories table, **or** per-ticket paste of
each story block. Never both (`shared/destinations/jira.md`); the artifact names the one chosen.
```

## Rules

- Stories are vertical slices: each ships an observable user or consumer outcome end to end.
  A story that only changes a database column is a task, not a story — say so instead of
  dressing it up.
- Size only in the user's supplied scale (points or T-shirt); `[CONFIRM: size]` if none was
  given. The legend for the scale is stated once, below the table.
- Every dependency row names the team/person or `[CONFIRM]`.
- CSV-ready: keep pipe characters out of cell bodies, or export the story table as CSV on
  request.
- **Stories table holds stories only.** An `Epic` (or any non-story) goes in its own epic
  record, never a row here — it breaks the schema and the CSV import.
- **Reference the TPM's `DEP-n`.** Dependencies point at the program roadmap's IDs; do not
  mint new ones here (*Cross-team dependency commitments* are **TPM A/R**). A dependency the
  roadmap lacks is `[CONFIRM: DEP-n from the program roadmap]`.
- **Traceability.** Every story names the requirement (`REQ-n`) it serves in the *Serves*
  column, so `REQ-n → US-n → T-n` is followable.
- **Every table row has its story block**, and every story block has a table row.
- IDs follow `shared/system-conventions.md` §ID prefixes: this artifact mints `US-n` and
  `AC-n` (numbered within the artifact) and references `REQ-n`, `M-n` and `DEP-n`.
- **Handoff.** The `## Handoff` line, immediately before the Import target, names the next
  skill (`usage/RELAY.md` transitions), the IDs it carries, and every distinct `[CONFIRM]`
  item in the artifact, verbatim — never silently dropped (`usage/RELAY.md`).
