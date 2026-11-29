# 01 — Evidence repair: make `built` true again

> **Status (2026-11-28):** planned, not started. Master table: [`README`](README.md).

The theme is that the kit sells trust, so its own records must not contradict each other.
The 0.1.2 release amended three schemas and added two (`f66e6bd`) but changed **no
fixtures** and re-ran **no skills**. `tests/results/run-2026-11-25-v0.1.2.md` records the
gate and the packaging, not skill runs. Under contract point 6 of `WHAT-THIS-IS.md`, the
affected skills' `built` status currently rests on runs made against older schemas.
Grounded at `main` @ `a52e3f7`.

## E1 — Realign every fixture to its current schema

> **Superseded in scope by [11](11-full-review.md) F4:** the full review found all 20 fixtures
> need rebuilding, not four. The table below stays as the first evidence; F4 is the work item.

Fixtures that contradict their schema today (found 2026-11-28):

| Fixture | Bound schema | Contradiction |
|---|---|---|
| `tests/pmt/draft-prd/fixture.md:44-45` | `confluence-prd-or-rfc.md` §Rollout & metrics | The expected Rollout carries only a **p95 latency guardrail**. That is an engineering metric, which the schema (R-2) now places in the design. No **product** metric and no roadmap reference |
| `tests/pmt/slice-mvp-and-stories/fixture.md:17` | `jira-epic-and-stories.md:26` | Stories header is `ID · Summary · Type · Size · Dependencies`. The schema is `ID · Summary · Type · Priority · Size · Dependencies · Serves` (missing **Priority** and **Serves**) |
| `tests/tpm/program-roadmap-and-deps/fixture.md:17-19` | `program-roadmap.md:17` | Dependency rows have **4 cells and no header row**. The schema's DEP table is `ID · Depends on · Owning team · Needed by · Slack · Notes` |
| `tests/sde/technical-design-and-breakdown/fixture.md` | `technical-design-doc.md` | No `REQ-n`/`US-n` traceability on the `T-n` rows (the rule exists; see E3 for the missing column) |

- **Work:** fix the four above, then **audit all 20 fixtures** against their bound schema.
  L5's fixture↔schema check does this mechanically once it exists. Until then, do it by hand
  and list every difference in the E2 run log.
- **Acceptance:** every fixture's expected tables match the bound schema's headers exactly.
  The audit list is in the run log, including the fixtures that were already clean.

## E2 — Re-run the affected skills and record the run

- **Work:** re-run at least `pmt/draft-prd`, `pmt/slice-mvp-and-stories`,
  `tpm/program-roadmap-and-deps` and `sde/technical-design-and-breakdown` against the
  realigned fixtures. Record them in `tests/results/run-YYYY-MM-DD-v0.1.3.md` in the
  existing format: input, read-back against Checks, defects found and fixed.
- **Record the model** used (`docs/MODELS.md` provenance).
- **Acceptance:** each re-run skill passes its updated Checks. Any failure is recorded as a
  defect. It is not smoothed over.

## E3 — Design schema: add the `Serves` column (defect fix, D9)

`technical-design-doc.md` §Rules requires "every sub-task names the story (`US-n`) or
requirement (`REQ-n`) it serves". The sub-task table has no column for it
(`ID · Task · Scope · DoD · Depends on`). The stories schema got a `Serves` column in 0.1.2;
the design schema did not. That gap is why R-4 (no REQ→US→T traceability, found in 4/4
field-test runs) can still recur.

- **Work:** add `Serves` to the T-table. Update `skills/sde/technical-design-and-breakdown/SKILL.md`
  step 9, the fixture (E1), the bundles, and the CHANGELOG in the same change.
- **Acceptance:** schema, skill, fixture and bundle agree; E2 re-run passes; L3 can follow
  `REQ → US → T`.

## E4 — `decision-record.md`: bind it or label it (D9)

The schema shipped in 0.1.2 says "Bound by: any role that makes a decision", but **no
`SKILL.md` binds it**. That makes it the only orphan schema.

- **Option A (0.1.3):** add a header line saying it is *unbound: use it manually or from
  any role's session*, and add an L5 rule that an unbound schema must say so.
- **Option B (0.2.0):** K3, a real ADR skill with a fixture and a run.
- **Acceptance:** no schema claims a binding that does not exist.

## E5 — Correct stale self-reports

