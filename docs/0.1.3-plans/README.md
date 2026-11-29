# 0.1.3 plans — fixes, enforcement, and the features the landscape says are missing

Working plan for v0.1.3. It comes from two inputs:

1. **The repo review of 2026-11-28** (PRD → design → code) against `main` @ `a52e3f7`,
   which is reproduced with stable IDs in [09](09-review-findings.md).
2. **A landscape scan of 2026-11-28**, run with live web access at the owner's request, of
   spec-driven and agentic-SDLC tools the 2026-11-23 scan
   ([`../0.1.1-plans/08`](../0.1.1-plans/08-competitive-landscape.md)) did not cover: GitHub
   Spec Kit, OpenSpec, Kiro, Task Master, BMAD-METHOD, Agent OS, GSD and promptfoo. It is in
   [08](08-landscape-delta.md).

**State (2026-11-29):** implemented on branch `vfeat-0.1.3`; all 30 skills built and tested
([final field test](../../tests/results/run-2026-11-29-v0.1.3-field-final.md)). The head-to-head
(P1), distribution (U1, U3, U5, U8–U10) and the other proof runs moved to the next release
(owner, 2026-11-29). Done and moved rows: tracker ([10](10-implementation-plan.md)).

## The goal for 0.1.3

The goal is to turn the kit's central promise ("schema-bound, never invented") from a
**prompt convention** into something **checked by a program**, and to make the evidence
behind `status: built` true again. Then come the cheapest features that remove adoption
friction. In priority order:

1. **Fix the evidence.** The 0.1.2 schema changes were never re-run against the fixtures,
   and some fixtures now contradict their schemas ([01](01-evidence-repair.md)).
2. **Ship deterministic enforcement:** an artifact linter, a cross-artifact trace check, a
   `[CONFIRM]` ledger, and the gate checks that would have caught the drift
   ([02](02-enforcement.md)).
3. **Prove the value:** a recorded head-to-head of a bare model against the kit, scored on
   the field-test answer keys ([03](03-proof.md)).
4. **Remove friction:** native skill packaging, a few CLI verbs, and interop with the
   spec-driven coding tools ([04](04-distribution.md)).
5. **Close coverage gaps:** schemas for the 12 skills that have none, and the skills the
   landscape shows are missing ([05](05-coverage.md)). Part of this is pulled into 0.1.3; the rest goes to **0.2.0** unless
   the owner pulls it in.

## The fence question (decide first)

The 0.1.2 plan says a patch is "docs-only + generated artifacts", citing `CONVENTIONS.md`.
**`CONVENTIONS.md` contains no such rule.** The fence exists only in the plan files and the
CHANGELOG. 0.1.3 as asked (fixes **and** new features) crosses that fence. [06](06-open-decisions.md)
**D8** decides what 0.1.3 may contain, and **E9** writes the answer into `CONVENTIONS.md` so
the rule stops living only in plans.

**Decided (D8, 2026-11-28):** 0.1.3 keeps its name and takes the large scope:
- the evidence fixes and the full-review fixes (F1–F20)
- the deterministic tooling (scripts and gates)
- the recorded proof runs
- the pulled-in skills, schemas and CLI verbs

This is a recorded fence exception. Items still marked 0.2.0 stay there.

## Scope rules

- **Charter first** (`WHAT-THIS-IS.md`): no network, no API client, no auto-import, no
  telemetry, no credentials, not a code generator, one role per session. A landscape
  feature that needs any of these is **refused** in [08](08-landscape-delta.md). It is not
  deferred.
- **Tooling stays offline and deterministic.** Scripts read local Markdown and print
  findings. No model calls inside the kit's own tooling. A model run is something the user
  does and records.
- **Evidence before status.** No `built` claim without a fixture and a recorded run
  (`WHAT-THIS-IS.md` contract point 6). A schema change re-runs its skills in the same
  change.
- **Landscape claims are search-result claims**, retrieved 2026-11-28. They are not code
  audits. Anything that would need a live check carries `[CONFIRM]`.
- The fictional org stays **Meridian Outfitters**. No real org data.

## Legend

