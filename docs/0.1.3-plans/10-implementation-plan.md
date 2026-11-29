# 10 — Implementation plan: working 0.1.3

> **Status (2026-11-29):** implementation done except the ❌ rows. ⏭ marks a row the owner moved
> to a later release on 2026-11-29 (distribution, the head-to-head benchmark and other proof
> runs, dogfooding, the launch article). Decisions: [06](06-open-decisions.md).
> Fence: D8 resolved (0.1.3, large scope). Master table:
> [`README`](README.md).

The themed files ([01](01-evidence-repair.md)–[05](05-coverage.md)) say **what** and
**why**. This file says **in what order, touching which files, and how each step is shown to
be done**. **Done** flips to ✅ only when the item's Acceptance line is met. **new** marks a
test this plan adds.

## Resume here (updated 2026-11-28)

- **Branch:** `vfeat-0.1.3`. Commits are local only; push once, before the release steps,
  when the owner says so (R5).
- **Done in CP1:** S-3, S-6, E3, E4, E7, E8, E9, E10, F1, F4–F19 (see ✅ rows below).
- **Done ahead of CP2 (owner's call, 2026-11-28):** the four new roles, NR1–NR3, NR5–NR10
  (10u, 10v, 10y ✅; 10w, 10x landed, runs pending). 30 skills: 24 built, 6 planned.
  Owner ratified D24 (role codes), D25 (RACI cells), the canonical-story additions and the
  promotion of four new-role skills on 2026-11-29.
- **F3 first pass done (2026-11-28):** 29 runs stored, 420/488 checks (86.1%), 2 skills pass
  in full. See the run record for the six failure patterns and five fixture defects.
- **Features landed (2026-11-28, committed):** F3 round 2 (451/483); K1 three schemas; K3
  `sde/record-decision` (planned); K8 `## Handoff` in every schema, skeleton and fixture; K2
  design-led mode (docs); CLI `list`, `--org`, `--out`, `init`, `pack`; `calc-capacity.py`,
  `stories-to-csv.py`, `roadmap-to-ics.py`. Open: USER-GUIDE `--help` match, one real Jira CSV
  import (25c), L12, distribution (U1 etc.), proof (P1–P9),
  release.
- **Owner spot-check done (2026-11-29):** eight artifacts, "these look good". Next: release
  steps, each with its own approval.
- **Fix pass 2 (2026-11-29):** six rule fixes from the full run, rerun on Haiku, all changed as
  intended; one claimed failure withdrawn (L-45).
- **Full Haiku run (2026-11-29):** 470/552 checks, 2/30 skills in full. Next: owner spot-check
  of 8, then release steps, each with its own approval.
- **Immediately next (owner to choose order):** (1) round-2 residue: the status-review
  over-correction, four fixture/skill disagreements and three smaller slips are fixed
  (2026-11-29; targeted Haiku check, four of seven shown); ID numbering across hops stays open; (2) the rest of
  CP2 (L3 trace, L12); (3) distribution (U1 Agent Skills
  generator, U5 docs diet, P8 lite bundles); (4) proof (P1 benchmark, P9 dogfood, local-model run (harness `[CONFIRM: owner]`),
  owner spot-check of 8); (5) release, each step owner-approved.

## Before implementation starts

| # | Start condition | Done |
|---|---|---|
| S-1 | Every open decision in [06](06-open-decisions.md) has an outcome recorded (D1 remainder, D3, D9–D11, D13–D22) | ✅ 2026-11-28 |
| S-2 | D16 answered with concrete models, harnesses and budget, so P1/E2/X2 can run | ⚠️ class chosen (daily model + one local); oMLX chosen 2026-11-28, then dropped (owner, 2026-11-29: do not use it); fixes are verified on Claude (Haiku); local model for Phase 5 `[CONFIRM: owner]` |
| S-3 | A **baseline snapshot** is recorded before any change: `make gate` output, the 20 current bundles' hashes, and the current fixture Checks counts. The fix pass then shows its own delta | ✅ `tests/results/run-2026-11-28-v0.1.3-baseline.md` |
| S-4 | Phase sizes for CP1–CP4 are filled in by the owner, or left explicitly unsized | ❌ |
| S-5 | The owner confirms the R3 spot-check sample size and who acts as the separate checker | ❌ |
| S-6 | `docs/README.md` gets its index row for `0.1.3-plans/` as the first commit of the implementation (Seq 36 otherwise) | ✅ |

## Standing rules (apply to every step; no tracker row)

- **R3, quality protocol:** separate author and checker; arithmetic by script; lint before
  done; evidence stored; owner spot-check; same-change rule; checker findings logged
  ([12](12-release-plan.md)).
- **R5, commit plan:** all work on `vfeat-0.1.3`, merged to `main` on the owner's word;
  commit and push only on the owner's word;
  one commit per step with its CHANGELOG entry; release steps each approved.
- **Learnings log:** every step that teaches something (a defect, a method flaw, a false
  claim, a process lesson) adds an entry to [15](15-learnings.md) in the same commit, with
  evidence; field-test findings also update `field-test/FINDINGS.md`. The owner writes articles
  from these.
- **R7, success signals:** observed after release; targets are `[CONFIRM: owner]`.

## Checkpoints and blocking decisions

The 85+ steps group into four checkpoints. A checkpoint closes when its exit line holds.
Phase sizes are the owner's estimate, `[CONFIRM: owner]`; the kit invents no effort
numbers, its own plan included. Scope rule: anything not started by **CP3** moves to
0.2.0 ([12](12-release-plan.md) R4).

| CP | Phases (Seq) | Blocking decisions | Exit line | Size |
|---|---|---|---|---|
| **CP1: Truth** | 0 Decide; 1 Evidence (1–10); 1b Full review (10a–10p) | D9, D20, D21, D22 (D8 resolved) | Schema in the load; ID registry, import rule and schema fixes landed; 20 fixtures rebuilt from one story; all run logs corrected; status honest per D20 | `[CONFIRM: owner]` |
| **CP2: Enforcement** | 2 Code (11–13); 3 Enforce (14–24, 23a–23h) | D10, D17, D19 | L1–L6 + L9–L15 green on the rebuilt fixtures; the corpus catches every recorded field-test defect | `[CONFIRM: owner]` |
| **CP3: Reach** | 1c Pulled in (10q–10t); 1d New roles (10u–10y); 4 Distribute (25–29d, 25a–25d) | D1 (remaining parts), D11, D13, D15, D18, D24, D25 | Pulled-in schemas and skills built with fixtures; CLI verbs tested; native export fresh (if D11); docs diet done | `[CONFIRM: owner]` |
| **CP4: Proof & release** | 5 Proof (30–35b, P9); 6 Release (36–41) | D16 | Every R1 exit criterion (X1–X9) true | `[CONFIRM: owner]` |

The dogfood runs (P9) start at CP1, so the roadmap and RAID track the release itself,
and end at CP4 with the release-readiness check.

## The sequence

| Seq | Phase | Item | Plan | Target file(s) | Test / verify | Done |
|---|---|---|---|---|---|---|
| 0a | 0 Decide | D8: the 0.1.3 fence | [06](06-open-decisions.md) | — | — | ✅ |
| 0b | 0 Decide | D9: schema defect fixes | [06](06-open-decisions.md) | — | — | ✅ |
| 0c | 0 Decide | D10: script vs CLI | [06](06-open-decisions.md) | — | — | ✅ |
| 0d | 0 Decide | D11: reopen G4 | [06](06-open-decisions.md) | — | — | ✅ |
| 0e | 0 Decide | D12–D22 | [06](06-open-decisions.md) | — | — | ✅ |
| 1 | 1 Evidence | E9: versioning section | [01](01-evidence-repair.md) | `CONVENTIONS.md` | link check | ✅ |
| 2 | 1 Evidence | E3: `Serves` on design T-table | [01](01-evidence-repair.md) | `shared/output-schemas/technical-design-doc.md`, `skills/sde/technical-design-and-breakdown/SKILL.md` | `make check-bundles` | ✅ |
| 3 | 1 Evidence | E4: label `decision-record.md` | [01](01-evidence-repair.md) | `shared/output-schemas/decision-record.md` | link check | ✅ |
| 4 | 1 Evidence | E1: realign the 4 known fixtures | [01](01-evidence-repair.md) | `tests/pmt/draft-prd/`, `tests/pmt/slice-mvp-and-stories/`, `tests/tpm/program-roadmap-and-deps/`, `tests/sde/technical-design-and-breakdown/` | manual diff vs schema (L5 later) | ✅ superseded by F4 (`36f87e0`): all fixtures rebuilt |
| 5 | 1 Evidence | E1: audit the other 16 fixtures | [01](01-evidence-repair.md) | `tests/*/*/fixture.md` | audit list in the run log | ✅ superseded by F4 (`36f87e0`): two independent checks, [16](16-fixture-check.md) |
| 6 | 1 Evidence | E2: re-run affected skills | [01](01-evidence-repair.md) | `tests/results/run-YYYY-MM-DD-v0.1.3.md` *(new)* | recorded run | ✅ 2026-11-28, [`run-2026-11-28-v0.1.3`](../../tests/results/run-2026-11-28-v0.1.3.md) (420/488) |
| 7 | 1 Evidence | E5: resolution banners | [01](01-evidence-repair.md) | `field-test/FINDINGS.md`, `field-test/0*/findings.md` | link check | ✅ via F17 (`cd58f8c`): banner in `field-test/FINDINGS.md` and all 4 per-repo files |
| 8 | 1 Evidence | E11: cross-reference in the 0.1.2 tracker | [01](01-evidence-repair.md) | `docs/0.1.2-plans/10-implementation-plan.md` | link check | ✅ 0.1.2 tracker cross-references `0.1.3-plans` (F17) |
| 9 | 1 Evidence | E6: README status + layout | [01](01-evidence-repair.md) | `README.md` | link check | ✅ via F16 (`48a8468`) and NR10 (`ed90d56`) |
| 10 | 1 Evidence | Phase verify | — | — | `make gate` | ✅ `make gate` green at `ed90d56` |
| 10a | 1b Full review | F1: schema as load step 5 *(D22)* | [11](11-full-review.md) | `sdlc_squad/__init__.py`, `cli.py`, `scripts/build-bundles.sh`, `AGENTS.md`, `usage/USER-GUIDE.md`, `docs/TROUBLESHOOTING.md` | **new test**: each bundle and `prompt` output contains its bound schema | ✅ |
| 10b | 1b Full review | F5: ID-prefix registry + who-mints-what | [11](11-full-review.md) | `shared/system-conventions.md`, `CONVENTIONS.md`, schemas, skills | L1 U-ID rule (later) | ✅ |
| 10c | 1b Full review | F6: one-primary-import-target rule | [11](11-full-review.md) | `shared/system-conventions.md`, 6 schemas, skills | link check | ✅ |
| 10d | 1b Full review | F8: schema fixes (design T-table Serves+Owner, roadmap, test plan, sprint plan, scope-cut rebind) | [11](11-full-review.md) | `shared/output-schemas/*.md`, `roles/sdm.md` | bundles regenerated | ✅ |
| 10e | 1b Full review | F9: skill template + frontmatter *(D21)* + 20 descriptions | [11](11-full-review.md) | `skills/_TEMPLATE.md`, `skills/*/*/SKILL.md`, `scripts/check-frontmatter.py` | `make check-frontmatter`; **new test** for `metadata:` parsing | ✅ |
| 10f | 1b Full review | F7 + F10 + F11: split two-artifact skills; per-skill body fixes; remove numeric seeds | [11](11-full-review.md) | 20 `SKILL.md`, `usage/prompts-pmt.md` | bundles regenerated | ✅ |
| 10g | 1b Full review | F12: RACI + role-file fixes | [11](11-full-review.md) | `shared/raci.md`, `roles/*.md`, `skills/sdm/sprint-retro/SKILL.md` | L5 RACI check incl. SKILL rows | ✅ |
| 10h | 1b Full review | F13 + F14: charter, conventions, agent files, destinations | [11](11-full-review.md) | `WHAT-THIS-IS.md`, `CONVENTIONS.md`, `AGENTS.md`, `.github/copilot-instructions.md`, `shared/destinations/*` | link check | ✅ |
| 10i | 1b Full review | F2: capacity arithmetic (fixture, walkthrough, SKILL, prompts, scope-cut) | [11](11-full-review.md) | listed in F2 | L9 `calc-capacity.py` reproduces it | ⚠️ arithmetic fixed (45.0 everywhere, `2e8bd53`); `calc-capacity.py` (L9) still to do |
| 10j | 1b Full review | F4: rebuild all 20 fixtures from one story (supersedes E1 scope) | [11](11-full-review.md) | `tests/*/*/fixture.md` | L5 fixture↔schema; L1 on expected artifacts | ✅ 2026-11-28 (two independent checks, [16](16-fixture-check.md)) |
| 10k | 1b Full review | F3: run evidence (store artifacts; fix v0.1.0/v0.1.1/X2/v0.1.2 logs) | [11](11-full-review.md) | `tests/results/` | E2 re-run of **all 20**, paste mode, model named | ⚠️ all 29 run and stored 2026-11-28 (subagent harness, model named); old-log fixes, owner spot-check of 8 and a local-model run still open |
| 10l | 1b Full review | F15: usage guides + prompt books + my-org rule | [11](11-full-review.md) | `usage/*.md`, `sdlc_squad/cli.py:51`, `scripts/build-bundles.sh` | link check; walkthrough re-run | ✅ |
| 10m | 1b Full review | F16: docs + root files | [11](11-full-review.md) | listed in F16 | link check · docs-index test | ✅ |
| 10n | 1b Full review | F17: field test (banner, leakage disclosure, tracker truth, sample fixes, privacy) | [11](11-full-review.md) | `field-test/**`, `docs/0.1.2-plans/10-implementation-plan.md` | link check | ✅ |
| 10o | 1b Full review | F18 + F19: packaging/CI; 0.1.3 changelog `Fixed` | [11](11-full-review.md) | `pyproject.toml`, `MANIFEST.in`, `.github/workflows/checks.yml`, `CHANGELOG.md` | `make check`; CI once per release | ✅ (SHA-pinning open) |
| 10p | 1b Full review | F20: status note or flips *(D20)* | [11](11-full-review.md) | `README.md`, `docs/EVIDENCE.md`, frontmatter | `make check-frontmatter` | ✅ D20 note in `docs/EVIDENCE.md`, pointing to the stored run |
| 10q | 1c Pulled in | K1: RAID-log, program-status, PR-description schemas; rebind the 3 skills | [05](05-coverage.md) | `shared/output-schemas/{raid-log,program-status,pr-description}.md` *(new)*, 3 `SKILL.md`, `roles/tpm.md`, `roles/sde.md`, `docs/GITHUB-TEMPLATES.md` | fixture + recorded run per skill (with F4/E2) | ✅ 2026-11-28: `raid-log.md`, `program-status.md`, `pr-description.md`; 3 skills rebound; fixtures lint clean |
| 10r | 1c Pulled in | K3: ADR skill bound to `decision-record.md` | [05](05-coverage.md) | `skills/<role>/record-decision/SKILL.md` *(new)*, `shared/raci.md` row, role file(s), fixture | fixture + recorded run; L5 binding check | ⚠️ `sde/record-decision` built, `planned` (no run); no new RACI row (Option A: an ADR adds no decision right) |
| 10s | 1c Pulled in | K8: `## Handoff` section in every schema | [05](05-coverage.md) | `shared/output-schemas/*.md`, `usage/RELAY.md` | L4 verifies "Carried open" | ✅ 2026-11-28: one-line `## Handoff` (To · Carries · Open) before the Import target in all 19 schemas, skeletons and fixtures; RELAY updated |
| 10u | 1d New roles | NR1–NR3: charter, RACI to 8 columns, four role files | [13](13-new-roles.md) | `WHAT-THIS-IS.md`, `shared/raci.md`, `roles/{uxd,sre,sec,dat}.md` | RACI mirror test with 8 roles | ✅ 2026-11-28 (codes and cells are proposals, D24/D25 open) |
| 10v | 1d New roles | NR5–NR6: nine schemas + ID prefixes | [13](13-new-roles.md) | `shared/output-schemas/*.md`, `shared/system-conventions.md` | L5 binding; L1 rule tables | ⚠️ schemas and prefixes landed 2026-11-28; L1/L5 wait for the linter (CP2) |
| 10w | 1d New roles | NR4 + NR11: nine skills with fixtures and paste-mode runs | [13](13-new-roles.md) | `skills/{uxd,sre,sec,dat}/`, `tests/{uxd,sre,sec,dat}/`, `tests/results/` | L5 evidence; L1 on every artifact | ⚠️ skills + fixtures landed 2026-11-28, `planned`; runs come with F3 |
| 10x | 1d New roles | NR7: existing skills gain the new roles; re-run each | [13](13-new-roles.md) | listed in 13 §NR7 | re-runs recorded | ⚠️ edits landed 2026-11-28; re-runs come with F3 |
| 10y | 1d New roles | NR8–NR10: CLI, tooling, usage, root docs | [13](13-new-roles.md) | `sdlc_squad/cli.py`, `usage/`, `docs/`, `README.md` | `make gate`; no hard-coded counts | ✅ 2026-11-28 |
| 10t | 1c Pulled in | K2: design-led mode (docs only) | [05](05-coverage.md) | `usage/RELAY.md`, `roles/sde.md` input note | link check | ✅ 2026-11-28: design-led mode section in `usage/RELAY.md`; RACI question left to the owner |
| 23g | 3 Enforce | L14: `calc-throughput.py` | [02](02-enforcement.md) | `scripts/calc-throughput.py` *(new)* | **new test**: median; <3 sprints; mixed-scale refusal | ✅ 2026-11-29: `scripts/calc-throughput.py` + `tests/calc/` |
| 23h | 3 Enforce | L15: provenance footer | [02](02-enforcement.md) | `shared/output-schemas/*.md`, `scripts/lint-artifact.py` | **new test**: footer present + matches stamp; one paste observation per destination | ✅ 2026-11-29: merged into the L11 header stamp (no footer, no model or date field), so the Import target stays last; no paste observation |
| 25a | 4 Distribute | U2: `list`, `--org`, `init` | [04](04-distribution.md) | `sdlc_squad/cli.py`, `tests/cli/` | **new tests** per verb | ✅ `list`, `prompt --org`, `--out`, `init` (tests/cli/test_verbs.py) |
| 25b | 4 Distribute | U11: `pack` | [04](04-distribution.md) | `sdlc_squad/cli.py` (or `scripts/pack.py`), `tests/cli/` | **new tests**: markers, scrubber gate, symlink refusal | ✅ `pack` with a secrets gate (tests/cli/test_pack.py); minimal `sdlc_squad/scrub.py` until L10 |
| 25c | 4 Distribute | U4: Jira CSV exporter | [04](04-distribution.md) | `scripts/stories-to-csv.py` *(new)*, `shared/destinations/jira.md` | **new test** + one real CSV import observation | ⚠️ `scripts/stories-to-csv.py` (lint first, never calls Jira); one real Jira import still to observe |
| 25d | 4 Distribute | U12: roadmap → `.ics` | [04](04-distribution.md) | `scripts/roadmap-to-ics.py` *(new)* | **new test**: `[CONFIRM]` rows skipped | ✅ `scripts/roadmap-to-ics.py`; `[CONFIRM]` dates skipped and listed |
| 11 | 2 Code | E7: one load order | [01](01-evidence-repair.md) | `sdlc_squad/cli.py`, `tests/cli/test_load_order.py` *(new)* | **new test** | ✅ |
| 12 | 2 Code | E10: `--skill` validation | [01](01-evidence-repair.md) | `sdlc_squad/cli.py`, `tests/cli/test_prompt.py` | **new tests** (`../x`, `a/b`, unknown) | ✅ |
| 13 | 2 Code | E8: packaging + CI matrix + SHA pins | [01](01-evidence-repair.md) | `pyproject.toml`, `Makefile` (`sync` per D15), `.github/workflows/checks.yml` | `make check`; CI green on 3.9 + 3.x | ✅ (SHA-pinning open) |
| 14 | 3 Enforce | L1: artifact linter, universal rules | [02](02-enforcement.md) | `scripts/lint-artifact.py` *(new)* | **new** `tests/lint/test_universal.py` (pass on fixtures, fail on seeded breaks) | ✅ 2026-11-28: `scripts/lint-artifact.py`, U-START/U-IMPORT (reply shape), U-HTML, U-EMOJI, U-TABLE, U-DATE, U-ID, U-OWNER, U-CONFIRM |
| 15 | 3 Enforce | L1: per-schema rule tables (7 schemas) | [02](02-enforcement.md) | `scripts/lint-artifact.py` | **new** `tests/lint/test_schemas.py` | ⚠️ one generic rule, U-HEADER: every table header must match the bound schema or Output skeleton (all 16 schemas + 12 skeletons); section-order and cell rules per schema still to do |
| 16 | 3 Enforce | L2: linter↔schema drift test | [02](02-enforcement.md) | `tests/lint/test_drift.py` *(new)* | **new test** (seeded header edit fails) | ✅ U-HEADER reads the schemas directly, so the linter cannot drift from them; a schema header edit breaks the fixture lint in `make gate` |
| 17 | 3 Enforce | L6: known-defects corpus | [02](02-enforcement.md) | `tests/lint/corpus/` *(new, per D15)* + expected-findings file | **new test**: finds T-1, T-3, T-4, T-5, C-1, C-2 | ⚠️ corpus = the 29 stored 2026-11-28 replies (all fail U-START); field-test pre-fix corpus not wired |
| 18 | 3 Enforce | L3: trace + ready set (K9) | [02](02-enforcement.md) | `scripts/trace.py` *(new)* | **new** `tests/lint/test_trace.py`: catches R-3, R-4 on the corpus | ✅ 2026-11-29: `scripts/trace.py` + `tests/lint/test_trace.py`; run on the fixtures' chain (FEATURE-RELAY artifacts are not files); DEP clash is a word-overlap heuristic |
| 19 | 3 Enforce | L4: `[CONFIRM]` ledger | [02](02-enforcement.md) | `scripts/confirm-ledger.py` *(new)* | **new test**: count matches `grep -c` on 01 | ✅ 2026-11-29: `scripts/confirm-ledger.py`; the test compares whole-text marker counts (not `grep -c`, which counts lines); the Handoff section is skipped unless asked |
| 20 | 3 Enforce | L5: gate checks (evidence, binding, RACI mirror, fixture↔schema) | [02](02-enforcement.md) | `scripts/check-kit.py` *(new)*, `Makefile` (`gate`) | **new** `tests/docs/test_kit_checks.py` (seed-break per check) | ✅ 2026-11-29: `scripts/check-kit.py` (evidence, binding); RACI mirror, load order and fixture headers were already tests. "Named in a run" does not show a pass |
| 21 | 3 Enforce | L6: lint fixtures in `make gate` | [02](02-enforcement.md) | `Makefile` | `make gate` | ✅ every fixture expected artifact linted in `make gate` (`tests/lint/test_lint.py`) |
| 22 | 3 Enforce | L7: pre-commit recipe | [02](02-enforcement.md) | `docs/REVIEWING-OUTPUT.md` | link check | ✅ 2026-11-29: recipe in `docs/REVIEWING-OUTPUT.md` (not run in a real repo) |
| 23 | 3 Enforce | Update the stated limit | [02](02-enforcement.md) | `docs/LIMITATIONS.md` | link check | ✅ (LIMITATIONS reports the full Haiku run) |
| 23a | 3 Enforce | L9: `calc-capacity.py` (then RICE, dates) | [02](02-enforcement.md) | `scripts/calc-*.py` *(new)*, worked-example notes in the SDM/PMT skills' docs | **new** `tests/calc/`: reproduces fixture arithmetic; `[CONFIRM]` input yields no number | ✅ 2026-11-29: capacity (reproduces 45.0), RICE, dates; tests in `tests/calc/` and `tests/cli/test_tools.py`. Worked-example notes in the skills not added |
| 23b | 3 Enforce | L10: input scrubber | [02](02-enforcement.md) | `scripts/scrub.py` *(new)*, `docs/EXPORTS.md`, `docs/REVIEWING-OUTPUT.md` | **new** `tests/scrub/`: seeded corpus all caught; fixtures clean | ✅ 2026-11-29: `scripts/scrub.py` + `tests/scrub/`; deny-list is its own file, not a `my-org.md` slot (L-42, owner to confirm) |
| 23c | 3 Enforce | L11: schema version stamp *(if D17-a)* | [02](02-enforcement.md) | `shared/output-schemas/*.md`, `scripts/lint-artifact.py`, L5 bump check | **new test**: old-stamp artifact reported as older | ✅ 2026-11-29: stamp + `Version:` lines + U-STAMP; old stamp is a note. The "changed schema bumped its version" check is not built |
| 23d | 3 Enforce | L12: `trace.py --stale` | [02](02-enforcement.md) | `scripts/trace.py` | **new test**: edited + removed REQ reported | ⏭ |
| 23e | 3 Enforce | L13: `trace.py --mermaid` | [02](02-enforcement.md) | `scripts/trace.py` | **new test** + one GitHub render observation | ⚠️ 2026-11-29: `trace.py --mermaid` + longest chain; GitHub render observation open |
| 23f | 3 Enforce | U7: `make new-skill` | [04](04-distribution.md) | `scripts/new-skill.sh` *(new)*, `Makefile` | **new test**: gate fails on placeholders, passes when filled | ⏭ |
| 24 | 3 Enforce | Phase verify | — | — | `make gate` · `make test` | ✅ (`make gate` green at 7ff1e23) |
| 25 | 4 Distribute | U1: Agent Skills generator *(if D11)* | [04](04-distribution.md) | `scripts/build-agent-skills.sh` *(new)*, `Makefile` (`agent-skills`, `check-agent-skills`) | freshness check in `make gate` | ⏭ |
| 26 | 4 Distribute | U1: one recorded load per target harness | [04](04-distribution.md) | `tests/results/run-YYYY-MM-DD-u1-native.md` *(new)* | recorded run | ⏭ |
| 27 | 4 Distribute | U3 phase 1: interop mapping page *(if D13-a)* | [04](04-distribution.md) | `docs/INTEROP.md` *(new)*, `docs/README.md` | docs-index test | ⏭ |
| 28 | 4 Distribute | U5: docs diet | [04](04-distribution.md) | `docs/README.md`, `README.md` | docs-index test · link check | ⏭ |
| 29 | 4 Distribute | U6: teaching notes *(optional)* | [04](04-distribution.md) | `usage/prompts-*.md` | link check | ⏭ |
| 29a | 4 Distribute | P8: lite bundles | [03](03-proof.md) | `scripts/build-bundles.sh` (`--lite`), `usage/bundles-lite/` *(new)* | freshness check; recorded small-model run | ⏭ |
| 29b | 4 Distribute | U9: gallery build *(publish per D18)* | [04](04-distribution.md) | `scripts/build-gallery.py` *(new)* | freshness check; every page links its source | ⏭ |
| 29c | 4 Distribute | U8: team pack *(0.2.0 unless pulled in; D18)* | [04](04-distribution.md) | template repo or `templates/` | recorded clone → run → lint | ⏭ |
| 29d | 4 Distribute | U10: output-language slot *(0.2.0)* | [04](04-distribution.md) | `shared/glossary-and-org.md`, `shared/system-conventions.md` | recorded non-English run, lint clean | ⏭ |
| 30 | 5 Proof | P1: fix the rubric before any run | [03](03-proof.md) | `tests/results/run-YYYY-MM-DD-p1-head-to-head.md` *(new; rubric section first)* | rubric committed before results | ⏭ |
| 31 | 5 Proof | P1: run both arms × 4 features × 2 models | [03](03-proof.md) | same file | L1/L3 scores + answer-key coverage | ⏭ |
| 32 | 5 Proof | P2: fresh-session relay re-run (02-grafana) | [03](03-proof.md) | `field-test/02-grafana/relay-rerun/` *(new)*, a run log | L1 · L3 · L4 per hop | ⏭ |
| 33 | 5 Proof | P3: TPM status/RAID + SDE PR/deploy field-shape runs | [03](03-proof.md) | `tests/results/` | recorded runs | ⏭ |
| 34 | 5 Proof | P4: models record | [03](03-proof.md) | `docs/MODELS.md` | every row cites a run | ⏭ |
| 35 | 5 Proof | P5: external pilot *(owner-run)* | [03](03-proof.md) | field-feedback issues; `docs/ANTI-PATTERNS.md` | issue links | ⏭ |
| 35a | 5 Proof | P7: red-team fixtures, run on the P1 models | [03](03-proof.md) | `tests/redteam/` *(new)*, `docs/MODELS.md` | recorded run per model | ⏭ |
| 35c | 5 Proof | P9: dogfood (PRD, roadmap, RAID at CP1; PR plan at CP2; readiness at CP4) | [03](03-proof.md) | `docs/0.1.3-plans/dogfood/` *(new)*, `docs/EXAMPLES.md` | L1 clean; stored per F3 | ⏭ |
| 35d | 5 Proof | R1: exit criteria X1–X9 all true | [12](12-release-plan.md) | — | owner ticks R1 | ❌ |
| 35e | 5 Proof | R2: breaking-changes ledger → `docs/UPGRADING.md` + L1 old-shape hints | [12](12-release-plan.md) | `docs/UPGRADING.md`, `scripts/lint-artifact.py` | **new test**: each detectable old shape gets its hint | ✅ (`docs/UPGRADING.md` 0.1.3 table) |
| 35f | 6 Release | R6: corrections in CHANGELOG `Fixed` + release notes | [12](12-release-plan.md) | `CHANGELOG.md`, GitHub release notes | owner approves wording | draft ([notes](release-notes-v0.1.3.md)); owner approves wording |
| 35b | 5 Proof | K12 / K13: peer-review mode + second-wave skills *(0.2.0)* | [05](05-coverage.md) | `usage/RELAY.md`, `shared/output-schemas/`, `skills/` | fixture + recorded run per skill | ⏭ |
| 36 | 6 Release | Docs to release state | [07](07-scope-and-release.md) S3 | `README.md`, `PKG-README.md`, `ROADMAP.md`, `CHANGELOG.md`, `docs/README.md`, `docs/UPGRADING.md` | `make check-links` | ✅ (README, ROADMAP, UPGRADING) |
| 37 | 6 Release | Version bump | [07](07-scope-and-release.md) | `pyproject.toml`, `sdlc_squad/__init__.py` | `sdlc-squad --version` | ✅ (7ff1e23; wheel reports 0.1.3) |
| 38 | 6 Release | Security scans *(release time only)* | [07](07-scope-and-release.md) | — | `make security` | ✅ (trufflehog clean; gitleaks clean after L-48) |
| 39 | 6 Release | Gate, build, `twine check` | [07](07-scope-and-release.md) | `dist/` | `make gate` · `make check` | ✅ (`make check` passed) |
| 40 | 6 Release | PyPI upload, tag, GitHub release *(owner approves each)* | [07](07-scope-and-release.md) | tag `v0.1.3` | verify from the index | ❌ |
| 41 | 6 Release | P6: launch article draft | [03](03-proof.md) | per G7 | pre-publish fact check against P1 | ⏭ |

## Not scheduled in 0.1.3 (listed so nothing is lost)

| Item | Plan | Status | Why not now |
|---|---|---|---|
| K4: first wave of new skills (postmortem, threat model, release notes, migration plan, requirements checklist, acceptance verification, dev-ready story pack, repo-standards capture) | [05](05-coverage.md) | 0.2.0 | Each needs a RACI row, schema, fixture and run |
| K5: EARS requirement syntax | [05](05-coverage.md) | 0.2.0 | Schema + skill step change |
| K6: delta / update mode | [05](05-coverage.md) | 0.2.0 | New output shape; needs L3 first |
| K7: operating modes incl. clarify gate | [05](05-coverage.md) | 0.2.0 | Session behaviour change |
| K14: goals / OKR skill | [05](05-coverage.md) | 0.2.0 | New skill + schema |
| K15: org intake mode | [05](05-coverage.md) | 0.2.0 | New mode + fixture; pairs with U2 `init` |
| L8: model regression harness | [02](02-enforcement.md) | 0.2.0 | Needs L1 + P1's rubric first |
| K10: numeric complexity scores | [05](05-coverage.md) | **Refused** | Charter: not a predictor |
| K11: a fifth role | [05](05-coverage.md) | Decision D14 (recommended: no) | Charter change |

## Notes on order

- **Phase 1 before Phase 3:** the linter is tested against the fixtures, so the fixtures must
  be right first. Otherwise L1 encodes today's drift.
- **P1's rubric (Seq 30) is written before any P1 run**, so the metrics cannot be tuned to
  the result.
- **CHANGELOG:** each change gets its entry in the same commit (`AGENTS.md`), not at release.
- **Commits:** none are made by this plan. The owner commits when they choose.

## Related

- [07](07-scope-and-release.md): the fence and release steps
- [`../0.1.2-plans/10-implementation-plan.md`](../0.1.2-plans/10-implementation-plan.md): the
  prior tracker's format
