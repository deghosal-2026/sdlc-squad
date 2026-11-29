# 06 — Open decisions: the owner's calls

> **Status (2026-11-28):** all open. Nothing in this directory is scheduled until its
> decision is taken. D-numbering continues from
> [`../0.1.2-plans/06`](../0.1.2-plans/06-open-decisions.md) (D1–D7). Master table:
> [`README`](README.md).

## All decisions resolved (owner, 2026-11-28)

| # | Outcome |
|---|---|
| D1 | `list`, `--org`, `init`, `pack` in 0.1.3; `--copy`, `--context`, `doctor` → 0.2.0; `lint`/`trace` wrappers per D10 |
| D3 | Docs-only verification ledger now; frontmatter badges later |
| D8 | Release stays **0.1.3**, large scope accepted (recorded fence exception, E9) |
| D9 | Yes: E3, E4-A and the F5/F6/F8 schema defect fixes are in 0.1.3 |
| D10 | Scripts + `make` targets now; CLI wrappers 0.2.0. Rules as Python tables + the L2 drift test |
| D11 | Yes: a generated Agent Skills tree + a Claude Code plugin manifest; other targets documented in `TOOLS.md`. The tree ships in the repo; registry publication is a later owner call |
| D12 | K1 top 3 (RAID, program status, PR description), K3, K8, K2 (docs), plus U4, pulled in |
| D13 | Mapping page `docs/INTEROP.md` only; transforms 0.2.0 |
| D14 | ~~No fifth role~~ — **superseded by D23** |
| D15 | The wheel ships kit content only: no `docs/0.1.x-plans/`, no `field-test/` |
| D16 | The owner's daily chat model + one local model; exact versions recorded at run time |
| D17 | Schema version stamp (L11) in 0.1.3 |
| D18 | Team pack in a separate template repo; gallery built here, published by the owner |
| D19 | Calculators as scripts + worked-example notes; skills require them in 0.2.0 |
| D20 | Keep `built`; README/EVIDENCE note names what is stale and the 0.1.3 re-run that closes it |
| D21 | Agent Skills frontmatter shape (`metadata:` nesting), after a `[CONFIRM]` of the current spec field list; `check-frontmatter.py` updated in the same change |
| D22 | Yes: the bound schema becomes load step 5 in CLI, bundles and docs, in 0.1.3 |
| D23 | **Expand to eight roles in 0.1.3** (owner, 2026-11-28; reverses D14): UX / Product Designer, SRE / Reliability, Security & Privacy, Data & Analytics — [13](13-new-roles.md) |
| D24 | Role codes `uxd`, `sre`, `sec`, `dat` (proposed in [13](13-new-roles.md); the owner may rename before NR3 lands). **Ratified by the owner 2026-11-29** |
| D25 | Ownership moves: postmortem, runbook and on-call handoff → SRE; threat model → SEC; the proposed RACI cells in [13](13-new-roles.md) are ratified cell by cell in NR2. **Ratified by the owner 2026-11-29**, with the canonical-story additions |

The option-by-option sections below are kept as the record of what was weighed.

## Owner direction recorded 2026-11-28

- **D1 (partly resolved):** U2's `list`, `--org` and `init` come into this release, and so
  does U11 `pack`. Still open: `--copy`, `--context`, `doctor`, and the `lint`/`trace`
  wrappers (D10).
- **D12 (resolved):** K1 top 3 schemas (RAID, program status, PR description), K3 ADR
  skill, K8 handoff section and K2 design-led mode (docs only) come into this release.
  U4, the Jira CSV exporter, also comes in.
