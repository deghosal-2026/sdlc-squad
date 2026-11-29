# 12 — Release plan: how 0.1.3 is run, checked, and shipped

> **Status (2026-11-28):** planned, not started. This file is about **running** the release,
> not about features: exit criteria, breaking changes, the quality protocol for the fix pass,
> contingencies, commits, public corrections, and success signals. Checkpoints are in
> [10](10-implementation-plan.md). Master table: [`README`](README.md).

## R1 — Release exit criteria (the definition of done for 0.1.3)

0.1.3 ships only when **every** line below is true. The tracker being all ✅ is not
enough: 0.1.2's ticks claimed more than its files showed ([11](11-full-review.md) F17).

| # | Criterion | Shown by |
|---|---|---|
| X1 | All 20 rebuilt fixtures (F4) pass **L1 lint** and their own Checks | `make gate` (L6 lints the fixtures) |
| X2 | All **30** skills (20 existing + ADR + 9 for the new roles) re-run **in paste mode** (fresh chat + bundle that now includes the schema, F1) on **≥ 2 models** (D16), with the emitted artifacts **stored** beside the log (F3) | `tests/results/run-YYYY-MM-DD-v0.1.3/` |
| X3 | Every emitted artifact in X2 passes L1, and every multi-artifact chain passes L3 | lint/trace output saved in the run folder |
| X4 | `make gate` is green with every new check: L5 (evidence, binding, RACI mirror incl. SKILL rows, fixture↔schema, load order), L2 drift, L6 corpus, bundle and agent-skill freshness | CI on the release commit |
| X5 | Every **number and capability claim** in `README.md`, `PKG-README.md`, `ROADMAP.md`, `docs/EVIDENCE.md`, `docs/LIMITATIONS.md` traces to a stored run or a file; the claims the review marked false are corrected (F16) | the R6 checklist below, ticked by the owner |
| X6 | No finding ranked **high** in [11](11-full-review.md) is open, unless it is explicitly deferred with a reason in the CHANGELOG | review of 11 against the tracker |
| X7 | P1's head-to-head is recorded, **whatever it shows**, and its summary table is what the README quotes | `run-…-p1-head-to-head.md` |
| X8 | The breaking-changes ledger (R2) is complete and `docs/UPGRADING.md` carries its migration notes | R2 table ticked |
| X9 | `make security` clean on the release commit (release time only) | scan output in the release run log |

## R2 — Breaking-changes ledger

Everything in 0.1.3 that makes a user's **existing** artifacts, custom skills, overlays or
habits stop matching. Each row becomes a `docs/UPGRADING.md` migration note, and, where
the linter can detect the old shape, an L1 hint ("0.1.2 shape — rename X").

