# 08 — Landscape delta (web scan, 2026-11-28)

This is a reference file, not a work list. It covers tools the 2026-11-23 scan
([`../0.1.1-plans/08`](../0.1.1-plans/08-competitive-landscape.md)) did not: the
**spec-driven development** and **agentic-SDLC workflow** tools, plus one eval tool.

**Provenance:** retrieved 2026-11-28 with live web search at the owner's request. Many hits
were mirrors, forks or third-party guides, not official docs. Treat each claim as a
**search-result claim**, and `[CONFIRM]` command names and layouts against each project's
current README before building on them (U3). Nothing was installed or run.

## The tools, one line each

| Tool | What it is (per the search results) | Shape |
|---|---|---|
| **GitHub Spec Kit** | Spec-driven development toolkit; slash commands `constitution → specify → clarify → plan → checklist → tasks → analyze → implement`; a lean path `specify → plan → tasks → implement` | Spec / plan / tasks files in the repo; agent slash commands |
| **OpenSpec** (Fission-AI, MIT) | Change-proposal workflow: propose → specs → **validate** (`--strict`) → apply → **archive**, which merges spec deltas into `specs/`; `specs/` = current truth, `changes/` = proposals | CLI + slash commands |
| **Kiro** (AWS) | Agentic IDE whose unit of work is a spec: `requirements.md` (**EARS** syntax) → `design.md` → `tasks.md`, with an approval step; **steering** files (persistent project context); **hooks** (event-driven automations, e.g. lint/test on save) | IDE |
| **Task Master** (`task-master-ai`) | PRD → `tasks.json` via `parse-prd`; `analyze-complexity` + `expand`; dependencies with `validate-dependencies`; `next` picks work by dependency and status | CLI / MCP |
| **BMAD-METHOD** | Multi-agent agile framework: Analyst, PM, Architect, Scrum Master, Dev, QA, among others; SM turns plans into **story files** with everything a dev agent needs; team "web bundles" | npm-installed agents |
| **Agent OS** (Builder Methods) | Discovers and documents **coding standards** from the codebase and injects the relevant ones via an index; `plan-product` writes `mission.md` / `roadmap.md` / `tech-stack.md`; spec shaping | Claude Code-first, Markdown outputs |
| **GSD (Get Shit Done)** | Context-engineering workflow for Claude Code and others: discuss → plan → execute → **verify** (manual UAT); a **fresh context per executor** against context rot | `npx` install, slash commands |
| **promptfoo** | Prompt/LLM eval: **deterministic** assertions (no LLM; fast, free, stable) vs model-graded ones; golden datasets + pass-rate gates in CI | CLI |

## What the kit does that none of them do (per the search results; not a code audit)

- **The non-code roles.** Every tool above is code-centric: spec → tasks → implement. None
  ships TPM (cross-team roadmap, RAID, go/no-go) or SDM (capacity, scope cuts, retro, ops
  health) playbooks. BMAD comes closest with PM and SM agents, but has no RACI and no
  capacity arithmetic.
- **`[CONFIRM]` discipline** as a stated, recorded rule.
- **Import targets** for Jira / Confluence / GitHub as the destination of every artifact.
- **Recorded runs per skill** and a field test against held-back answer keys.
- **Harness-agnostic pasting**, including fully local models, with no installer required.

**Positioning this suggests:** *the planning and governance half of the SDLC, which hands
off to whichever coding agent you use.* That is U3 plus K4's `dev-ready-story-pack`.

## Delta features: adopt / adapt / refuse

