# Output schema — UX flow & interaction spec

Version: 0.1.3

Bound by: `uxd/design-flows-and-specs`. The PRD's journeys, the stories, the design, the
tests and the usability test reference its `FL-n`, `ST-n` and `A11Y-n` IDs; they do not bind
this schema.

## Canonical shape

```markdown
# UX flow spec — [Feature]

Kit 0.1.3 · Skill [role/skill] · Schema ux-flow-spec@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: YYYY-MM-DD · Serves: [REQ-n / US-n]

## Flows
| ID | User trigger | Steps (user action → what the screen shows) | Ends at | Serves |
|---|---|---|---|---|
| FL-1 | ... | 1. ... → ... 2. ... → ... | ST-n | REQ-n / US-n / EC-n |

[One row per journey. Every step names a user action; a system-only step goes in a short
**System flow** paragraph below the table. Every flow ends at a state in the inventory.]

## Screen & state inventory
| ID | Screen | State | What the user sees | Entered when | Serves |
|---|---|---|---|---|---|
| ST-1 | ... | Loading | ... | ... | FL-n |

[Every screen lists its **loading**, **content**, **empty** and **error** states, plus one
row per edge-case state. A state that cannot occur is one row `none — [reason]`. Copy not
supplied is `[CONFIRM: copy]`, never written for the user.]

## Interaction rules
| Element | Rule | Source |
|---|---|---|

[What the user can do and what happens: links, controls, focus, what never appears (a login
prompt, a personal-data field). Each rule carries its input source or `[CONFIRM: source]`.]

## Accessibility requirements
> Standard and level: [the user's, as given, or CONFIRM: accessibility standard]

| ID | Requirement | Applies to | Source | Verification |
|---|---|---|---|---|
| A11Y-1 | ... | ST-n / FL-n | ... | manual: [steps] / automated: [tool or job] / review: [who] |

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | ... | [name or CONFIRM: owner] | YYYY-MM-DD |

## Handoff
To: [role/skill — e.g. uxd/plan-usability-test, or sde/technical-design-and-breakdown] · Carries: [FL-n / ST-n / A11Y-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
Confluence — the design spec page for this initiative.
```

## Rules

- **Flows start at the user's trigger**, not at the feature, and every step names a user
  action. Each flow's *Serves* cell names the `REQ-n`, `US-n` or `EC-n` it serves, or
  `[CONFIRM: source]`. A flow that serves nothing is a defect or a requirement proposal for
  the PMT, not a new requirement here.
- **States are complete.** Each screen carries loading, content, empty and error, plus its
  edge-case states. Missing copy is `[CONFIRM: copy]`.
- **Accessibility level is the user's.** No conformance level or standard is asserted unless
  the user supplied it; otherwise the header line reads `[CONFIRM: accessibility standard]`.
  Each `A11Y-n` is an observable requirement with a verification type (`manual: <steps>`,
  `automated: <tool or job>`, `review: <who>`).
- **No visual design claims without input.** Colours, sizes, spacing and timings come from the
  user's design system or are `[CONFIRM]`; no numbers are proposed.
- **Requirements stay PMT's.** The spec references `REQ-n`; it never mints or rewrites one. A
  gap found while designing is an Open question, or a proposal for the PRD.
- IDs follow `shared/system-conventions.md` §ID prefixes: this spec mints `FL-n`, `ST-n`,
  `A11Y-n` and `Q-n`; it references `REQ-n`, `US-n`, `AC-n`, `EC-n` and `MS-n`.
- **Handoff.** The `## Handoff` line, immediately before the Import target, names the next
  skill (`usage/RELAY.md` transitions), the IDs it carries, and every distinct `[CONFIRM]`
  item in the artifact, verbatim — never silently dropped (`usage/RELAY.md`).
