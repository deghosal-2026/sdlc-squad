# Output schema — PR description and rollback notes

Version: 0.1.3

Bound by: `sde/pr-plan-and-rollback-notes`.

The section headings are the same, in the same order, as the PR template in
`docs/GITHUB-TEMPLATES.md`. A PR body has no H1 — GitHub shows the PR title — so the
artifact starts at `## What this changes`.

## Canonical shape

```markdown
## What this changes

Kit 0.1.3 · Skill [role/skill] · Schema pr-description@0.1.3

[One line.] Serves: [REQ-n] · [T-n]
Closes #[CONFIRM: issue]
Out of scope: [what this PR deliberately does not contain]

## Implementation checklist (merge order)

- [ ] [T-n] migration: [name]
- [ ] [T-n] code with its tests: [scope]
- [ ] [T-n] flag wiring: [flag], default off

## Verification

| TC-n | Command | Expected output | Where (local / CI / staging) |
|---|---|---|---|
| TC-1 | [runnable command] | [from the paste, or CONFIRM: expected output] | local / CI / staging |

## Migration / backfill order

[Order, verification per step, reversibility — from the design; or "No data movement."]

## Rollback

- Rollback step: [verbatim from the design's §Rollback, in order]
- What rollback does **not** undo: [verbatim from the design]
- Blast radius if this is wrong (one-way or two-way door): [from the design or CONFIRM]

## Deploy / release

- Deploy step:
- Release gate (flag? canary? audience?):
- Flag owner + removal date (if flagged):

## Review

- [ ] Self-reviewed first (small, reviewable diff)
- [ ] Tests cover the change
- [ ] No secrets, no real customer data
- [ ] `nit:` used for non-blocking comments

## Handoff
To: [role/skill — e.g. sde/deploy-plan-and-release, or tpm/release-readiness-check for the rollback] · Carries: [T-n / TC-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
GitHub — the Pull Request description.
```

## Rules

- **One concern per PR.** A PR serving two concerns is two PRs; the description says which
  concern goes in the other PR.
- **Mints no IDs.** Checklist items are the design's `T-n`
  (`shared/output-schemas/technical-design-doc.md`) or `[CONFIRM: T-n]`; verification rows
  are the test plan's `TC-n` (`shared/output-schemas/test-plan-and-cases.md`) or
  `[CONFIRM: TC-n]`.
- **Merge order, not authoring order:** migrations → code with its tests → flag wiring
  (default off).
- **Verification is runnable (enforced).** Every row is a command with its expected output and
  where it runs. "Should work" is not verification.
- **Rollback is copied verbatim** from the design's §Rollback, or written
  `[CONFIRM: rollback from design §Rollback]`. The **does-not-undo** line is required.
- Migration order and Deploy / release lines are copied from the design and the deploy plan,
  or `[CONFIRM]` each — never re-derived here.
- Review boxes are ticked only on evidence. No H1; no HTML, no emoji (GitHub-paste clean).
- **Handoff.** The `## Handoff` line names the next skill, the IDs it carries, and the
  `[CONFIRM]` items still open (`usage/RELAY.md`). It is not part of the PR template body;
  like the Import target, delete it before pasting if the team does not want it in the PR.
- The import target is copied verbatim and is the last block of the reply.