| Prefix | Theme | File |
|---|---|---|
| **E** | Evidence repair: fixes from the review | [01](01-evidence-repair.md) |
| **L** | Lint, trace & gates: deterministic enforcement | [02](02-enforcement.md) |
| **P** | Proof: benchmark, relay re-run, field coverage, pilot | [03](03-proof.md) |
| **U** | Usage & distribution: packaging, CLI, interop | [04](04-distribution.md) |
| **K** | Kit coverage: schemas, modes, new skills | [05](05-coverage.md) |
| **D** | Open decisions: the owner's calls (continues 0.1.2's D-numbering) | [06](06-open-decisions.md) |
| **S** | Fence, forward-pointers, release mechanics | [07](07-scope-and-release.md) |

## File map

| File | What it holds | Items |
|---|---|---|
| [01-evidence-repair.md](01-evidence-repair.md) | Make `built` true again; fix stale self-reports and small code defects | E1–E11 |
| [02-enforcement.md](02-enforcement.md) | Linter, trace, `[CONFIRM]` ledger, gates, calculators, scrubber, version stamp, staleness, diagrams | L1–L13 |
| [03-proof.md](03-proof.md) | Head-to-head benchmark, fresh-session relay, untested skills, pilot, article, red-team, lite bundles | P1–P8 |
| [04-distribution.md](04-distribution.md) | Native packaging, CLI verbs, interop, docs diet, scaffolding, team pack, gallery, language | U1–U10 |
| [05-coverage.md](05-coverage.md) | Schemas for 12 skills, design-led mode, new skills (two waves), EARS, delta mode, peer review | K1–K13 |
| [06-open-decisions.md](06-open-decisions.md) | Carried D1/D3 + new D8–D22 | D |
| [07-scope-and-release.md](07-scope-and-release.md) | In / 0.2.0 / refused, must-not-regress, release steps | S1–S3 |
| [08-landscape-delta.md](08-landscape-delta.md) | The 2026-11-28 scan: tool by tool, delta features, adopt/adapt/refuse | reference |
| [09-review-findings.md](09-review-findings.md) | The 2026-11-28 repo review, enumerated, with corrections | reference |
| [10-implementation-plan.md](10-implementation-plan.md) | Sequence, target files, tests, done tracker | tracker |
| [11-full-review.md](11-full-review.md) | Every-file review (2026-11-28): top 10 findings, skill scorecard, 20 proposed descriptions, template + frontmatter, per-fixture fixes | F1–F20 |
| [13-new-roles.md](13-new-roles.md) | Four new roles (Designer, SRE, Security & Privacy, Data & Analytics), nine skills, nine schemas, the RACI expansion | NR1–NR11 |
| [14-canonical-story.md](14-canonical-story.md) | The single source of facts for every fixture and example (sums checked by script) | F2, F4, F15 |
| [16-fixture-check.md](16-fixture-check.md) | Independent check of the 20 rebuilt fixtures: blocking and should-fix list (fixes pending) | F4 |
| [15-learnings.md](15-learnings.md) | **Living learnings log** — what the review and fix pass taught, each with evidence (article source) | L-n |
| [12-release-plan.md](12-release-plan.md) | Running the release: exit criteria, breaking-changes ledger, fix-pass quality protocol, contingencies, commit plan, public corrections, success signals | R1–R7 |

## Master table