| File | Stale statement | Reality |
|---|---|---|
| `field-test/FINDINGS.md:3` | "draft findings … **No fixes applied**" | The 11 gaps were folded into 0.1.2 (`f66e6bd`) |
| `field-test/FINDINGS.md` §7.5 A-5 | "The real-paste half of X2 never ran" | `tests/results/run-2026-11-25-x2-real-paste.md` exists |
| `field-test/FINDINGS.md` §7.3 | "The SDM artifact is contentless in **all four** runs" | `01-kubernetes/artifacts/sdm-sprint-plan.md:21` has a **synthetic team** section that exercises the hop |
| per-repo `findings.md` | "✅ full" verdicts that §7.2 corrected (A-4) | §7.2 corrections never propagated |

- **Work:** add a dated **Resolution** banner and a Resolution column, and keep the original
  text. The history stays readable; it is not rewritten.
- **Acceptance:** no statement in `field-test/` contradicts the shipped repo state.

## E6 — README accuracy

- The `## Status` block cites only `run-2026-11-22-v0.1.0.md` as "its recorded run", and
  the layout tree's `results/` line omits `run-2026-11-25-v0.1.2.md`.
- The status block reads like a changelog. Cut it to three lines (current version, what it
  is, the latest recorded run) and link the CHANGELOG. This pairs with U5.
- **Acceptance:** every run file is listed or the list is replaced by a link to
  `tests/results/`.

## E7 — One source for the load order

The four-file load order is written in four places: `sdlc_squad/__init__.py` (`LOAD_ORDER`),
`sdlc_squad/cli.py` (`load_order_paths`), `scripts/build-bundles.sh`, and `AGENTS.md` step 3.
The ID prefixes are duplicated between `CONVENTIONS.md` and `shared/system-conventions.md`.

- **Work:** `cli.load_order_paths` derives from `LOAD_ORDER`. Add a test that asserts
  `build-bundles.sh` and `AGENTS.md` name the same four files in the same order. Make
  `CONVENTIONS.md` point at `system-conventions.md` for the prefixes, or the reverse
  (one owns, one references).
- **Acceptance:** changing the order in one place without the others fails `make test`.

## E8 — Packaging & CI hygiene (D15)

- `pyproject.toml` package-data includes `kit/**/*.sql`, but there are no SQL files. Remove it.
- The wheel ships `docs/0.1.1-plans/`, `docs/0.1.2-plans/` (≈1.5k lines of internal planning)
  and `field-test/`, because `make sync` copies all of `docs` and `field-test`. D15 decides
  whether plans ship.
- CI runs `python-version: "3.x"` only, while `requires-python = ">=3.9"`. Add a matrix
  `["3.9", "3.x"]`.
- D6 follow-up from 0.1.2: SHA-pin `actions/checkout`, `setup-python`, `upload-artifact`.
- **Acceptance:** `make check` still passes; the wheel's contents list matches D15; CI is
  green on both Pythons.

## E9 — Write the version fence into `CONVENTIONS.md`

The 0.1.2 plan cites `CONVENTIONS.md` for "a patch is docs-only; schemas/skills/CLI are a
minor", but the file contains no such rule.

- **Work:** add a short `## Versioning` section stating the D8 outcome: what a patch may
  touch, what makes a minor, and how a fence exception is recorded.
- **Acceptance:** the plans cite a rule that exists.

## E10 — CLI `--skill` input validation

`sdlc-squad prompt --skill` accepts any string and joins it into a path, so `../`
segments resolve outside `skills/<role>/`. The risk is low (local read, the user's own
machine), but it is a correctness defect in a tool whose pitch is precision.

- **Work:** accept only a name that matches an existing folder under `skills/<role>/`. On a
  miss, print the valid names (this also gives U2's `list` for free).
- **Acceptance:** new tests in `tests/cli/test_prompt.py` for `../x`, `a/b`, and an unknown
  name. All fail cleanly with exit 2.

## E11 — Mark the open field-test remainders honestly

The 0.1.2 tracker ticks **A-6** ("Handoff Blocks added to 01; fresh-session re-run is a
recorded method caveat"). The fresh-session re-run itself was **not** done. FINDINGS §4
**A1 (design-led mode)** was never classified.

- **Work:** in this plan, A-6's remainder becomes **P2** and A1 becomes **K2**. Add a
  cross-reference line to the 0.1.2 tracker pointing here.
- **Acceptance:** every FINDINGS §4/§7.5 item is either done with evidence or points at a
  0.1.3/0.2.0 item.

## Related

- [09](09-review-findings.md): the review findings these items close
- [02](02-enforcement.md) L5: the gate checks that keep E1/E4 from recurring