| Idea | From | Verdict | Plan item |
|---|---|---|---|
| Structural validator with `--strict` | OpenSpec `validate` | **Adopt** | L1 |
| Read-only cross-artifact consistency gate | Spec Kit `/analyze` | **Adopt** | L3 |
| Dependency validation + "next ready task" | Task Master | **Adopt**, deterministic and from the user's own statuses | L3, K9 |
| Deterministic vs model-graded assertions; golden set + pass-rate gate | promptfoo | **Adopt** for the kit's own tooling (deterministic only); model-graded left to the user | L1, L8 |
| Requirement-quality checklist ("unit tests for requirements") | Spec Kit `/checklist` | **Adopt** as a skill | K4 |
| Clarify gate before planning | Spec Kit `/clarify` | **Adapt** as the high-assurance mode | K7 |
| Lean path vs full path | Spec Kit | **Adapt** as quick vs high-assurance modes | K7 |
| Change deltas (added / modified / removed) merged on archive | OpenSpec | **Adapt** as a change-set artifact the user applies | K6 |
| EARS requirement syntax | Kiro | **Adapt** as optional, set in `my-org.md` | K5 |
| Steering / constitution files (persistent project context) | Kiro, Spec Kit | **Already have it** (`my-org.md`); make it easier via `init` | U2 |
| Approval step between spec phases | Kiro | **Already have it** ("hand over, answer, wait") | — |
| Standards discovery from the codebase | Agent OS | **Adapt**: from code the user supplies, quoted | K4 `repo-standards-capture` |
| Dev-ready story file | BMAD | **Adapt** as the kit's hand-off to coding agents | K4 `dev-ready-story-pack` |
| Verify / UAT step after implementation | GSD | **Adapt**: evidence-gated per-AC verdicts | K4 `acceptance-verification` |
| Fresh context per executor | GSD | **Already the charter** (one role per session); P2 proves it | P2 |
| Native install (`npx`, slash commands, plugins) | all eight | **Adopt** as generated, inert files | U1 |
| Emit inputs for spec-driven coding tools | — (gap) | **Adopt**: offline files only | U3 |
| Hooks that run on save / commit | Kiro | **Refuse in the kit**; document a user-side pre-commit recipe | L7 |
| Numeric complexity scoring | Task Master | **Refuse** (charter: not a predictor) | K10 |
| Research mode / web calls inside a skill | Task Master `--research` | **Refuse** (charter: no network) | S1 |
| Implement / execute code | Spec Kit, GSD, Kiro | **Refuse** (charter: not a code generator) | S1 |
| Multi-agent team bundle in one session | BMAD | **Refuse** (charter: one role per session) | S1 |
| QA / Analyst as separate agents | BMAD | **Decline** (fold into existing roles) | K11 / D14 |
| MCP server / API | Task Master | **Refuse** (charter: not a client for anything) | S1 |

## Sources (retrieved 2026-11-28)

- GitHub Spec Kit: https://github.github.com/spec-kit/ · quickstart:
  https://github.github.io/spec-kit/quickstart.html · Microsoft dev blog:
  https://developer.microsoft.com/blog/spec-driven-development-spec-kit
- OpenSpec: https://github.com/Fission-AI/openspec · releases:
  https://github.com/Fission-AI/OpenSpec/releases
- Kiro: https://builder.aws.com/content/3DbBI7LQgNIcs6UUj7IPPvqFHOp/aws-kiro-the-agentic-ide-that-makes-specs-the-unit-of-work ·
  https://builder.aws.com/content/39juiKF2uwxhek0RuYHhjf24JjL/kiro-the-complete-guide-for-teams
- Task Master: https://unpkg.com/task-master-ai@0.17.1/README-task-master.md (npm mirror;
  `[CONFIRM]` against the current upstream README)
- BMAD-METHOD: https://www.mintlify.com/bmad-code-org/BMAD-METHOD/reference/agents/overview ·
  https://cdn.jsdelivr.net/npm/@ptnglobal/bmad-method@4.43.1/docs/user-guide.md
- Agent OS: https://github.com/buildermethods/agent-os · https://buildermethods.com/agent-os
- GSD: https://www.mintlify.com/gsd-build/get-shit-done/introduction ·
  https://www.mintlify.com/gsd-build/get-shit-done/why-gsd
- promptfoo (regression practice): https://medium.com/@alexrodriguesj/testing-llm-prompts-like-code-regression-evals-in-ci-cd-with-promptfoo-5242b4dcb9be