- **D8 (resolved 2026-11-28): the release stays 0.1.3, large scope accepted** ("large is
  no issue for now"). 0.1.3 carries fixes, tooling, evidence, and the pulled-in skills,
  schemas and CLI verbs. This is a deliberate fence exception, like 0.1.1's G1 and 0.1.2's
  schema fold-in. E9 records it in `CONVENTIONS.md` §Versioning so the rule and the
  practice match. Items still listed as 0.2.0 stay there.

## Carried from 0.1.2

- **D1 — CLI behaviour in a patch?** (W1 `--copy`/`--out`, W2 `--context`, W3 `doctor`).
  Partly resolved above. It now also governs U2.
- **D3 — Skill maturity badges** (R4: docs ledger vs frontmatter). Still open. Note that
  L5's *evidence* check gives badges a mechanical basis if the owner wants them.

## D8 — What may 0.1.3 contain? (**resolved** 2026-11-28; see top)

- **(a) Docs-only patch:** E5, E6, E9, E11, L7, U5, U6, and the P-runs as recorded
  evidence. Everything else goes to 0.2.0.
- **(b) Fixes + tooling + evidence:** (a) plus:
  - the E-code fixes (E7, E8, E10)
  - the two schema defect fixes (E3, E4-A, via D9)
  - L1–L6 as **scripts**
  - U1 as a generated tree (if D11)

  New skills, new schemas and new CLI subcommands stay 0.2.0. *(Recommended: it is the
  0.1.2 I7 precedent (scripts and gates in a patch) applied to the kit's main limit, and it
  keeps skill behaviour stable.)*
- **(c) Call it 0.2.0:** pull U2, K1 (top 3), K3 and K4's first skills in, and ship the
  enforcement plus features as a minor.
- **Effect:** E9 writes the outcome into `CONVENTIONS.md`.

## D9 — Schema defect fixes in 0.1.3

- E3 (add `Serves` to the design T-table) and E4 (label `decision-record.md` unbound).
- **(a) Yes, as defect fixes.** They complete rules 0.1.2 already shipped; they add no
  new behaviour. *(Recommended.)*
- **(b) Defer to 0.2.0.** R-4 stays possible meanwhile.

## D10 — Enforcement surface: script or CLI?

- **(a) `scripts/*.py` + `make` targets in 0.1.3; CLI wrappers in 0.2.0.** *(Recommended:
  matches I7, and avoids deciding D1 to ship L1.)*
- **(b) `sdlc-squad lint|trace|ledger` now.** Pip users get it without a clone, but it needs
  D1 = yes.
- **(c) Both now.**
- **Sub-decision:** rules as Python tables plus the L2 drift test (recommended for 0.1.3),
  or a machine-readable block inside each schema (0.2.0, schema-format change).

## D11 — Reopen G4: native skill packaging (U1)?

- **(a) Yes: a generated Agent Skills tree plus a Claude Code plugin manifest**, with other
  targets documented in `TOOLS.md`. *(Recommended: the landscape is install-first, and
  pasting four files is the main friction.)*
- **(b) Yes, all targets** (Agent Skills, plugin, Cursor rules, Copilot instructions).
- **(c) Keep G4 declined.**
- **Sub-decision:** publish on skills.sh (registry install telemetry is the registry's), or
  ship the tree in the repo only.

## D12 — Which coverage items (K) enter 0.1.3, if any? (**resolved** 2026-11-28; see top)

- **(a) None:** all K items go to 0.2.0. *(Recommended under D8-b.)*
- **(b) K1 top 3** (RAID, program status, PR description) **+ K3 ADR**.
- **(c) (b) + K4's first two skills** (`incident-postmortem`, `requirements-quality-checklist`).

## D13 — Interop exports (U3): which tools, and when?

- **(a) Mapping page only in 0.1.3** (`docs/INTEROP.md`); transforms in 0.2.0.
  *(Recommended.)*
- **(b) Transforms in 0.1.3** for one target (Spec Kit recommended: GitHub-hosted, widest
  reach).
- **(c) Not at all.**
- Each target's layout is `[CONFIRM]` against that tool's current docs before any work.

## D14 — A fifth role?

- **(a) No:** QA lives in SDE test skills plus K4 `acceptance-verification`; analysis lives
  in PMT discovery. *(Recommended.)*
- **(b) Add QA** (charter change: "four roles").

## D15 — What does the wheel ship?

- **(a) Kit content only:** roles, skills, shared, usage, the user-facing docs, tests
  (fixtures and results). Drop `docs/0.1.x-plans/` and keep `field-test/` in the repo only.
  *(Recommended.)*
- **(b) Everything, as today.**
- **(c) Kit content + field-test** (it is evidence).

## D16 — Which models for P1, and who pays the run?

- Owner's choice. Recommended: the owner's daily model plus one **local** model (the
  charter's "a fully local model works" claim needs evidence). Record exact versions.
  `[CONFIRM: owner — models, harnesses, budget]`.

## D17 — Schema version stamp (L11): 0.1.3 or 0.2.0?

- **(a) 0.1.3**, alongside the linter: one header line per schema plus the read-back step,
  re-run with E2. *(Recommended: the linter is more reliable with it, and it stops the next
  E1-style drift for users too.)*
- **(b) 0.2.0:** the linter infers the schema version from structure until then.

## D18 — Team pack and gallery: where do they live, and is anything published?

- **Team pack (U8):** (a) a second template repo *(recommended: keeps user-space out of
  the kit, per `UPGRADING.md`)* · (b) a `templates/` folder in this repo.
- **Gallery (U9):** (a) build only, owner publishes to GitHub Pages when ready
  *(recommended)* · (b) build and publish in the release · (c) skip.
- Publishing is an outward step, so it happens only on the owner's explicit go.

## D19 — Calculators (L9): scripts only, or skills that require them?

- **(a) Scripts + worked-example notes in 0.1.3; skills require them in 0.2.0.**
  *(Recommended: no skill behaviour change in the patch.)*
- **(b) Require them in the skills now:** a skill step change.

## D20 — Status honesty until the fixture re-runs land (F20)

The full review ([11](11-full-review.md)) found that the fixtures fail their own Checks,
that three 0.1.2-changed skills were never re-run, and that the paste path is unevidenced
(F1).

- **(a) Keep `built`; add a README / EVIDENCE note** naming what is stale and the 0.1.3
  re-run that closes it. *(Recommended if F4 + E2 land within 0.1.3: honest and
  proportionate.)*
- **(b) Flip affected skills to `in-progress`** until their rebuilt fixture passes. This
  is the charter's literal rule, and it would flip most of the 20.
- **(c) No change** (not recommended: the charter calls a status without evidence a
  defect).

## D21 — Frontmatter shape (F9)

- **(a) Agent Skills-compatible:** `name` + `description` top-level, kit fields under
  `metadata:` (role, status, created, output-schema, import-target), and
  `check-frontmatter.py` updated in the same change. *(Recommended, pending a
  `[CONFIRM]` of the current Agent Skills field list; it pairs with U1.)*
- **(b) Keep today's top-level keys**, add only `output-schema`.
- Either way, rewrite all 20 descriptions (third person, what + when + trigger phrases)
  from the drafts in [11](11-full-review.md).

## D22 — Load the bound schema in every session (F1)

- **(a) Yes, as load step 5 in the CLI, bundles and docs, in 0.1.3.** *(Recommended:
  without it the kit's central claim is untested on its main path.)* This is a CLI and
  generated-artifact behaviour change, so an explicit fence exception.
- **(b) Docs-only:** tell users to paste the schema too (TROUBLESHOOTING, USER-GUIDE).
- **(c) 0.2.0.**

## Related

- [07](07-scope-and-release.md): the fence these decisions set
- [`../0.1.1-plans/06-open-decisions.md`](../0.1.1-plans/06-open-decisions.md): G4/G5 history
