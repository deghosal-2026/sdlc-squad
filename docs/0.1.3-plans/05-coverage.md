# 05 — Kit coverage: schemas, modes, and missing skills

> **Status (2026-11-28):** planned. **Most items are 0.2.0 by recommendation**; each one
> enters 0.1.3 only if the owner pulls it in by name (D12). Master table: [`README`](README.md).

## K1 — Canonical schemas for the 12 unbound skills

The README promises "Bound to a schema — fixed sections, columns". Only **8 of 20** skills
bind to a file in `shared/output-schemas/`, and two of those bind to a *section* of another
skill's schema (`define-success-metrics` → PRD §Rollout; `scope-cut-and-tradeoffs` → sprint
plan §commitment). The other **12** bind only to "`system-conventions.md` table rules":

| Role | Skills with no canonical schema |
|---|---|
| PMT | `customer-discovery-and-synthesis` · `prioritize-asks` · `survey-design` |
| TPM | `risk-raid-and-mitigations` · `program-status-review` · `release-readiness-check` |
| SDM | `operational-health-review` · `sprint-retro` · `standup-execution` |
| SDE | `pr-plan-and-rollback-notes` · `design-and-code-reviews` · `deploy-plan-and-release` |

The field test's T-2 was exactly this gap for the roadmap, and it is now closed for that one
skill only.

- **Priority (most-pasted first):** RAID log · program status · PR description · release
  readiness · deploy plan. Then retro, standup, ops health, prioritization, discovery,
  survey, review checklists.
- **Per schema:** the schema file, the skill's Output binding, fixture realignment, a re-run,
  an L1 rule table, and the CHANGELOG, all in one change (ROADMAP rule: one skill per ticket).
- **Acceptance:** L5 *binding* check passes with no skill bound to "table rules" alone.

## K2 — Design-led feature mode (FINDINGS §4 A1, never shipped)

For features whose input *is* a design (KEPs, RFCs), the PRD duplicated the design in the
field test. In this mode the relay **starts at SDE**, the PRD becomes optional, and the PMT
contributes a short *problem & non-goals* note instead.

- **Open question carried from FINDINGS §5:** does PMT drop from A to C on the PRD row in
  this mode? That is a RACI change, so it is the owner's call.
- **Target:** `usage/RELAY.md` (a mode, like the cross-team mode), the SDE skill's input
  list, and `shared/raci.md` if the RACI changes.

## K3 — ADR skill bound to `decision-record.md`

This closes E4 properly. Recommended owner: **SDE** for technical decisions, with the
existing RACI rows deciding who is A for which decision. Deno (field-test 03) is the
worked case: "the decision was the work."

## K4 — New skills (landscape and review deltas)

Each needs a RACI row, a role binding, a schema (or K1-style binding), a fixture and a
recorded run before `built`.

| Skill (proposed name) | Role | Why | Source |
|---|---|---|---|
| `incident-postmortem` | SDM (A) · SDE (R) | Blameless timeline, contributing factors, action items as `T-n`. The SDLC's most-written doc, and missing | review |
| `threat-model-and-security-review` | SDE | STRIDE-style table per trust boundary; `[CONFIRM]` for unread code | review; engineering-skills' governance gate (0.1.1 scan) |
| `release-notes` | TPM | User-facing change notes from merged PR plans and stories; links, not claims | review |
| `migration-plan` | SDE | Expand → migrate → contract steps, with backfill, dual-write and rollback per step | review |
| `requirements-quality-checklist` | PMT (A) · SDE (C) | "Unit tests for requirements": each REQ checked for testability, ambiguity, missing edge case. Runs on an existing PRD | Spec Kit `/checklist` |
| `acceptance-verification` | SDE (R) · PMT (A) | Given the ACs plus evidence the user pastes (test output, screenshots described, logs), emit a per-AC pass / fail / unverified verdict. Never "pass" without evidence | GSD `verify-work`; engineering-skills `judge` |
| `dev-ready-story-pack` | SDE | One story plus everything an implementing agent needs: REQ, AC, design excerpt, T-rows, paths, DoD. The hand-off *out* of the kit to a coding agent (pairs with U3) | BMAD story files |
| `repo-standards-capture` | SDE | From code the user supplies, write down the conventions it shows (naming, error handling, test layout) as a standards file the user keeps beside `my-org.md`. Quoted, never inferred | Agent OS standards discovery; Kiro steering |
| `triage` (carried) | PMT | Intake state machine for asks; already mapped as G5 Track 2 | mattpocock/skills (0.1.1 scan) |

