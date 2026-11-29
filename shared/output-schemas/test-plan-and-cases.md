# Output schema — Test plan and cases

Version: 0.1.3

Bound by: `sde/generate-test-ideas-and-cases`. Other skills (PR plan, deploy plan, launch
checklist) reference its `TC-n` IDs in verification tables of their own; they do not bind this
schema.

## Canonical shape

```markdown
# Test plan — [Feature]

Kit 0.1.3 · Skill [role/skill] · Schema test-plan-and-cases@0.1.3

> Scope: [what is in test] · Out of scope: [what is not, and why]

## Test matrix
| ID | Layer | Scenario | Preconditions / input | Expected result | Verification | Serves |
|---|---|---|---|---|---|---|
| TC-1 | Unit | ... | ... | ... | automated: [framework / job] | REQ-n / AC-n / FM-n |
| TC-2 | Integration | ... | ... | ... | ... | ... |
| TC-3 | Contract / API | ... | ... | ... | ... | ... |
| TC-4 | End-to-end / smoke | ... | ... | ... | ... | ... |
| TC-5 | Non-functional / failure injection | ... | ... | ... | ... | ... |

[One row per case. Every layer appears at least once; an empty layer is one row
`none — [reason]`.]

## Coverage notes
[What the matrix does not cover, each with the reason: cost, flakiness, environment.]

## Handoff
To: [role/skill — e.g. sde/pr-plan-and-rollback-notes, or sde/deploy-plan-and-release] · Carries: [TC-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
Jira — the QA / test checklist.
Also: the Test matrix pastes into the PR's test-plan section.
```

## Rules

- Layers are fixed, spelled exactly: `Unit` · `Integration` · `Contract / API` ·
  `End-to-end / smoke` · `Non-functional / failure injection`.
- A case states its verification type, one of `automated: <framework or job>`,
  `manual: <steps>`, `review: <who>`. "Hopefully" is not a verification.
- Failure injection cases name the injected fault (timeout, 5xx, partial write, poison
  message). Detecting a fault is not injecting one.
- Negative paths are not optional: every happy-path row implies at least one failure-path row,
  or a stated reason — contract cases included.
- **Traceability.** Every case's *Serves* cell names the `REQ-n`, `AC-n` or `FM-n` it checks,
  or `[CONFIRM: source]`.
- IDs follow `shared/system-conventions.md` §ID prefixes: this plan mints `TC-n`.
- **Handoff.** The `## Handoff` line, immediately before the Import target, names the next
  skill (`usage/RELAY.md` transitions), the IDs it carries, and every distinct `[CONFIRM]`
  item in the artifact, verbatim — never silently dropped (`usage/RELAY.md`).
