# Output schema — Usability test plan or read-back

Version: 0.1.3

Bound by: `uxd/plan-usability-test`. Two runs, one artifact each: the **plan run** mints
`UT-n` tasks; the **read-back run** references them and mints `UI-n` issues. The flow spec and
the stories reference `UI-n`; they do not bind this schema.

## Canonical shape — plan run

```markdown
# Usability test plan — [Feature]

Kit 0.1.3 · Skill [role/skill] · Schema usability-test@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: YYYY-MM-DD · Run: plan ·
> Tests: [FL-n / ST-n]

## Objective & decision
[The one decision this test informs, in one or two sentences.]

## Method & logistics
| Item | Value | Source |
|---|---|---|
| Method | ... | ... |
| Prototype / build | ... | ... |
| Session length | ... | ... |
| Session dates | YYYY-MM-DD to YYYY-MM-DD | ... |
| Moderator | ... | ... |
| Observers | ... | ... |
| Consent & recording | [the user's terms or CONFIRM: consent terms] | ... |
| Read-back due | YYYY-MM-DD | ... |

## Participants
| Criterion | Value | Source |
|---|---|---|
| Number | ... | ... |
| Include | ... | ... |
| Exclude | ... | ... |
| Recruiter | [name or CONFIRM: recruiter] | ... |

## Tasks
| ID | Scenario (as read to the participant) | Tests | Success criterion (observable) | Pass threshold |
|---|---|---|---|---|
| UT-1 | ... | FL-n / ST-n | ... | [the user's or CONFIRM: pass threshold] |

## Measures & severity scale
[What is recorded per task (completed unaided / completed with help / not completed, and
verbatims), and the severity scale the read-back will use: the user's own, or the kit's three
labels below.]

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|

## Handoff
To: [role/skill — this skill's read-back run, with the session notes] · Carries: [UT-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
Confluence — the research page for this initiative.
```

## Canonical shape — read-back run

```markdown
# Usability test read-back — [Feature]

> Status: Draft · Owner: [CONFIRM: name] · Last updated: YYYY-MM-DD · Run: read-back ·
> Plan: [UT-n from the plan]

## Sessions
| Participant | Date | Segment | Notes source |
|---|---|---|---|
| P-1 | YYYY-MM-DD | ... | ... |

## Task results
| Task | Attempted | Completed unaided | Completed with help | Not completed | Source |
|---|---|---|---|---|---|
| UT-1 | n | n | n | n | ... |

## Issues
| ID | Issue (observed behavior) | Task / flow / state | Severity | Seen in | Evidence | Proposed change |
|---|---|---|---|---|---|---|
| UI-1 | ... | UT-n / FL-n / ST-n | ... | P-n, P-n | "verbatim" (P-n) | proposal for FL-n / ST-n |

## Verbatims
| Participant | Task | Verbatim |
|---|---|---|

## What this test cannot say
[Its limits as a labeled section: the sample, the prototype, the recruit.]

## Handoff
To: [role/skill — e.g. uxd/design-flows-and-specs for the revision; the PMT decides requirement changes] · Carries: [UI-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
Confluence — the research page for this initiative.
```

## Rules

- **One run per artifact.** A plan and its read-back are two artifacts, run separately.
- **Tasks are scenarios, not instructions.** A task names the participant's goal, never the
  control to press. Each `UT-n` names the `FL-n` or `ST-n` it tests, and an observable success
  criterion. The pass threshold is the user's or `[CONFIRM: pass threshold]`, never proposed.
- **Participants are pseudonymised.** P-1 … P-n, numbered within the read-back; never a name,
  email or account ID.
- **Counts from the notes only.** Every count in Task results traces to the pasted notes. No
  percentage beyond arithmetic on those counts, no claim beyond the sample, no significance.
- **Severity scale.** The user's own, or the kit's labels: **Blocker** (the participant could
  not complete the task), **Major** (completed only with help or a workaround), **Minor**
  (completed, with hesitation or a stated concern). Every issue carries a label and its
  evidence.
- **Changes are proposals.** A proposed change to the flow spec names the `FL-n` or `ST-n` it
  would change; it does not re-number or rewrite them.
- IDs follow `shared/system-conventions.md` §ID prefixes: the plan mints `UT-n` and `Q-n`; the
  read-back mints `UI-n` and numbers `P-n` within it; both reference `FL-n`, `ST-n` and
  `A11Y-n`.
- **Handoff.** The `## Handoff` line, immediately before the Import target, names the next
  skill (`usage/RELAY.md` transitions), the IDs it carries, and every distinct `[CONFIRM]`
  item in the artifact, verbatim — never silently dropped (`usage/RELAY.md`).