**Recommended order:** `incident-postmortem`, `requirements-quality-checklist`,
`acceptance-verification`, `dev-ready-story-pack`, then the rest.

## K5 — EARS as an optional requirement syntax

Kiro writes requirements in EARS ("WHEN <trigger> THE SYSTEM SHALL <response>"), which is
testable by construction and fits the PRD's "each REQ testable as an observable behavior"
rule.

- **Design:** optional, switched on in the user's `my-org.md` (for example
  `Requirement syntax: EARS`). The PRD schema allows either form. L1 checks EARS shape when
  it is on.
- **Class:** schema plus skill step, so 0.2.0.

## K6 — Delta / update mode (was 0.1.2 W5)

OpenSpec models change as spec deltas (added / modified / removed requirements) that merge
into the living spec on archive. That is the kit's missing "re-run on fresh input without
starting over" (`LIMITATIONS.md` §Static artifacts drift).

- **Design:** given the prior artifact plus new input, emit a **change-set** artifact: a
  table of `ADDED · MODIFIED · REMOVED` by ID, each row with a reason and source. The user
  applies it.
- L3 checks that IDs are stable across the delta.

## K7 — Operating modes, including a clarify gate (0.1.1 forward-pointer)

- **quick:** today's ≤3 questions, then draft with `[CONFIRM]`.
- **high-assurance:** before drafting, emit an **ambiguity table** (every unclear input and
  the question that resolves it), as in Spec Kit's `/clarify`. Draft only after the user
  answers or explicitly defers each one.
- This is one switch in the session, not a new skill.

## K8 — Handoff block as a schema field (0.1.1/0.1.2 forward-pointer)

Every schema gains a closing `## Handoff` section (From · Carried open · Next), generated
by the model, with L4 able to verify "Carried open" against the markers actually present.

## K9 — Dependency ready set

Folded into L3 (0.1.3): "what can start next" from the user's own T-table statuses. No
estimates.

## K10 — Numeric complexity scores: **refused**

Task Master scores task complexity (1–10) and expands tasks from it. A model-assigned
number with no user data behind it breaks the charter ("Not a predictor"; "no invented
numbers"). **Allowed instead:** per-task *risk flags with stated reasons* (unread code,
migration, cross-team dependency), which the design skill already produces.

## K11 — A fifth role (QA / analyst)? (D14)

BMAD ships a QA agent and an Analyst. **Recommendation: no new role.** Test design is SDE
`generate-test-ideas-and-cases` plus K4's `acceptance-verification`. Analysis is PMT
discovery. A fifth role reopens the charter's "four roles" and every RACI mirror.

## K12 — Cross-role peer-review mode

