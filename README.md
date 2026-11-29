# sdlc-squad

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![100% Markdown](https://img.shields.io/badge/100%25_Markdown-2ea44f)](#what-it-does)
[![Privacy](https://img.shields.io/badge/Privacy-local_only,_no_telemetry-8b5cf6)](#what-it-does)
[![Status: v0.1.3](https://img.shields.io/badge/status-v0.1.3_public-2ea44f)](#status)
[![Changelog](https://img.shields.io/badge/changelog-0.1.3-2ea44f)](CHANGELOG.md)
[![PyPI](https://img.shields.io/pypi/v/sdlc-squad)](https://pypi.org/project/sdlc-squad/)
[![Roles](https://img.shields.io/badge/roles-8-2ea44f)](#the-squad)
[![Skills](https://img.shields.io/badge/skills-30_built-2ea44f)](#skills)

![sdlc-squad — a software team in a box](docs/assets/social-preview.png)

> A software team in a box. Eight AI personas — **PMT (Product Manager, Technical), TPM, SDM, SDE**,
> plus **UXD, SRE, SEC, DAT** (new in 0.1.3) — each with a playbook of skills,
> loaded into any AI chat. Each skill turns fuzzy input into one
> clean Markdown contract — a PRD, a program roadmap, a sprint capacity plan, a technical design,
> a test matrix, a PR description — copy-paste ready for **Confluence, Jira, and GitHub**.

**Start here.**
- New: [Quick start](#quick-start) below, then [`usage/USER-GUIDE.md`](usage/USER-GUIDE.md) for a
  first run on sample data.
- Know your task ("I need a sprint plan"): [`docs/START-HERE.md`](docs/START-HERE.md) finds the
  role and skill.
- Want to see one run end to end: [`usage/WALKTHROUGH.md`](usage/WALKTHROUGH.md).

## Status

**v0.1.3 is the current release** ([changelog](CHANGELOG.md); plan, in the GitHub repo only: [`docs/0.1.3-plans/`](https://github.com/deghosal-2026/sdlc-squad/blob/main/docs/0.1.3-plans/README.md)). **Review every artifact before you use it** ([`docs/REVIEWING-OUTPUT.md`](docs/REVIEWING-OUTPUT.md)):
each skill passed one judged run on Claude Sonnet and on Claude Haiku
([Sonnet](tests/results/run-2026-11-29-v0.1.3-field-final.md), [Haiku](tests/results/run-2026-11-29-v0.1.3-field-haiku.md)).
Thirty skills, all built. Each was tested on 2026-11-29 on real open-source material (Kubernetes,
Grafana) or a synthetic case with planted traps, judged against a held-back answer key
([field test](tests/results/run-2026-11-29-v0.1.3-field-final.md)). Four roles joined in 0.1.3
(UXD, SRE, SEC, DAT). What those runs did not cover: [`docs/LIMITATIONS.md`](docs/LIMITATIONS.md). History: [CHANGELOG](CHANGELOG.md).

## What it does

GitHub holds code, Jira tracks work, Confluence stores documentation — and every AI helper wants to
be an IDE plugin. sdlc-squad is harness-agnostic instead. The files are plain Markdown, so any
runner — a CLI agent, an IDE chat, or a local model — loads a **role + shared context +
skill** (+ its bound schema) and emits schema-bound Markdown you paste where the work already
lives. No server, no daemon, no account, no API keys. The kit sends nothing; what you paste
into a hosted chat is governed by that provider (see [SECURITY.md §Data path](SECURITY.md#data-path)).

## The squad

| Role | Owns | Reads | Hands off |
|---|---|---|---|
| **PMT** — Product Manager, Technical | user problem clarity, business outcomes, non-goals, acceptance criteria, phasing | customer intent, support signal, market context | PRD → TPM milestones, SDE feasibility |
| **TPM** — Technical Program Manager | cross-team dependencies, critical path, launch readiness, RAID (risks, assumptions, issues, dependencies) | PRDs, design docs, team plans | program page → SDM sprint commitments |
| **SDM** — Software Development Manager | sustainable throughput, engineer capacity, scope trade-offs, operational health | roster, backlog, incident/toil history | sprint plan → committed tickets |
| **SDE** — Software Development Engineer | architecture, data/API contracts, edge cases, observability, rollback safety | PRD, designs, the actual repository code | RFC + sub-tasks + test plan + PR description |
| **UXD** — UX / Product Designer | flows, interaction specs, usability evidence, accessibility requirements | PRD, stories, the design's contract, session notes | flow spec → SDE design and tests; usability read-back → PMT |
| **SRE** — Site Reliability Engineer | SLOs and error budgets, incident postmortems, runbooks, on-call handoff | design, deploy plan, metrics exports, incident logs, alert config | SLOs + runbook → SDE deploy plan, TPM launch checklist; postmortem → SDM ops health |
| **SEC** — Security & Privacy | threat models, privacy review, security sign-off | design, PRD privacy requirements, data flows and sinks | threat model + privacy review → SDE proposals, TPM sign-off rows |
| **DAT** — Data & Analytics | experiment design and read-back, instrumentation and dashboard specs | metrics block, baselines and traffic, experiment results | experiment → PMT decision; instrumentation spec → SDE event tasks |

## Terms used below

- **Skill** — one job (e.g. "draft a PRD"), with steps, questions and an output shape.
- **Session load** — the files you paste into a chat before your request; a **bundle** is all of
  them in one file.
- **Schema** — the fixed sections and columns the artifact must follow.
- **`[CONFIRM: …]`** — a fact the artifact needs and your input did not give. You fill it.
- **`Proposed:`** — a design choice the skill suggests where your input had none. You accept or
  reject it; it is never a fact.
- **Import target** — the last block of every artifact: where it goes (Confluence, Jira, GitHub).
- **IDs** like `REQ-1`, `MS-2`, `DEP-1` — numbered items carried from one artifact to the next
  ([list](shared/system-conventions.md#id-prefixes)).

## Who decides what (RACI)

Every artifact has one role that writes it and recommends (**A/R**, accountable and responsible), roles it must ask first
(**C**, consulted) and roles it keeps informed (**I**, informed). Examples:

| Artifact | Writes and recommends (A/R) | Asks first (C) |
|---|---|---|
| PRD | PMT | TPM, SDE, UXD, DAT |
| Program roadmap and dependencies | TPM | PMT, SDM, SDE |
| Sprint plan | SDM | PMT, SDE |
| Technical design | SDE | PMT, SDM, SRE, SEC |
| Threat model | SEC | SDE, SRE |

**You decide.** "A" means the role writes the artifact and recommends; you ratify every
decision. The full matrix, all 30 artifacts by 8 roles, is in
[`shared/raci.md`](shared/raci.md); each role file repeats its own column.

## Quick start

0. Install: `pipx install sdlc-squad` (or `pip install sdlc-squad` in a venv), or clone the repo.
   First run, one paste: `sdlc-squad prompt --role sde --skill technical-design-and-breakdown --example | pbcopy`,
   then paste into any chat. That is the load plus a fictional request; nothing else needed.
1. Open any chat, including a local model (unverified — certify yours:
   [`docs/MODELS.md`](docs/MODELS.md)).
2. Paste one session load: `sdlc-squad prompt --role sde --skill technical-design-and-breakdown`
   (or its bundle in `usage/bundles/`). By hand it is, in order:
   `shared/system-conventions.md`, `shared/glossary-and-org.md` (or your own `my-org.md`),
   the role file (`roles/sde.md`), the skill
   (`skills/sde/technical-design-and-breakdown/SKILL.md`), and the skill's bound schema
   (`shared/output-schemas/technical-design-doc.md`, named in its frontmatter).
3. Give the inputs the skill asks for; answer its clarifying questions.
4. Get one Markdown contract, shaped by its output schema.
5. Paste it into Jira / Confluence / GitHub yourself. The kit never pushes anything anywhere.

The package only puts the kit on disk; `sdlc-squad` prints its path — see [`usage/USER-GUIDE.md`](usage/USER-GUIDE.md). Cloning works the same.

## Ways to run

1. **One paste.** `sdlc-squad prompt --role <role> --skill <skill>` prints the whole session
   load (conventions, glossary, role, skill, and the skill's bound schema); paste it, then your
   inputs, answer up to three questions, get one artifact. The same load ships pre-built in
   `usage/bundles/<role>-<skill>.md`, or paste the files by hand in that order.
2. **A repo-reading agent** (git clone only). Open the repo in an agent that reads files (Claude
   Code, Cursor, Copilot, …) and ask — *"run sdm sprint-planning with this input."*
   [`.github/copilot-instructions.md`](.github/copilot-instructions.md) (in the repo, not the
   pip package) points agents at
   [`AGENTS.md`](AGENTS.md), which carries the load order.

Full recipe: [`usage/USER-GUIDE.md`](usage/USER-GUIDE.md); CLI and offline tools:
[`usage/CLI.md`](usage/CLI.md); one worked run in full:
[`usage/WALKTHROUGH.md`](usage/WALKTHROUGH.md).

## Why not just ask the chat directly?

A general chat will helpfully guess. The kit instructs the model not to, and gives you the
checks to catch it when it does:

- **Unknowns are marked, never invented** — `[CONFIRM: ...]` wherever a source is missing.
- **Bound to a schema** — fixed sections, columns, ID prefixes, ISO dates.
- **One role per session** — no persona blending.
- **Ends with an import-target block** — where the artifact is meant to land.
- **Tested** — a worked example for every skill, and recorded runs that say what failed
  ([`docs/EVIDENCE.md`](docs/EVIDENCE.md), [Status](#status)).

## The loop

```mermaid
flowchart LR
  PMT -->|PRD| TPM
  TPM -->|roadmap + dependencies| SDM
  SDM -->|sprint commitment| SDE
  SDE -->|RFC, tests, PR plan, deploy| TPM
  PMT -->|PRD| UXD
  UXD -->|flow spec| SDE
  PMT -->|metrics block| DAT
  DAT -->|events, experiment| SDE
  SDE -->|design| SEC
  SDE -->|design| SRE
  SEC -->|sign-off state| TPM
  SRE -->|SLOs, runbook| TPM
  SRE -->|postmortem| SDM
```


One role per session; the artifact is the hand-off — see [`usage/RELAY.md`](usage/RELAY.md),
and the full chain in [`usage/FEATURE-RELAY.md`](usage/FEATURE-RELAY.md).

> **Import target = paste destination.** Artifacts name where they are meant to be pasted
> (a Jira issue, a Confluence page, a GitHub PR). A GitHub issue body, the Jira editor, the
> Jira CSV import, and a Confluence page have been pasted for real (spot checks, Nov 2026 —
> [`run-2026-11-23-g3-real-paste.md`](tests/results/run-2026-11-23-g3-real-paste.md),
> [`run-2026-11-25-x2-real-paste.md`](tests/results/run-2026-11-25-x2-real-paste.md)).
> Caveats: Jira renders inline code as plain text (use a fenced block); a **GitHub PR
> description paste is unobserved**; the Jira CSV field mapping is a manual wizard step, and a
> re-import duplicates the stories. The ledger is
> [`shared/destinations/README.md`](shared/destinations/README.md).

## Layout

```
sdlc-squad/
├── README.md                        # This file
├── WHAT-THIS-IS.md                  # Charter: what it is, what it refuses
├── AGENTS.md                        # How an AI agent works in this repo
├── CONVENTIONS.md                   # File/format standards (the kit's rules)
├── ROADMAP.md                       # Build order + milestones
├── CHANGELOG.md
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
├── SUPPORT.md
├── LICENSE                          # MIT
├── pyproject.toml                   # pip install sdlc-squad (a file distribution)
├── PKG-README.md                    # The PyPI-facing page
├── MANIFEST.in
├── Makefile                         # gate · test · security · bundles / check-bundles · build / check / upload (PyPI)
├── scripts/                         # Build & check scripts
│   ├── build-bundles.sh             # Generates usage/bundles/ (make bundles)
│   ├── build_bundles.py             # The bundle builder the shell script calls
│   ├── check-links.py               # Fails on a broken relative link (make check-links)
│   └── check-frontmatter.py         # Validates roles/ + skills/ frontmatter
├── sdlc_squad/                      # The Python package: kit location + session-load CLI
│   ├── __init__.py                  # LOAD_ORDER — the five-step session load
│   ├── cli.py                       # `sdlc-squad` prints the kit path; `sdlc-squad prompt` the load
│   └── frontmatter.py               # Reads SKILL.md frontmatter (the schema binding)
│       (kit/ — the package copy of the kit — generated by `make sync`, gitignored)
├── usage/                           # How to run the kit
│   ├── USER-GUIDE.md                # Quickstart, ways to run, data path
│   ├── CLI.md                       # CLI verbs (list, prompt --org, init, pack) and the offline tools
│   ├── WALKTHROUGH.md               # One full run, start to finish
│   ├── RELAY.md                     # Moving an artifact role to role
│   ├── FEATURE-RELAY.md             # One feature across all eight roles
│   ├── prompts-pmt.md               # Ready-to-paste prompts, all 6 PMT skills
│   ├── prompts-tpm.md               # Ready-to-paste prompts, all 4 TPM skills
│   ├── prompts-sdm.md               # Ready-to-paste prompts, all 5 SDM skills
│   ├── prompts-sde.md               # Ready-to-paste prompts, all 6 SDE skills
│   ├── prompts-uxd.md               # Ready-to-paste prompts, both UXD skills
│   ├── prompts-sre.md               # Ready-to-paste prompts, all 3 SRE skills
│   ├── prompts-sec.md               # Ready-to-paste prompts, both SEC skills
│   ├── prompts-dat.md               # Ready-to-paste prompts, both DAT skills
│   └── bundles/                     # Generated session bundles, one per skill (30; make bundles) — do not edit
├── docs/
│   ├── README.md                    # Index of every docs/ page
│   ├── START-HERE.md                # Find your skill by task + scenario recipes
│   ├── REVIEWING-OUTPUT.md          # Pre-paste checklist, schema checks, claim tags, PII check
│   ├── ANTI-PATTERNS.md             # Failure modes + the rule that catches each
│   ├── EXPORTS.md                   # Getting input in + the redaction recipe
│   ├── TROUBLESHOOTING.md           # Recovery moves + the long-load recipe
│   ├── MODELS.md                    # Certify your model; the 60-second benchmark
│   ├── LIMITATIONS.md               # What the kit does not do
│   ├── EVIDENCE.md                  # How the kit catches itself
│   ├── EXAMPLES.md                  # All 30 fixtures + scenarios by company size
│   ├── TOOLS.md                     # Supported & adaptable matrix
│   ├── DESTINATION-PROFILES.md      # Map the kit to your Jira/Confluence/GitHub
│   ├── GITHUB-TEMPLATES.md          # Ready-to-copy PR/issue templates
│   ├── COMPANION-SKILLS.md          # Wrap other skill sets in kit conventions
│   ├── UPGRADING.md                 # Your files vs the kit's: safe upgrades
│   ├── PILOT.md                     # A 2-week, one-team trial
│   ├── EXTENDING.md                 # How to expand/customize: org, skill, role, schema
│   ├── 0.1.1-plans/                 # v0.1.1 patch plan, split by theme
│   ├── 0.1.2-plans/                 # v0.1.2 plan + implementation tracker
│   ├── 0.1.3-plans/                 # v0.1.3 plan: review, release plan, new roles
│   └── assets/                      # Repo social-preview card (social-preview.png + .svg)
├── field-test/                      # real OSS cases (Kubernetes, Grafana, Deno, Rust) + synthetic/ (13 trap cases)
│   ├── README.md                    # What was run and how
│   ├── FINDINGS.md                  # The deep review: template (T-n) and RACI (R-n) findings
│   ├── 01-kubernetes/               # kubernetes/kubernetes — platform
│   ├── 02-grafana/                  # grafana/grafana — observability
│   ├── 03-deno/                     # denoland/deno — runtime
│   └── 04-rust/                     # rust-lang/rust — language
├── .github/
│   ├── ISSUE_TEMPLATE/
│   ├── workflows/
│   │   └── checks.yml               # CI: make gate on push/PR; release pack on a tag
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── copilot-instructions.md
├── shared/
│   ├── system-conventions.md        # Tool mapping, Markdown standards, the ID-prefix registry
│   ├── glossary-and-org.md          # Domain terms + org placeholders ([CONFIRM])
│   ├── glossary-and-org.EXAMPLE.md  # A filled example (fictional org) — never loaded
│   ├── raci.md                      # Decision-rights matrix (each role mirrors its column)
│   ├── destinations/                # Paste-destination contracts
│   │   ├── README.md                # The validation ledger: what is observed vs doc-derived
│   │   ├── github.md
│   │   ├── jira.md
│   │   └── confluence.md
│   └── output-schemas/              # Canonical templates for downstream import
│       ├── confluence-prd-or-rfc.md
│       ├── jira-epic-and-stories.md
│       ├── sprint-plan-and-capacity.md
│       ├── technical-design-doc.md
│       ├── test-plan-and-cases.md
│       ├── program-roadmap.md       # 0.1.2 — the TPM program plan (milestones + DEP-n)
│       ├── decision-record.md       # 0.1.2 — a lightweight ADR
│       ├── ux-flow-spec.md          # 0.1.3 — UXD flow & interaction spec
│       ├── usability-test.md        # 0.1.3 — UXD usability test plan / read-back
│       ├── slo-and-error-budget.md  # 0.1.3 — SRE SLOs & error budget
│       ├── postmortem.md            # 0.1.3 — SRE blameless postmortem
│       ├── runbook.md               # 0.1.3 — SRE runbook / on-call handoff
│       ├── threat-model.md          # 0.1.3 — SEC threat model
│       ├── privacy-review.md        # 0.1.3 — SEC privacy review
│       ├── experiment.md            # 0.1.3 — DAT experiment design / read-back
│       └── instrumentation-spec.md  # 0.1.3 — DAT events, panels, data-quality checks
├── roles/                           # Persona definitions
│   ├── _TEMPLATE.md                 # The role stencil (new roles fill it)
│   ├── pmt.md
│   ├── tpm.md
│   ├── sdm.md
│   ├── sde.md
│   ├── uxd.md                       # 0.1.3 — UX / Product Designer
│   ├── sre.md                       # 0.1.3 — Site Reliability Engineer
│   ├── sec.md                       # 0.1.3 — Security & Privacy
│   └── dat.md                       # 0.1.3 — Data & Analytics
├── skills/                          # One folder per skill; SKILL.md is the playbook
│   ├── _TEMPLATE.md                 # The canonical skill stencil (new skills fill it)
│   ├── pmt/
│   │   ├── draft-prd/SKILL.md
│   │   ├── slice-mvp-and-stories/SKILL.md
│   │   ├── define-success-metrics/SKILL.md
│   │   ├── customer-discovery-and-synthesis/SKILL.md
│   │   ├── survey-design/SKILL.md
│   │   └── prioritize-asks/SKILL.md
│   ├── tpm/
│   │   ├── program-roadmap-and-deps/SKILL.md
│   │   ├── risk-raid-and-mitigations/SKILL.md
│   │   ├── release-readiness-check/SKILL.md
│   │   └── program-status-review/SKILL.md
│   ├── sdm/
│   │   ├── sprint-planning-and-capacity/SKILL.md
│   │   ├── standup-execution/SKILL.md
│   │   ├── scope-cut-and-tradeoffs/SKILL.md
│   │   ├── operational-health-review/SKILL.md
│   │   └── sprint-retro/SKILL.md
│   ├── sde/
│   │   ├── technical-design-and-breakdown/SKILL.md
│   │   ├── generate-test-ideas-and-cases/SKILL.md
│   │   ├── pr-plan-and-rollback-notes/SKILL.md
│   │   ├── record-decision/SKILL.md      # 0.1.3
│   │   ├── design-and-code-reviews/SKILL.md
│   │   └── deploy-plan-and-release/SKILL.md
│   ├── uxd/                         # 0.1.3
│   │   ├── design-flows-and-specs/SKILL.md
│   │   └── plan-usability-test/SKILL.md
│   ├── sre/                         # 0.1.3
│   │   ├── define-slos-and-error-budgets/SKILL.md
│   │   ├── incident-postmortem/SKILL.md
│   │   └── write-runbook-and-handoff/SKILL.md
│   ├── sec/                         # 0.1.3
│   │   ├── threat-model-and-security-review/SKILL.md
│   │   └── privacy-review/SKILL.md
│   └── dat/                         # 0.1.3
│       ├── design-experiment-and-readback/SKILL.md
│       └── instrumentation-and-dashboard-spec/SKILL.md
└── tests/                           # Kit evidence: fixtures + recorded runs + CLI/doc tests
    ├── README.md
    ├── pmt/<skill>/fixture.md       # one fixture per skill (30 total)
    ├── tpm/<skill>/fixture.md
    ├── sdm/<skill>/fixture.md
    ├── sde/<skill>/fixture.md
    ├── uxd/<skill>/fixture.md       # 0.1.3
    ├── sre/<skill>/fixture.md
    ├── sec/<skill>/fixture.md
    ├── dat/<skill>/fixture.md
    ├── cli/                         # test_prompt.py · test_load_order.py (make test)
    ├── docs/                        # doc-check, docs-index, frontmatter-YAML, RACI-mirror tests
    └── results/                     # recorded runs:
        ├── run-2026-11-22-v0.1.0.md
        ├── run-2026-11-23-g3-real-paste.md
        ├── run-2026-11-23-v0.1.1.md
        ├── run-2026-11-25-v0.1.2.md
        ├── run-2026-11-25-x2-real-paste.md
        ├── run-2026-11-28-v0.1.3-baseline.md   # the pre-0.1.3 baseline
        ├── run-2026-11-28-v0.1.3.md / -r2.md   # 0.1.3 runs on claude-opus-5-5
        ├── run-2026-11-29-v0.1.3-fix-verify.md # fix checks on Claude Haiku
        ├── run-2026-11-29-v0.1.3-full-haiku.md # all 30 skills on Claude Haiku
        ├── run-2026-11-29-v0.1.3-fix2-haiku.md # rule fixes rerun
        ├── run-2026-11-29-v0.1.3-field-final.md # all 30 on real + synthetic input (Sonnet)
        └── run-2026-11-29-v0.1.3-field-haiku.md # the same on Claude Haiku
```

## Skills

| Role | Skill | Produces | Import target | Status |
|---|---|---|---|---|
| PMT | [draft-prd](skills/pmt/draft-prd/SKILL.md) | PRD: problem, goals & non-goals, journeys, requirements, edge cases | Confluence PRD page | built |
| PMT | [slice-mvp-and-stories](skills/pmt/slice-mvp-and-stories/SKILL.md) | Epic summary + vertically sliced stories (Given/When/Then) | Jira bulk import | built |
| PMT | [define-success-metrics](skills/pmt/define-success-metrics/SKILL.md) | North star, supporting + guardrail metrics, instrumentation events | Confluence PRD / launch doc | built |
| PMT | [customer-discovery-and-synthesis](skills/pmt/customer-discovery-and-synthesis/SKILL.md) | Interview guide + feedback synthesis (past behavior, verbatim quotes) | Confluence research page; the user — runs the interviews | built |
| PMT | [survey-design](skills/pmt/survey-design/SKILL.md) | Bias-checked survey instrument + results read-back | the survey tool; Confluence research page | built |
| PMT | [prioritize-asks](skills/pmt/prioritize-asks/SKILL.md) | Ranked ask list on a stated framework (RICE or the org's) | Confluence decision log; Jira candidate backlog | built |
| TPM | [program-roadmap-and-deps](skills/tpm/program-roadmap-and-deps/SKILL.md) | Phases/milestones + cross-team dependency tables + critical path | Confluence program page, Jira links | built |
| TPM | [risk-raid-and-mitigations](skills/tpm/risk-raid-and-mitigations/SKILL.md) | RAID table with likelihood/impact, early warnings, fallbacks | Confluence weekly status | built |
| TPM | [release-readiness-check](skills/tpm/release-readiness-check/SKILL.md) | Go/no-go checklist: flags, migrations, alerts, rollback, sign-offs | Confluence launch doc | built |
| TPM | [program-status-review](skills/tpm/program-status-review/SKILL.md) | Bi-weekly/monthly R/Y/G rollup of all items vs objectives/Jira milestones | Confluence program status page | built |
| SDM | [sprint-planning-and-capacity](skills/sdm/sprint-planning-and-capacity/SKILL.md) | Per-engineer net focus capacity + commitment split + risk flags | Confluence sprint note, Jira backlog | built |
| SDM | [scope-cut-and-tradeoffs](skills/sdm/scope-cut-and-tradeoffs/SKILL.md) | Ranked keep/defer/cut options with impact on value, risk, milestones | Confluence decision log | built |
| SDM | [operational-health-review](skills/sdm/operational-health-review/SKILL.md) | Recurring bugs / toil / flaky-test summary + remediation tickets | Confluence retro/ops doc, Jira | built |
| SDM | [sprint-retro](skills/sdm/sprint-retro/SKILL.md) | The last 2 sprints' done tickets → went-well/hurt/change + action items | Confluence retro page; Jira action items | built |
| SDM | [standup-execution](skills/sdm/standup-execution/SKILL.md) | Daily round format + blocker log (aging, escalation, carry-risk) | Confluence standup page; Jira blockers | built |
| SDE | [technical-design-and-breakdown](skills/sde/technical-design-and-breakdown/SKILL.md) | RFC section + Jira-ready sub-tasks with Definition of Done | Confluence RFC, GitHub issue, Jira | built |
| SDE | [generate-test-ideas-and-cases](skills/sde/generate-test-ideas-and-cases/SKILL.md) | Test matrix by layer: unit → E2E → failure injection | Jira QA checklist, PR test plan | built |
| SDE | [pr-plan-and-rollback-notes](skills/sde/pr-plan-and-rollback-notes/SKILL.md) | PR checklist + verification + migration order + rollback steps | GitHub PR description | built |
| SDE | [record-decision](skills/sde/record-decision/SKILL.md) | One ADR: context, decision, consequences, alternatives with reasons | Confluence decision log | built |
| SDE | [design-and-code-reviews](skills/sde/design-and-code-reviews/SKILL.md) | Author + reviewer checklists (split small, self-review first, nit: etiquette) | GitHub PR template; Confluence review standards | built |
| SDE | [deploy-plan-and-release](skills/sde/deploy-plan-and-release/SKILL.md) | Deploy/release split, canary stages, rollback triggers, flag ledger | GitHub release issue; Confluence runbook | built |
| UXD | [design-flows-and-specs](skills/uxd/design-flows-and-specs/SKILL.md) | Flows, screen & state inventory, interaction rules, accessibility requirements | Confluence design spec page | built |
| UXD | [plan-usability-test](skills/uxd/plan-usability-test/SKILL.md) | Task-based usability test plan, or a read-back of pasted session notes | Confluence research page | built |
| SRE | [define-slos-and-error-budgets](skills/sre/define-slos-and-error-budgets/SKILL.md) | SLIs, SLO targets from the user's data, error budget, burn-rate alerts, budget policy | Confluence SLO page | built |
| SRE | [incident-postmortem](skills/sre/incident-postmortem/SKILL.md) | Blameless postmortem: sourced timeline, impact, contributing factors, action items | Confluence postmortem page; Jira action items | built |
| SRE | [write-runbook-and-handoff](skills/sre/write-runbook-and-handoff/SKILL.md) | Runbook entry per paging alert, or an on-call handoff | Confluence runbook page / on-call handoff page | built |
| SEC | [threat-model-and-security-review](skills/sec/threat-model-and-security-review/SKILL.md) | Trust boundaries, STRIDE coverage, threats mapped to design tasks, residual risk, sign-off line | Confluence threat model page (child of the design page) | built |
| SEC | [privacy-review](skills/sec/privacy-review/SKILL.md) | Data inventory, exposure without authentication, personal data in logs, deletion path | Confluence privacy review page (child of the design page) | built |
| DAT | [design-experiment-and-readback](skills/dat/design-experiment-and-readback/SKILL.md) | Experiment design with sample size from the user's numbers, or a read-back of pasted results | Confluence experiment page | built |
| DAT | [instrumentation-and-dashboard-spec](skills/dat/instrumentation-and-dashboard-spec/SKILL.md) | Events per metric, dashboard panels with queries, data-quality checks | Confluence analytics spec page; the team's tracking plan | built |

## What it never does

- Never pushes to Jira, Confluence, or GitHub. It exports Markdown; you import it.
- Never invents ticket keys, epic IDs, dates, owner names, or sprint numbers. Unknowns are marked
  `[CONFIRM: ...]` for you to fill.
- Never fetches a URL, calls a tool, or sends telemetry. Offline by design.
- Never claims a planned skill is built. Every `SKILL.md` carries its own `status` in frontmatter.

## License

MIT — see [LICENSE](LICENSE). Public as of v0.1.0.