| Change | Item | Who is affected | Migration |
|---|---|---|---|
| Milestones `M-n` → `MS-n`; `M-n` now means metrics only | F5 | Roadmaps, status reports, any artifact citing `M1…` | Rename `M-n` milestone IDs to `MS-n`; L1 flags `M-n` used in a milestone table |
| New registered prefixes (`G EC Q FM A I ASK TH QT SQ`), hyphenated IDs only (`R-1`, not `R1`) | F5 | All artifacts; custom skills | Rename; L1 flags unhyphenated and unregistered prefixes |
| "Minted in one artifact, referenced downstream" (DEP-n from the roadmap, R-n from the RAID; standups no longer mint R-n) | F5 | Stories, RAID, standup logs | Replace locally minted DEP/R IDs with the upstream IDs |
| One **primary** import target per artifact | F6 | Every schema with 2–3 targets; users who pasted one artifact into two systems | Paste the primary; secondary pastes use the named section only |
| Design T-table gains `Serves` + `Owner`; new design sections (external deps, alternatives, security & privacy, open questions) | F8, E3 | Designs, ops-health and retro remediation tickets | Add the columns; `[CONFIRM]` where unknown |
| Roadmap Milestones gain an ID and owning-team column; DEP gains `Blocks` + `Status`; risks gain Owner / Likelihood / Impact | F8 | Roadmaps | Add the columns |
| Test plan gains `Serves`; fixed layer names | F8 | Test plans | Add the column; rename layers |
| Sprint plan: `Sprint [CONFIRM: number]`, `Total committed` row, `Uncommitted capacity` line | F8 | Sprint plans | Add the rows |
| `scope-cut-and-tradeoffs` rebinds to `decision-record.md` with an options table | F8 | Scope-cut artifacts | New shape; old artifacts stay valid as history |
| RAID log, program status, PR description get **real schemas** | K1 (pulled in) | Those three artifacts | New column sets; L1 reports the differences |
| `## Handoff` section and the provenance footer in every schema; schema version stamp | K8, L15, L11 | All artifacts | New closing sections; the linter treats older-stamp artifacts as older, not failing (L11) |
| Two-artifact skills split into runs (discovery, survey); review skill scoped to one PR | F7 | Users of those skills; `usage/prompts-pmt.md` §4–5 | Run twice; pick the run up front |
| The session load gains the bound schema (step 5) | F1 | Anyone who pasted four files by hand; custom harnesses reading `LOAD_ORDER` | Paste five files, or use the regenerated bundle / `prompt` |
| Frontmatter: kit keys move under `metadata:` (if D21-a) | F9 | Custom skills; any tool reading `role`/`status` top-level | Move the keys; `check-frontmatter.py` explains the error |
| Eight roles instead of four: new RACI columns in every role file; `--role` accepts `uxd sre sec dat`; postmortem/runbook/threat-model owned by the new roles | D23, NR1–NR8 | Teams with custom roles or RACI overlays; scripts that assume four roles | Re-mirror custom role files from the new `shared/raci.md`; see [13](13-new-roles.md) |
| `--skill` validation rejects path-like names | E10 | Scripts passing odd skill strings | Use the folder name (`sdlc-squad list`) |
| One `my-org.md` rule ("in place of the template"); `--org` flag | F15, U2 | Users who edited the shipped glossary or appended theirs | Move edits to `my-org.md` outside the kit; pass `--org` |
| Output rules live only in `shared/system-conventions.md` | F13 | Contributors citing `CONVENTIONS.md` §Markdown contracts | Cite the new home |
| Retro RACI: PMT C → I | F12 | Teams that consulted PMT on retros by the kit's rule | None required; informational |
| Wheel contents change (plans and/or field test removed, if D15-a) | E8, D15 | Pip users who read plans from site-packages | Read them on GitHub |

**Not changing (stated so nobody assumes otherwise):** skill folder names (including
`design-and-code-reviews`, despite the verb-first naming rule), the four roles, and the
charter's refusals.

## R3 — Quality protocol for the fix pass

The review's root cause was **unchecked model output**: fixtures that fail their own
Checks, arithmetic no one recomputed, and logs that assert passes. 0.1.3's own changes
follow these rules so the fix pass does not repeat that:

1. **Separate author and checker.** Every edited skill, schema, fixture or run log is
   checked by a different session (or person) from the one that wrote it. The checker gets
   the file and the rule, not the author's summary.
2. **Arithmetic by script.** Every number in a fixture or worked example is recomputed by
   a script (L9/L14), never by eye. A number with no script behind it is `[CONFIRM]` or
   comes out.
3. **Lint before done.** A change counts as done only when L1/L3/L5 are green on it. Until
   L1 exists (Phase 1b runs before Phase 3), the checker applies the L1 rule list by hand
   and records that in the run log.
4. **Evidence is stored, not asserted.** No "Checks n/n" without the emitted artifact
   saved beside it (F3).
5. **Owner spot-check.** The owner hand-checks a sample: at least **one skill per role**
   plus every fixture with arithmetic, before X2 counts. `[CONFIRM: owner sets the sample
   size]`
6. **Same-change rule.** A schema change re-runs its skills and regenerates the bundles in
   the same change. This is the rule 0.1.2 missed (E1).
7. **Findings about the fix pass go in the log.** If a checker finds the author was wrong,
   the log says so. This is the kit's "the notes win" rule applied to itself.

## R4 — Contingencies (decided before the results arrive)