| ID | Item | Class (recommended) | Depends on |
|---|---|---|---|
| E1 | Realign all fixtures to their current schemas | 0.1.3 fix | — |
| E2 | Re-run affected skills; record the run | 0.1.3 fix | E1 |
| E3 | Design schema: add the `Serves` column to the T-table | 0.1.3 fix (D9) | — |
| E4 | `decision-record.md`: bind it (K3) or label it unbound | 0.1.3 fix (D9) | — |
| E5 | Correct stale self-reports (`FINDINGS.md`, per-repo findings) | 0.1.3 fix | — |
| E6 | README status/layout accuracy | 0.1.3 fix | — |
| E7 | One source for the load order | 0.1.3 fix | — |
| E8 | Packaging & CI hygiene | 0.1.3 fix (D15) | — |
| E9 | Write the version fence into `CONVENTIONS.md` | 0.1.3 fix | D8 |
| E10 | CLI `--skill` input validation | 0.1.3 fix | — |
| E11 | Mark the open field-test remainders honestly in the tracker | 0.1.3 fix | — |
| L1 | `scripts/lint-artifact.py`: schema-aware artifact linter | 0.1.3 tooling (D10) | E1, E3 |
| L2 | Linter-vs-schema drift test | 0.1.3 tooling | L1 |
| L3 | `scripts/trace.py`: cross-artifact consistency + ready set | 0.1.3 tooling | L1 |
| L4 | `[CONFIRM]` ledger | 0.1.3 tooling | L1 |
| L5 | Gate checks: evidence, RACI mirror, fixture↔schema, binding | 0.1.3 tooling | E1 |
| L6 | Dogfood: lint fixtures + field-test corpus in CI | 0.1.3 tooling | L1 |
| L7 | User-side pre-commit recipe | 0.1.3 docs | L1 |
| L8 | Model regression harness | 0.2.0 pointer (was V6) | L1, P1 |
| P1 | Head-to-head: bare model vs kit | 0.1.3 evidence (D16) | L1 |
| P2 | Fresh-session relay re-run | 0.1.3 evidence | — |
| P3 | Field-shape runs for the 14 untested skills | 0.1.3 → 0.2.0 | E2 |
| P4 | A second model in `MODELS.md` | 0.1.3 evidence | P1 |
| P5 | External pilot | 0.1.3 evidence (owner-run) | — |
| P6 | Launch article (X1), built on P1 | 0.1.3 docs | P1 |
| U1 | Native Agent Skills / plugin export | 0.1.3 generated (D11) | E7 |
| U2 | CLI: `list`, `--org`, `init` (pulled in); `--out`, `lint`, `trace` (D1 / D10) | **Pulled in** (part) | L1, L3 |
| U3 | Interop exports (Spec Kit / OpenSpec / Kiro layouts) | 0.2.0 (D13) | L1 |
| U4 | Jira CSV exporter (was I3) | **Pulled in** | L1 |
| U5 | Docs diet: plans out of the wheel and the front door | 0.1.3 docs (D15) | — |
| U6 | "Why this works" teaching notes in prompt books | 0.1.3 docs (optional) | — |
| K1 | Canonical schemas for the 12 unbound skills | **Top 3 pulled in** (RAID, status, PR); other 9 → 0.2.0 | L1 |
| K2 | Design-led feature mode (FINDINGS §4 A1) | **Pulled in** (docs only) | — |
| K3 | ADR skill bound to `decision-record.md` | **Pulled in** | E4 |
| K4 | New skills: postmortem, threat model, release notes, migration plan, requirement-quality checklist, acceptance verification, dev-ready story pack, repo-standards capture | 0.2.0 | K1 |
| K5 | EARS as an optional REQ syntax | 0.2.0 | — |
| K6 | Delta / update mode (ADDED · MODIFIED · REMOVED) | 0.2.0 (was W5) | L3 |
| K7 | Operating modes incl. a clarify gate | 0.2.0 | — |
| K8 | Handoff block as a schema field | **Pulled in** | L4 |
| K9 | Dependency ready set ("what can start next") | 0.1.3 inside L3 | L3 |
| K10 | Numeric complexity scores | **Refused** (charter) | — |
| K11 | A fifth role (QA / analyst) | Superseded: D23 adds four roles ([13](13-new-roles.md)) | — |
| L9 | Deterministic calculators (capacity, RICE, dates) | 0.1.3 tooling (D19) | E1 |
| L10 | Input scrubber: PII, secrets, prompt-injection shapes | 0.1.3 tooling | — |
| L11 | Schema version stamp on every artifact | D17 | L1 |
| L12 | Staleness check across artifacts | 0.1.3 inside L3 | L3, L11 |
| L13 | Mermaid diagrams from the IDs | 0.1.3 inside L3 | L3 |
| P7 | Red-team fixtures | 0.1.3 evidence | L1 |
| P8 | Lite bundles for small local models | 0.1.3 generated | E7 |
| U7 | `make new-skill` scaffolding | 0.1.3 tooling | L5 |
| U8 | Team pack (template repo) | 0.2.0 (D18) | L1, L10 |
| U9 | Static examples gallery | 0.1.3 build; publish per D18 | L1 |
| U10 | Output-language slot | 0.2.0 | L1 |
| K12 | Cross-role peer-review mode | 0.2.0 | — |
| K13 | Second wave of skills (9) | 0.2.0 | K1 |
| F1 | **Load the bound schema in every session** (no bundle contains it today) | D22 (recommended 0.1.3) | E7 |
| F2 | Capacity arithmetic: 39.0 vs 43.0 vs 46.0 | 0.1.3 fix | — |
| F3 | Recorded runs store their artifacts; fix the run logs | 0.1.3 fix | — |
| F4 | Rebuild all 20 fixtures from one story (supersedes E1 scope) | 0.1.3 fix | F5, F6, F8 |
| F5 | ID-prefix registry + who-mints-what | 0.1.3 fix (D9) | — |
| F6 | One-primary-import-target rule | 0.1.3 fix (D9) | — |
| F7 | Split two-artifact skills into runs | 0.1.3 fix (D12) | F9 |
| F8 | Schema fixes (design, roadmap, test plan, sprint plan, scope-cut) | 0.1.3 fix (D9) | F5 |
| F9 | Skill template + frontmatter + 20 descriptions | D21 | — |
| F10 | Per-skill body fixes | 0.1.3 fix | F9 |
| F11 | Remove numeric seeds from steps/examples | 0.1.3 fix | F9 |
| F12 | RACI + role-file fixes | 0.1.3 fix | — |
| F13 | Charter, conventions, agent files | 0.1.3 fix | E9 |
| F14 | Destination contracts | 0.1.3 fix | — |
| F15 | Usage guides, prompt books, one my-org rule | 0.1.3 fix | F2 |
| F16 | Docs + root files | 0.1.3 fix | — |
| F17 | Field test: banner, leakage disclosure, tracker truth | 0.1.3 fix | E5 |
| F18 | Packaging + CI | 0.1.3 fix | E8 |
| F19 | Post-tag drift → 0.1.3 `Fixed` | 0.1.3 fix | — |
| F20 | Status honesty until re-runs land | D20 | F4, E2 |
| L14 | Throughput from the team's own sprint history | **Pulled in** | L9 |
| L15 | Provenance footer on every artifact | **Pulled in** | L11 |
| U11 | Code excerpt packer `sdlc-squad pack` | **Pulled in** (D1) | L10 |
| U12 | Calendar export from roadmap milestones | **Pulled in** | F5 (`MS-n`) |
| K14 | Goals / OKR skill | 0.2.0 | F5 |
| K15 | Org intake mode (draft `my-org.md` from team docs) | 0.2.0 | U2 `init` |
| P9 | Dogfood: run the kit on its own release | 0.1.3 evidence | F4, F1 |
| R1 | Release exit criteria X1–X9 | 0.1.3 release | all |
| R2 | Breaking-changes ledger + migration notes | 0.1.3 release | F5–F9, K1, K8, L11, L15 |
| R3 | Quality protocol for the fix pass | 0.1.3 process | — |
| R4 | Contingencies, decided in advance | 0.1.3 process | — |
| R5 | Commit plan (main, no branches, owner-approved) | 0.1.3 process | — |
| R6 | Public corrections (CHANGELOG, release notes, article) | 0.1.3 release | F16, F19 |
| R7 | Success signals after release | 0.1.3 release | P1, P5 |
| NR1–NR11 | **Eight roles:** Designer, SRE, Security & Privacy, Data & Analytics + 9 skills + 9 schemas | **0.1.3, CP3** (D23) | CP1, CP2 |

**Moved into this release from 0.2.0 (owner direction, 2026-11-28):** U2 `list` /
`--org` / `init`, U4 Jira CSV exporter, K1 (RAID, program status, PR description schemas),
K3 ADR skill, K8 handoff section, K2 design-led mode (docs only). **D8 resolved:** the
release stays **0.1.3** with this larger scope, as a recorded fence exception
([06](06-open-decisions.md), E9).

## Related

- [`../0.1.2-plans/`](../0.1.2-plans/README.md): the prior plan; D1/D3 and the 0.2.0
  forward-pointers carry from its [07](../0.1.2-plans/07-scope-and-release.md)
- [`../../field-test/FINDINGS.md`](../../field-test/FINDINGS.md): the field-test review that
  several items close out
- [`../LIMITATIONS.md`](../LIMITATIONS.md): the stated limits that L1/L3/K6 begin to retire
