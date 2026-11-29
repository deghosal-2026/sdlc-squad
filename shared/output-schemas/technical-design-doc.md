# Output schema — Technical design doc / RFC section

Version: 0.1.3

Bound by: `sde/technical-design-and-breakdown`.

## Canonical shape

```markdown
# Design: [Title]

Kit 0.1.3 · Skill [role/skill] · Schema technical-design-doc@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: YYYY-MM-DD · Serves: [REQ-n / US-n]

## Affected modules / services
| Service / repo / path | Change | Risk |
|---|---|---|

[Every claim about existing code carries its source: the file path and symbol it was read
from, or [CONFIRM: read the code].]

## Data model & API / contract changes
[Schema before/after; endpoint or event signatures; backwards-compatibility notes. Breaking
changes are named as such.]

## Flow
[Numbered sequence, text only: actor → step → observable state change.]

## External dependencies
| DEP-n (from the program roadmap) | What this design needs | Owning team |
|---|---|---|

[Reference the roadmap's `DEP-n`; never mint one here. A dependency the roadmap lacks is
listed as `[CONFIRM: DEP-n from the program roadmap]`.]

## Failure modes & edge cases
| ID | Trigger | Behavior | Detection |
|---|---|---|---|
| FM-1 | ... | ... | [metric, condition, log, or event] |

## Observability
[What is logged/metric'd/alerted, and the query or dashboard that shows it. This is where the
**engineering** metric lives (latency, error rate, saturation); the PRD carries the product
metric.]

## Security & privacy
[Data touched, who can reach it, what is exposed unauthenticated, and the abuse case. "None"
only with the reason.]

## Rollback
[Named steps, in order, back to the last good state — including what rollback does **not**
undo (data written, caches, consumers). "Revert the PR" is a step, not a plan.]

## Alternatives considered
| Option | Why not |
|---|---|

[A choice worth recording on its own becomes a decision record (`decision-record.md`).]

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|

## Sub-tasks (Jira-ready)
| ID | Task | Scope | DoD | Depends on | Serves | Owner |
|---|---|---|---|---|---|---|
| T-1 | ... | [files/services] | [observable completion] | — | [US-n / REQ-n] | [name or CONFIRM: owner] |

## Handoff
To: [role/skill — e.g. sde/generate-test-ideas-and-cases, sec/threat-model-and-security-review, or sdm/sprint-planning-and-capacity for sizes] · Carries: [FM-n / T-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
Confluence — the RFC / tech design page.
Also: the Sub-tasks table imports as Jira sub-tasks; link the page from the GitHub tracking issue.
```

## Rules

- **Cite or `[CONFIRM]` (enforced).** Every claim about existing code names a **file path and a
  symbol** (or quotes the code). An *Affected modules* row that names only a component or
  service — no path, no symbol — is **incomplete**: add the path/symbol, or mark
  `[CONFIRM: read the code]`. A design with **zero file paths and zero `[CONFIRM]`s** is a defect.
- **Detection is mandatory (enforced).** Every failure-mode row carries a **detection path** — a
  metric, condition, log, or event. A test is not a detection path. A row whose *Detection*
  cell is `—` is an **incomplete row**: fill it or split the row.
- **Traceability (enforced).** Every sub-task's *Serves* cell names the story (`US-n`) or
  requirement (`REQ-n`) it serves, so `REQ-n → US-n → T-n` is followable; `[CONFIRM: source]`
  if none was supplied.
- Every task has a Definition of Done observable by someone other than its author, and an
  *Owner* cell holding a name or `[CONFIRM: owner]`, never a role title.
- IDs follow `shared/system-conventions.md` §ID prefixes: this design mints `T-n`, `FM-n` and
  `Q-n`, and references `REQ-n`, `US-n` and `DEP-n`.
- **Handoff.** The `## Handoff` line, immediately before the Import target, names the next
  skill (`usage/RELAY.md` transitions), the IDs it carries, and every distinct `[CONFIRM]`
  item in the artifact, verbatim — never silently dropped (`usage/RELAY.md`).
