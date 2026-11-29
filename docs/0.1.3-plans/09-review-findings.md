# 09 — Review findings (2026-11-28), enumerated

This is a reference file. It holds the repo review that seeds this plan, done read-only
against `main` @ `a52e3f7`, in three passes: product (charter, README, PRD skill), design
(roles, schemas, relay, field test), and code (package, scripts, CI). Each finding points at
the plan item that addresses it.

## Corrections made while planning (the review's own read-back)

Two statements in the first review were wrong and are corrected here.

| First review said | Correct | Evidence |
|---|---|---|
| "Schema-bound is true for 9 of 20 skills" | **8 of 20**, and 2 of those bind to a *section* of another schema | each `SKILL.md` §Output binding; see [05](05-coverage.md) K1 |
| "The SDM hop was never substantively exercised" (taken from FINDINGS §7.3) | 01-kubernetes's sprint plan has a **synthetic team** section that exercises it; FINDINGS §7.3 is stale | `field-test/01-kubernetes/artifacts/sdm-sprint-plan.md:21` |

## Product

| ID | Finding | Item |
|---|---|---|
| RV-1 | "Why not just ask the chat directly?" is asserted, never measured | P1 |
| RV-2 | Evidence is one author, one model (GLM-5.3); no outside runs or pilot | P4, P5 |
| RV-3 | "Bound to a schema" holds for 8/20 skills | K1 |
| RV-4 | Only 6/20 skills ran on real material | P3 |
| RV-5 | Missing SDLC artifacts: postmortem, threat model, ADR skill, release notes, migration plan | K3, K4 |
| RV-6 | The SDE skills treat code as pasted even in agent harnesses that can read the repo; "no network" and "may read local files" are different rules | K4 `repo-standards-capture`; a one-line clarification in `roles/sde.md` Boundaries is a candidate under D12 |

## Design

| ID | Finding | Item |
|---|---|---|
| RV-7 | 0.1.2 schema changes not re-run; fixtures contradict schemas (draft-prd, stories, roadmap) | E1, E2 |
| RV-8 | Design schema requires REQ/US traceability but its T-table has no column | E3 |
| RV-9 | `decision-record.md` is bound by no skill | E4, K3 |
| RV-10 | Handoff block is a manual habit; fresh-session relay never run | P2, L4, K8 |
| RV-11 | `FINDINGS.md` header and A-5 contradict the shipped state | E5 |
| RV-12 | Design-led mode (FINDINGS §4 A1) never classified or shipped | E11, K2 |

## Code

| ID | Finding | Item |
|---|---|---|
| RV-13 | No artifact linter; enforcement is prompt-only (`LIMITATIONS.md`) | L1–L6 |
| RV-14 | No gate for: built ⇒ evidence, RACI mirror, fixture↔schema | L5 |
| RV-15 | CLI has no `list`, `--org`, `init` | U2 |
| RV-16 | `--skill` unvalidated (`../` accepted) | E10 |
| RV-17 | Load order defined in four places; ID prefixes in two | E7 |
| RV-18 | Wheel ships internal plans; `*.sql` glob with no SQL; CI on one Python | E8, D15 |
| RV-19 | `check-links` ignores `#anchor` validity | candidate L5 extension (not scheduled) |
| RV-20 | The "docs-only patch" fence is cited to `CONVENTIONS.md` but is not in it | E9, D8 |

## Related

- [01](01-evidence-repair.md) · [02](02-enforcement.md) · [03](03-proof.md) ·
  [04](04-distribution.md) · [05](05-coverage.md)
