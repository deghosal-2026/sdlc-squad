# 13 — New roles: Designer, SRE, Security & Privacy, Data & Analytics

> **Status (2026-11-28):** planned. Owner decision D23 (resolved 2026-11-28, "go big or go
> home"): the kit grows from **four roles to eight**, in **0.1.3**. This reverses D14.
> Built in checkpoint **CP3**, after CP1 (truth) and CP2 (the linter), so every new artifact
> is born lint-checked and schema-bound. Master table: [`README`](README.md).

## Why these four

The 2026-11-28 review found disciplines the kit has no lens for. Two have no owner at all
(design, security); two are split awkwardly across SDM and SDE (reliability, data). Each
new role owns decisions no existing role should own, so they are roles, not skills.

| Role | Code | Owns (one line) | Never owns |
|---|---|---|---|
| UX / Product Designer | `uxd` | *how it is used*: flows, interaction specs, usability evidence, accessibility | what to build (PMT), how it is built (SDE) |
| Site Reliability Engineer | `sre` | *how it stays up*: SLOs and error budgets, incident command and postmortems, runbooks, on-call handoff | feature design (SDE), the team's commitment (SDM) |
| Security & Privacy | `sec` | *how it fails safely against an adversary*: threat models, privacy review, security sign-off, vulnerability triage | the design itself (SDE), the launch decision (TPM) |
| Data & Analytics | `dat` | *how we know*: experiment design and read-back, instrumentation specs, dashboard specs | which metric matters (PMT), the product decision (PMT) |

Role codes follow the existing three-letter lower-case form (`pmt tpm sdm sde`). The
owner may rename them before the files land (NR1).

## Items

| ID | Item | Target files | Done when |
|---|---|---|---|
| **NR1** | Charter + conventions: "four roles" → eight; role codes registered | `WHAT-THIS-IS.md`, `AGENTS.md` (role list, step 2), `CONVENTIONS.md` layout, `shared/glossary-and-org.md` role table, `.github/copilot-instructions.md` | No file says "four roles"; every role list names eight |
| **NR2** | RACI: four new columns on all 21 rows + new decision rows (below), each with one **A**; every role file mirrors its column; review tables one row per C cell | `shared/raci.md`, `roles/*.md` | `tests/docs/test_raci_mirror.py` passes with 8 roles |
| **NR3** | Four role files from `roles/_TEMPLATE.md` (all 14 sections, no brackets) | `roles/{uxd,sre,sec,dat}.md` | `check-frontmatter` + template-completeness check pass |
| **NR4** | Nine skills (below), each with frontmatter, schema, Output skeleton, fixture and recorded run | `skills/{uxd,sre,sec,dat}/…/SKILL.md` | L5 evidence check passes for all nine |
| **NR5** | Nine schemas, one per new skill (K1 policy: a new skill ships its schema) | `shared/output-schemas/*.md` | L5 binding check; L1 rule tables added |
| **NR6** | ID prefixes for the new artifacts | `shared/system-conventions.md` §ID prefixes | L1 U-ID rule knows them |
| **NR7** | Existing skills gain the new roles where they now consult or sign off (below) | affected `SKILL.md` files, schemas | RACI mirror + re-run of each affected skill |
| **NR8** | CLI and tooling: `ROLES` tuple, `list`, bundles, tests that hard-code 20 skills or 4 roles | `sdlc_squad/cli.py`, `tests/cli/*`, `scripts/*` | `make gate` green; counts derived, not hard-coded |
| **NR9** | Usage: prompt books, RELAY transitions (new hops), FEATURE-RELAY chain extended, START-HERE, EXAMPLES | `usage/prompts-{uxd,sre,sec,dat}.md` *(new)*, `usage/RELAY.md`, `usage/FEATURE-RELAY.md`, `docs/START-HERE.md`, `docs/EXAMPLES.md` | Every new skill has a prompt; every new role has relay rows |
| **NR10** | README, PKG-README, ROADMAP, badges, skills table, layout tree | root docs | Counts read from the tree (X5) |
| **NR11** | Fixtures from the canonical Meridian order-status story (F4's thread) and paste-mode runs | `tests/{uxd,sre,sec,dat}/*/fixture.md`, `tests/results/` | X2 covers the new skills |

## New decision rows (NR2)

Each row has exactly one A. Cells for the existing roles are proposals the owner ratifies.

| Decision / artifact | PMT | TPM | SDM | SDE | UXD | SRE | SEC | DAT |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| UX flows & interaction spec (incl. accessibility requirements) | C | I | I | C | **A/R** | — | I | I |
| Usability test plan & read-back | C | — | — | I | **A/R** | — | I | C |
| SLOs & error budgets | C | I | C | C | — | **A/R** | — | C |
| Incident response & postmortem | I | C | C | C | — | **A/R** | C | — |
| Runbook & on-call handoff | — | I | C | C | — | **A/R** | I | — |
| Threat model & security review | I | I | I | C | — | C | **A/R** | — |
| Privacy & data-protection review | C | I | — | C | I | — | **A/R** | C |
| Experiment design & read-back | C | — | I | C | C | — | I | **A/R** |
| Instrumentation & dashboard spec | C | — | — | C | — | C | I | **A/R** |

**Existing rows gain cells for the new roles** (proposals): the design and deploy rows get
SRE **C** and SEC **C**; the launch go/no-go row gets SRE **C**, SEC **C**, UXD **C**;
success metrics gets DAT **C**; PRD gets UXD **C**; ops-health gets SRE **C**; every other
existing row gets **I** or **—** for the new roles, decided cell by cell in NR2.

## The nine skills (NR4)

| Role | Skill | Produces | Schema (NR5) | IDs minted (NR6) |
|---|---|---|---|---|
| UXD | `design-flows-and-specs` | Flows per journey, screen/state inventory, interaction rules, empty/error/loading states, accessibility requirements | `ux-flow-spec.md` | `FL-n` flows, `ST-n` states, `A11Y-n` accessibility reqs |
| UXD | `plan-usability-test` | Two runs: a task-based test plan (tasks, success criteria, participants) **or** a read-back of pasted session notes (task success, severity-rated issues, verbatims) | `usability-test.md` | `UT-n` tasks, `UI-n` usability issues |
| SRE | `define-slos-and-error-budgets` | SLIs with their queries, SLO targets from the user's own data, error budget, burn-rate alerts, budget policy | `slo-and-error-budget.md` | `SLI-n`, `SLO-n` |
| SRE | `incident-postmortem` | Blameless timeline from pasted logs and chat, impact, contributing factors, what went well, action items | `postmortem.md` | `INC-n` (the incident), action items as `T-n` within the artifact |
| SRE | `write-runbook-and-handoff` | Two runs: a runbook per alert (alert → diagnosis → mitigation → escalation) **or** an on-call handoff (open incidents, alerts to watch, carried risk) | `runbook.md` | `RB-n` runbook entries |
| SEC | `threat-model-and-security-review` | Trust boundaries, STRIDE table per boundary, mitigations mapped to design `T-n`, residual risk, sign-off line | `threat-model.md` | `TM-n` threats |
| SEC | `privacy-review` | Data inventory (what, where, who, retention), lawful-basis / purpose notes as `[CONFIRM]` for legal, exposure without authentication, PII in logs, deletion path | `privacy-review.md` | `PD-n` data elements |
| DAT | `design-experiment-and-readback` | Two runs: hypothesis, primary/guardrail metrics (`M-n` from PMT), sample size **from the user's own baseline and traffic**, stop rules **or** a read-back of pasted results (no significance claim without the inputs to compute it) | `experiment.md` | `EXP-n` |
| DAT | `instrumentation-and-dashboard-spec` | Event spec per `M-n` (name, trigger, properties, owner), dashboard panels with their queries, data-quality checks | `instrumentation-spec.md` | `EV-n` events, `DB-n` panels |

**Charter guards for the new skills:** SLO targets, sample sizes and thresholds come only from
the user's data or are `[CONFIRM]` (no "industry standard" 99.9%); security and privacy
reviews never claim legal compliance (that is `[CONFIRM: legal]`); the postmortem is
blameless by rule (no person named as a cause); experiments never claim significance without
the numbers to compute it.

**Total in 0.1.3:** 20 existing + K3 ADR + 9 = **30 skills across 8 roles**.

## What moves from the 0.2.0 skill lists

| Was | Now |
|---|---|
| K4 `incident-postmortem` (SDM) | SRE `incident-postmortem` (this file) |
| K4 `threat-model-and-security-review` (SDE) | SEC `threat-model-and-security-review` (this file) |
| K13 `runbook` (SDE) and `on-call-handoff` (SDM) | SRE `write-runbook-and-handoff` (this file) |
| K4 `acceptance-verification` (SDE/PMT) | stays 0.2.0; UXD consulted |
| K14 goals/OKR (PMT) | stays 0.2.0; DAT consulted |

The 0.2.0 ceiling becomes 30 + (K4 − 2) + (K13 − 2) + K14 = **30 + 6 + 7 + 1 = 44**.

## Existing skills that change (NR7)

- `tpm/release-readiness-check`: sign-offs gain SRE (SLOs, runbook, on-call) and SEC
  (threat model / privacy review) rows; NO-GO while either is `[CONFIRM]`.
- `sde/technical-design-and-breakdown`: §Security & privacy points to the SEC threat model
  when one exists; §Observability references the SRE's `SLI-n`.
- `sde/deploy-plan-and-release`: rollback triggers reference `SLO-n` burn-rate alerts.
- `pmt/define-success-metrics`: instrumentation events hand to DAT's instrumentation spec.
- `pmt/draft-prd`: user journeys reference UXD `FL-n` once a flow spec exists.
- `sdm/operational-health-review`: incident data comes from SRE postmortems.

Each change re-runs the affected skill's fixture (R3.6).

## Related

- [06](06-open-decisions.md) D23 (resolved) · D24 (role codes) · D25 (ownership moves)
- [05](05-coverage.md) K4 / K13: the skills that move here
- [12](12-release-plan.md) R2: the breaking changes this adds
