---
name: design-flows-and-specs
description: "Produces one UX flow and interaction spec from an accepted PRD and its stories: FL-n flows that start at the user's trigger, a screen and state inventory (ST-n) covering loading, content, empty, error and edge-case states, interaction rules with their sources, and observable A11Y-n accessibility requirements, with the accessibility standard left to the user. Use when a designer says \"spec the flows\", \"what states does this screen need\", \"write the interaction spec\", or \"list the accessibility requirements\"."
metadata:
  role: uxd
  status: planned
  created: 2026-11-28
  output-schema: shared/output-schemas/ux-flow-spec.md
---

# design-flows-and-specs — UX flow & interaction spec

## What it produces

One flow spec bound to `shared/output-schemas/ux-flow-spec.md`: header · Flows · Screen &
state inventory · Interaction rules · Accessibility requirements · Open questions · Import
target.

## RACI row

`UX flows & interaction spec (incl. accessibility requirements)` — **UXD A/R**
(`shared/raci.md`); PMT C · TPM I · SDM I · SDE C · SRE — · SEC I · DAT I.

## Boundaries

- Does not write or change requirements — it references the PRD's `REQ-n`
  (`pmt/draft-prd`); a gap becomes an Open question or a proposal for the PMT.
- Does not slice stories — that is `pmt/slice-mvp-and-stories`.
- Does not design the system, the API or the data — that is
  `sde/technical-design-and-breakdown`; the spec uses the contract as given.
- Does not test with users — that is `uxd/plan-usability-test`.

## Inputs required

- The accepted PRD: `REQ-n`, `EC-n`, the journeys and non-goals (paste-shaped)
- The stories and their acceptance criteria, `US-n` / `AC-n`, when they exist (paste-shaped)
- The screens and entry points in scope this phase (user's own facts)
- The fields each screen may show: the contract, or `[CONFIRM: response fields]` (paste-shaped)
- The org's accessibility standard and level, if any (user's own facts)
- Copy, if written; the design system's components and tokens, if any (user's own facts)
- Owner for the header (user's own facts)

## Clarifying questions when inputs are missing

Ask up to 3, then draft with `[CONFIRM]`:

1. Which screens and entry points are in scope this phase, and what may each screen show?
2. Which accessibility standard and level does your org hold this product to, if any?
3. Is copy written for the empty, error and edge-case states, or should it stay `[CONFIRM]`?

## Steps

1. **Pin the scope.** List the screens and entry points from the inputs. A screen the inputs
   do not name is out of scope, or an Open question.
2. **Header.** Status · Owner (the user's name or `[CONFIRM: name]`) · Last updated (the input's ISO
   date, or `[CONFIRM: date]`) · Serves (the `REQ-n` / `US-n` the spec covers).
3. **Flows.** One `FL-n` per journey the brief names; a flow or state the brief does not
   name is a `Q-n`, not an `FL-n` or `ST-n` (a branch of a named flow stays in that flow, unless an `EC-n` in the input gives it its
   own trigger; then it is its own `FL-n`).
   Start at the user's trigger; every step is a user
   action and what the screen then shows. End each flow at an `ST-n`. Fill *Serves* from the
   inputs. A system-only step goes in the System flow paragraph.
4. **Screen & state inventory.** For each screen, one `ST-n` per state: loading, content,
   empty, error, and one per edge case (`EC-n`). A state that cannot occur is a row
   `none — [reason]`. Show only the fields the contract gives; copy not supplied is
   `[CONFIRM: copy]`.
5. **Interaction rules.** What the user can do on each element and what happens, and what
   never appears (for example a login prompt or a personal-data field, where a `REQ-n` says
   so). Each rule names its source.
6. **Accessibility requirements.** The header line carries the user's standard and level, or
   `[CONFIRM: accessibility standard]`. Each `A11Y-n` is an observable requirement the user
   asked for, tied to the states it applies to, with a verification type. Never assert a
   conformance level the user did not give.
7. **Open questions.** `Q-n` rows for every gap found: missing copy decisions, unclear
   states, requirement gaps for the PMT. Owner and needed-by from the user or `[CONFIRM]`;
   a name that appears in the input in another role (the PRD's author) is not an owner
   unless the input assigns the question to them.
8. **Read-back pass.** Every flow starts at a user trigger and ends at an `ST-n`; every screen
   has its loading, content, empty and error rows; no field beyond the contract; no copy
   written for the user; no accessibility level asserted; plus: every number sourced or
   `[CONFIRM]`; ISO dates; owners named or `[CONFIRM: owner]`; only the registered ID
   prefixes (`shared/system-conventions.md` §ID prefixes); every table per the Output
   skeleton.
9. **Hand over.** Emit the artifact ending with its Import-target block. Answer questions.
   Wait. Never auto-run the next role's skill.

## Output binding

`shared/output-schemas/ux-flow-spec.md` — verbatim structure, all rules. This spec mints
`FL-n`, `ST-n`, `A11Y-n` and `Q-n`; it references `REQ-n`, `US-n`, `AC-n`, `EC-n` and `MS-n`.

## Output skeleton

Header line:

`> Status: Draft · Owner: [CONFIRM: name] · Last updated: YYYY-MM-DD · Serves: [REQ-n / US-n]`

Flows:

| ID | User trigger | Steps (user action → what the screen shows) | Ends at | Serves |
|---|---|---|---|---|

Screen & state inventory:

| ID | Screen | State | What the user sees | Entered when | Serves |
|---|---|---|---|---|---|

Interaction rules:

| Element | Rule | Source |
|---|---|---|

Accessibility requirements, under the line `> Standard and level: …`:

| ID | Requirement | Applies to | Source | Verification |
|---|---|---|---|---|

Open questions:

| ID | Question | Owner | Needed by |
|---|---|---|---|

Handoff, the `## Handoff` section just before the Import target:

To: [role/skill — e.g. uxd/plan-usability-test, or sde/technical-design-and-breakdown] · Carries: [FL-n / ST-n / A11Y-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target

Confluence — the design spec page for this initiative.

## Worked example

`tests/uxd/design-flows-and-specs/fixture.md` — full input + expected artifact (synthetic end
to end: the guest status page for the fictional Meridian Outfitters). Recorded run: `tests/results/run-2026-11-28-v0.1.3-r2.md`, not every
check passed, so the skill stays `planned`.