| If | Then |
|---|---|
| A skill fails its paste-mode re-run (X2) on **one** model | Record the failure in `docs/MODELS.md` (evidence-gated table); fix the skill text if the failure is the skill's fault; re-run once. If still failing, that model is listed as "not certified" for that skill. The skill keeps `built` if it passes on the other model |
| A skill fails on **both** models | Set it to `in-progress` (charter rule 6), say so in the README skills table, and ship 0.1.3 without claiming it. Do not hold the release for one skill |
| P1 shows the kit **worse** than a bare model on a metric | Publish it. The README quotes the table as-is with one line on what the kit does about it. Do not re-run until it looks better |
| F1 (schema in the load) pushes a bundle past a model's context | Apply the long-load recipe (`docs/TROUBLESHOOTING.md` §4) and the P8 lite bundle; record the limit per model |
| The rebuild (F4) reveals a schema is wrong, not the fixture | Fix the schema in the same change (R3.6) and add it to the R2 ledger |
| Scope keeps growing past the checkpoints | Anything not started by checkpoint CP3 moves to 0.2.0 with a CHANGELOG line, without asking a second time. The owner can override |
| A pulled-in item (K1/K3/K8/K2/U2/U4) is not done by CP3 | Same rule: it moves back to 0.2.0 |

## R5 — Commit plan

Rules from the owner's standing instructions (`~/AGENTS.md`):

- **All 0.1.3 work happens on the branch `vfeat-0.1.3`** (owner request, 2026-11-28; it
  overrides the standing "no branches" rule for this release). It merges to `main` when
  the owner decides. No other branches.
- **Commit and push only when the owner says so.** Nothing in this plan commits on its own.
  Owner direction (2026-11-28): commit each finished step **locally**; push `vfeat-0.1.3`
  **once, before the release steps**, when the owner says so — not step by step.
- **One commit per tracker step**, or per phase where steps are trivial, with the step's
  CHANGELOG entry **in the same commit** (`AGENTS.md`, repo).
- Commit messages name the plan item: `fix(F2): correct sprint-capacity arithmetic to 43.0`.
- Each commit leaves `make gate` green, or the message says which gate is expected red and
  why (only during Phase 1b, before the new checks exist).
- **No secrets, no `output/`, no `my-files/`** in any commit (repo `AGENTS.md` §Never).
- Release-time steps (security scan, build, PyPI, tag, GitHub release) run only at the end,
  **from `main` after the merge**, each one explicitly approved by the owner.

## R6 — Public corrections

The released 0.1.2 and the current README carry claims the review found false. 0.1.3 corrects
them **visibly**, because honesty is the pitch:

- **CHANGELOG `### Fixed`** (F19) names each correction:
  - the retracted Confluence styling claim, still on PyPI 0.1.2
  - the wrong 39.0 capacity total and the run that passed it
  - "no schema, skill, or CLI behaviour changed" in 0.1.2's UPGRADING
  - "nothing leaves your machine", "deterministic", "a fully local model works"
  - 13 → 14 defects
  - the field-test leakage disclosure
- **The GitHub release notes** for v0.1.3 carry a "Corrections" section with the same
  list. `[CONFIRM: owner approves the wording]`
- **The launch article** (P6) mentions the review and its corrections. They are the
  strongest evidence that the kit checks itself.
- **README / EVIDENCE / LIMITATIONS** carry the corrected statements, per X5.

## R7 — Success signals after release

Charter: no telemetry. These are signals the owner can observe without the kit collecting
anything. Targets are the owner's call.

| Signal | Source | Target |
|---|---|---|
| Downloads | public PyPI download statistics (third-party, aggregate) | `[CONFIRM: owner]` |
| Field reports | field-feedback issues filed by users | `[CONFIRM: owner]` |
| Pilot outcome | P5's recorded pilot | 1 pilot recorded |
| Head-to-head result | P1 | Recorded and quoted, whatever it shows |
| Native installs (if U1 ships) | the registry's own public counts, if published | `[CONFIRM: owner]` |

## Related

- [10](10-implementation-plan.md): checkpoints CP1–CP4 and the step tracker
- [07](07-scope-and-release.md): the fence and the release mechanics (S3)
- [11](11-full-review.md): the findings X5/X6 check against
