---
name: technical-design-and-breakdown
description: "Produces a technical design grounded in pasted code: affected modules cited by file path and symbol or [CONFIRM], data-model and API contract changes, flow, failure modes each with a detection path, observability, ordered rollback, and Jira-ready T-n sub-tasks with DoD traced to REQ-n/US-n. Use when a PRD or story is accepted and an SDE asks for a design doc, RFC, architecture plan, or \"break this into tasks\"."
metadata:
  role: sde
  status: built
  created: 2026-11-22
  output-schema: shared/output-schemas/technical-design-doc.md
---

# technical-design-and-breakdown — RFC section + Jira-ready sub-tasks

## What it produces

One technical design bound to `shared/output-schemas/technical-design-doc.md`: Affected
modules / services · Data model & API / contract changes · Flow · External dependencies ·
Failure modes & edge cases · Observability · Security & privacy · Rollback · Alternatives
considered · Open questions — plus a Jira-ready sub-task table (`T-n`) with scope, Definition
of Done, *Serves* and *Owner* per task.

## RACI row

`Technical design & breakdown` — **SDE A/R** (`shared/raci.md`); PMT C · TPM I · SDM C · UXD I · SRE C · SEC C · DAT I.

## Boundaries

- Does not re-author the requirement: a requirement/design disagreement is flagged as a
  question for PMT (`pmt/draft-prd`).
- Does not mint `DEP-n`: cross-team needs reference the program roadmap
  (`tpm/program-roadmap-and-deps`).
- Does not write test cases (`sde/generate-test-ideas-and-cases`), the PR description
  (`sde/pr-plan-and-rollback-notes`) or the rollout ladder (`sde/deploy-plan-and-release`);
  it hands them the `FM-n`, `T-n` and §Rollback they reuse.
- Does not commit the tasks to a sprint — that is `sdm/sprint-planning-and-capacity`.

## Inputs required

- The requirement: PRD excerpt or story, with its `REQ-n` / `US-n` (paste)
- The code the change touches: repository paths, files, services (paste or paths — unread
  code is `[CONFIRM]`)