Every role file carries a **"Reviews in others' artifacts"** table (for example SDE on PMT's
PRD: "Is REQ-n testable as written, and which edge case has no requirement to satisfy
it?"). Nothing uses those tables today.

- **Design:** a mode, not a new skill per role. Load the reviewing role plus the other
  role's artifact, and the session emits a **review comment table**: ID referenced ·
  question from the role's table · finding · severity · `[CONFIRM]` where the artifact
  lacks the fact. It never rewrites the artifact (the owner of the artifact decides, per
  RACI C/A).
- **Target:** `usage/RELAY.md` (a review hop), a small output schema
  (`review-comments.md`), and a fixture per role pair actually used.
- **Class:** 0.2.0 (new schema plus mode).

## K13 — Second wave of skills

Same rules as K4: a RACI row, schema, fixture and recorded run before `built`.

| Role | Skill (proposed name) | Why |
|---|---|---|
| TPM | `exec-update` | One-page steering/exec summary; the program status review is too detailed for that audience |
| TPM | `stakeholder-comms-plan` | Launch emails and change announcements tied to roadmap milestones; owner and send date `[CONFIRM]` |
| SDM | `engineer-onboarding-plan` | 30/60/90 with starter tasks taken from the team's real backlog (pasted) |
| SDM | `on-call-handoff` | Open incidents, alerts to watch, carried risk; daily-use artifact |
| SDM | `team-working-agreement` | Ceremonies, review norms, definition of done; its output also fills `my-org.md` slots |
| SDE | `spike-memo` | Question · options · evidence · recommendation; pairs with K3 ADR |
| SDE | `runbook` | Alert → diagnosis → mitigation; detection paths reused from the design's FM table |
| SDE | `tech-debt-proposal` | Cost of carrying vs cost of fixing, as scope-cut-style options |
| PMT | `launch-brief` | Positioning, audiences, enablement; references the TPM go/no-go, asserts no dates |

**Excluded on purpose:** performance reviews and hiring decisions. They involve
high-stakes personal data and judgments about people that a generated draft should not
shape.

**Recommended order across K4 + K13:** `incident-postmortem`, `on-call-handoff`, `runbook`,
`requirements-quality-checklist`, `acceptance-verification`, `exec-update`, then the rest.

## K14 — Goals / OKR skill

`pmt/draft-goals-and-key-results` (PMT A/R; TPM C) turns a pasted strategy note into
objectives and key results.

- Every key result is an `M-n` metric with a baseline and target that are user-supplied or
  `[CONFIRM]`.
- Each objective names the PRD goals (`G-n`) and program milestones (`MS-n`) that serve it.
  That gives program status (`tpm/program-status-review`) a real "objective" column to roll
  up to, which the reviewers found missing.
- **Needs:** a RACI row, a schema (`goals-and-key-results.md`), a fixture and a recorded
  run. **Class:** 0.2.0.

## K15 — Org intake mode (fill `my-org.md` from the team's own docs)

Filling the glossary by hand is the slowest step of a first run. In intake mode, the user
pastes their team wiki, onboarding page or Jira/Confluence conventions doc, and the session
emits a **drafted `my-org.md`**.

- Each slot is filled with a value **quoted from the paste**, with its source line, or left
  `[CONFIRM]`.
- It never infers a value from context ("they probably run 2-week sprints").
- It loads only `shared/system-conventions.md` and the glossary template: no role, one
  artifact.
- **Target:** `usage/ORG-INTAKE.md` (a mode) plus a fixture. It pairs with U2's `init`.
  **Class:** 0.2.0 (a new mode with its own fixture).

## Pulled into 0.1.3 (owner direction, 2026-11-28)

These 0.2.0 items move into this release (D12; release naming per D8):

| Item | Scope pulled in | Why now |
|---|---|---|
| K1 (part) | Schemas for **RAID log**, **program status**, **PR description**, using the reviewers' column sketches ([11](11-full-review.md) F10) | F4 rebuilds those fixtures anyway; doing it later means rebuilding twice |
| K3 | ADR skill bound to `decision-record.md` (also closes E4) | Schema already exists; one skill, one fixture, one run |
| K8 | `## Handoff` section in every schema | F6/F15 already rework the import-target and handoff placement in every schema |
| K2 | Design-led mode, **docs only** in `usage/RELAY.md` (no RACI change; the RACI question stays open) | A mode like cross-team mode; no schema change |

## Related

- [`../../shared/raci.md`](../../shared/raci.md): every new skill needs its row here first
- [`../EXTENDING.md`](../EXTENDING.md): the procedure for adding a skill or schema
- [08](08-landscape-delta.md): where each landscape-sourced idea came from