- Existing contracts: API schemas, data models, event formats (paste)
- The undo mechanics the platform offers: flag platform, migration reversibility, deploy
  revert (user's facts)
- Known constraints: performance, compliance, cost (user's facts)
- The program roadmap's `DEP-n` rows that touch this work, where one exists (paste)
- Engineering guardrails named by `pmt/define-success-metrics` (if run)
- The SRE's SLO doc (`SLI-n`, `sre/define-slos-and-error-budgets`) and the SEC threat model
  (`TM-n`, `sec/threat-model-and-security-review`), where they exist (paste)

## Clarifying questions when inputs are missing

Ask up to 3, then draft with `[CONFIRM]`:

1. Which service owns this today — may I have the paths or pasted code, or shall I mark
   them `[CONFIRM]`?
2. May I have the existing contracts it touches — API schema, data model, event format?
3. What undo mechanics exist here — a flag platform, reversible migrations, deploy revert —
   and what constraints apply (performance, compliance, cost)?

## Steps

0. **Redact first.** Never as a note outside the artifact: if the paste still carries personal data, add a `Q-n` inside the artifact asking the user to remove customer data, credentials and internal
   hostnames from pasted code, logs and schemas before pasting (`docs/EXPORTS.md`
   §Redaction).
1. **Pin the requirement.** Restate the `REQ-n` / story being served in one line. If the
   requirement and the design disagree, that is a requirement question — flag it, never
   re-author the requirement.
2. **Read what was supplied.** When no code is pasted, still design: propose the API, data
   model, flow and states as `Proposed:` rows and mark only the facts about existing code
   `[CONFIRM: read the code]`. Carry the PRD's `REQ-n`, the stories' `US-n` and the metrics'
   `M-n` into Serves. Label every cell that states proposed behaviour (a failure mode's
   Behavior, a state, a retry) `Proposed:` too, unless the input states it. Quote the pasted code/schema lines the design relies on. Every
   claim about existing behavior carries its path and symbol. Unread code is `[CONFIRM]` —
   describing a file you never saw is the classic drift.
3. **Affected modules table.** Path/service · change · risk. Each risk cell ties to a failure
   mode row below.
4. **Data model & contract changes.** Before/after shapes — schema, endpoint or event
   signatures, backwards-compatibility notes. Breaking changes are named as such.
5. **Flow.** Numbered sequence: actor → step → observable state change. Text only.
6. **External dependencies.** Each cross-team need, by the program roadmap's `DEP-n`; a need
   the roadmap lacks is `[CONFIRM: DEP-n from the program roadmap]`. Never mint a `DEP-n`.
7. **Failure modes.** `FM-n` table: trigger · behavior · detection. Every success path names
   its failure paths; a failure without a detection path is an incomplete row. Tolerances
   (staleness, retry windows) come from the inputs or are `[CONFIRM: tolerance]`.
8. **Observability.** What is logged/metric'd/alerted + the query or dashboard that shows
   it, including the **engineering** metric (latency, error rate, saturation), and each
   such guardrail with its threshold from the user or `[CONFIRM: threshold]`. "We'll
   notice" is not detection; a dashboard not supplied is `[CONFIRM: link]`.
   When the SRE's SLO doc is supplied, each engineering metric it covers references its
   `SLI-n` verbatim (never minted here); otherwise the threshold stays from the user or
   `[CONFIRM: threshold]`.
9. **Security & privacy.** Data touched, who can reach it, what is exposed unauthenticated,
   and the abuse case. "None" only with the reason. When the SEC threat model is supplied,
   each abuse case points to its `TM-n` verbatim (never minted here); otherwise the limit or
   mechanism the threat model would settle stays `[CONFIRM]`.
10. **Rollback.** Ordered, named steps back to the last good state — including what rollback
    does *not* undo (data written under the flag, caches, consumers). Only the undo
    mechanics the inputs name, in the order the inputs give them; anything else is
    `[CONFIRM]`. Add no step the input does not name (a code revert, an extra purge) and
    nothing to the "does not undo" list beyond the input. "Revert the PR" is a step,
    not a plan.
11. **Alternatives and open questions.** Each option not taken, with why not (a choice worth
    recording on its own becomes a decision record); open questions as `Q-n` with owner and
    needed-by date.
12. **Sub-tasks.** `T-n`: task · scope (files/services) · DoD observable by someone other than
    the author · depends-on · serves (`US-n` / `REQ-n`, or `[CONFIRM: source]`) · owner (a name
    or `[CONFIRM: owner]`). A task whose done-ness only its author can check is not
    done-defined. A DoD states no status code, limit or value the inputs do not give. Every change in the design has a task (migration, flag, emitted event):
    one `T-n` for each event the input names as emitted, by the input's name.
13. **Read-back pass.** Every existing-code claim quoted or `[CONFIRM]`; every `FM` has
    detection (a test is not detection); every `T` has a checkable DoD, a *Serves* and an
    *Owner*; rollback names its data effects; every `DEP-n` is the roadmap's. Plus: every
    number sourced or `[CONFIRM]`; ISO dates; owners are people or `[CONFIRM: owner]`; only the
    registered ID prefixes (`shared/system-conventions.md` §ID prefixes); every table per
    the Output skeleton.
14. **Hand over.** Emit the design ending with its Import-target block. Answer questions.
    Wait. Never auto-run the next role's skill.

## Output binding

`shared/output-schemas/technical-design-doc.md`.

## Output skeleton

Every `##` heading of the schema, in schema order; header rows verbatim; prose sections shown
as `[prose]`.

```markdown
# Design: [Title]

Kit 0.1.3 · Skill sde/technical-design-and-breakdown · Schema technical-design-doc@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: YYYY-MM-DD · Serves: [REQ-n / US-n]

## Affected modules / services
| Service / repo / path | Change | Risk |
|---|---|---|

## Data model & API / contract changes
[prose]

## Flow
[prose]

## External dependencies
| DEP-n (from the program roadmap) | What this design needs | Owning team |
|---|---|---|

## Failure modes & edge cases
| ID | Trigger | Behavior | Detection |
|---|---|---|---|

## Observability
[prose]

## Security & privacy
[prose]

## Rollback
[prose]

## Alternatives considered
| Option | Why not |
|---|---|

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|

## Sub-tasks (Jira-ready)
| ID | Task | Scope | DoD | Depends on | Serves | Owner |
|---|---|---|---|---|---|---|

## Handoff
To: [role/skill — e.g. sde/generate-test-ideas-and-cases, sec/threat-model-and-security-review, or sdm/sprint-planning-and-capacity for sizes] · Carries: [FM-n / T-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
```

## Import target

Confluence — the RFC / tech design page.
Also: the Sub-tasks table imports as Jira sub-tasks; link the page from the GitHub tracking issue.

## Worked example

`tests/sde/technical-design-and-breakdown/fixture.md` — full input + expected artifact
(synthetic paths, pasted excerpts). Recorded run:
`tests/results/run-2026-11-22-v0.1.0.md`. Condensed shape:

```markdown
Input: "REQ-1: status via signed link, no login. Paths pasted:
services/checkout/status/router.py (route /status/{order_ref}, session-gated),
services/checkout/status/handler.py (renders PII when session present),
migrations/0431_add_state.sql (reversible)."

→ # Design: order-status self-service
  ## Affected modules — router.py (quoted route) · risk: auth-bypass (FM-1)
     handler.py (quoted render) · risk: PII leak (FM-2)
  ## Contract — GET /status/{order_ref}?sig=… → 200 [CONFIRM: response fields];
     no PII unauthenticated; breaking? [CONFIRM: existing clients]
  ## Failure modes — FM-1 forged sig → [CONFIRM: status code] · detection: [CONFIRM: rejected-sig alert]
     FM-2 unauthenticated render includes PII · detection: [CONFIRM: PII-field log check]
  ## Rollback — 1) [CONFIRM: flag name] off 2) reverse 0431
     3) [CONFIRM: cache purge, if responses are cached] · does not undo: [CONFIRM: signed links already sent]
  ## Sub-tasks — T-1 signed-link branch in router.py · DoD: curl without session → 200, no PII
     fields · Serves REQ-1 · Owner [CONFIRM: owner]
     T-2 redaction in handler.py · DoD: PII assertion green in CI · Depends on T-1 ·
     Serves REQ-1 · Owner [CONFIRM: owner]
  ## Import target — Confluence RFC page · Also: Sub-tasks as Jira sub-tasks
```
