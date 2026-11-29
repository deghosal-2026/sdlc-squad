# 02 — Enforcement: lint, trace, ledger, gates

> **Status (2026-11-28):** planned, not started. Master table: [`README`](README.md).

`docs/LIMITATIONS.md` states the kit's largest limit plainly: "Enforcement is a prompt
convention, not a program … A deterministic linter is future work." This file schedules
that program.

The landscape ([08](08-landscape-delta.md)) shows the pattern is now standard:
- OpenSpec ships `validate --strict`.
- Spec Kit ships a read-only cross-artifact `/analyze` gate.
- Task Master ships `validate-dependencies`.
- promptfoo separates *deterministic* assertions (fast, free, stable) from model-graded ones.

The kit's version stays **offline and deterministic**: Python standard library only, no
model calls, local files in, findings out.

## L1 — `scripts/lint-artifact.py`: the schema-aware artifact linter

```
python3 scripts/lint-artifact.py ARTIFACT.md [--schema NAME] [--strict]
→ ARTIFACT.md:LINE: RULE-ID message      (exit 0 clean · 1 findings · 2 usage)
```

- **Schema detection:** `--schema`, or infer from the title pattern and the Import target
  block. If ambiguous, exit 2 with the candidates. Never guess silently.
- **Universal rules** (all artifacts; source: `CONVENTIONS.md`, `shared/system-conventions.md`):

| Rule | Check |
|---|---|
| U-IMPORT | Ends with an `## Import target` block |
| U-TABLE | Every table has a header and an alignment row; no HTML; no emoji in table cells |
| U-DATE | Every date-shaped token is ISO `YYYY-MM-DD` |
| U-ID | IDs use the canonical prefixes, numbered without gaps or duplicates within the artifact |
| U-OWNER | Owner cells hold a name or `[CONFIRM: …]`, not a bare role title (`PM`, `TPM`, `the SDE`) |
| U-CONFIRM | Count `[CONFIRM]`s and report them. **Zero** markers raise a *warning* (not an error), because clean can be right when the user supplied everything (0.1.2 V8) |

- **Schema rules** (one rule table per schema, each row citing the schema line it enforces):

| Schema | Rule examples (from the field-test findings) |
|---|---|
| `confluence-prd-or-rfc` | sections present in order · journey *User action* cell ≠ `—` (T-4) · Edge cases section present · no release dates asserted in Rollout (R-1) |
| `jira-epic-and-stories` | stories table contains no `Epic` type (T-5) · every table row has a story block (C-1/C-2) · `Serves` non-empty or `[CONFIRM]` · no `DEP-n` minted here (R-3) |
| `technical-design-doc` | Affected-modules rows carry a path or `[CONFIRM]` (T-1) · FM *Detection* ≠ `—` (T-3) · T-rows have DoD and `Serves` (E3) |
| `program-roadmap` | Milestones and DEP tables present with schema columns · DEP-n owned here |
| `sprint-plan-and-capacity` | capacity rows show their arithmetic inputs or `[CONFIRM]` |
| `test-plan-and-cases` | every layer present or an explicit "none, because …" |
| `decision-record` | Context / Decision / Consequences present |

- **Non-goals:** the linter does not judge *quality* or *truth*. It cannot know whether a
  quoted path exists in the user's repo. It checks shape and discipline, and says so in its
  `--help` and in `REVIEWING-OUTPUT.md`.
- **Acceptance:**
  - passes on every realigned fixture's expected artifact (E1)
  - fails on a seeded break per rule
  - flags the known field-test defects T-1, T-3, T-4, T-5, C-1, C-2 on the **pre-fix**
    field-test artifacts (L6)
  - tests live in `tests/lint/`

## L2 — Linter-vs-schema drift test

The rule tables in L1 duplicate schema facts, such as column headers and section order.
That is a second source of truth, which `AGENTS.md` forbids, unless it is tested.

- **Work:** a test parses each `shared/output-schemas/*.md` canonical block (headings and
  table headers) and asserts the linter's expectations match.
- **Alternative (0.2.0, D10):** a machine-readable rules block inside each schema. This is a
  schema-format change.
- **Acceptance:** editing a schema header without the linter fails `make test`.

## L3 — `scripts/trace.py`: cross-artifact consistency

```
python3 scripts/trace.py DIR/      # a folder of one feature's artifacts
```

- Every `US-n` *Serves* resolves to a `REQ-n` in the PRD. Every `T-n` serves a `US-n` or
  `REQ-n`.
- Report **orphans**: REQs with no story, stories with no task.
- `DEP-n` IDs are minted only in the roadmap. Downstream references resolve to them (R-3).
- Report dependency **cycles** across `T-n` / `DEP-n` "depends on" cells.
- **Ready set (K9, from Task Master's `next`):** list the `T-n` whose dependencies are all
  marked done. Use only the user's own status cells, with no estimates and no ordering by
  invented priority.
- **Acceptance:** passes on `usage/FEATURE-RELAY.md`'s chain (once its artifacts are on
  disk as files). Catches the 01-kubernetes DEP collision (R-3) and the missing traceability
  (R-4) on the pre-fix field-test artifacts.

## L4 — `[CONFIRM]` ledger

```
python3 scripts/confirm-ledger.py FILE_OR_DIR... [--format md]
```

- Output is a Markdown table (Artifact · Line · Marker text · Section) sorted blocking-first,
  where blocking means the marker sits in an owner, date or dependency cell.
- This is the **mechanical input to the Handoff Block's "Carried open" line**
  (`usage/RELAY.md`), and a ready agenda for the meeting that resolves them.
- **Acceptance:** on the 01-kubernetes artifacts, the ledger reproduces every marker
  (count matches `grep -c`).

## L5 — Gate checks (extend `make gate`)

| Check | Rule it enforces | Would have caught |
|---|---|---|
| evidence | every `status: built` skill has `tests/<role>/<skill>/fixture.md` **and** is named in a `tests/results/` run (charter rule 6) | — (guards future skills) |
| fixture↔schema | each fixture's expected-artifact table headers equal the bound schema's | E1's three stale fixtures |
| binding | each `SKILL.md` *Output binding* path exists; each schema is bound by ≥1 skill **or** declares itself unbound | E4 orphan |
| RACI mirror | each role file's `## Decision rights (RACI)` column equals its column in `shared/raci.md` | the mirror rule, today checked by hand |
| load order | E7's agreement test | four-copy drift |

- **Acceptance:** each check passes on the repaired tree and fails on a seeded break
  (same pattern as 0.1.2's `tests/docs/test_doc_checks.py`).

## L6 — Dogfood in CI

- Lint every fixture's expected artifact in `make gate`.
- Keep the **pre-fix field-test artifacts** as a frozen *known-defects corpus* (git history
  or a `tests/lint/corpus/` copy, per D15) with an expected-findings file. The linter must
  keep finding exactly those. That makes it a regression suite for the linter itself.
- **Acceptance:** CI fails if the linter stops catching a recorded field-test defect.

## L7 — User-side pre-commit recipe (docs)

Kiro's hooks run linters on save. The kit stays inert, but a user who keeps artifacts in a
repo can wire L1 as their own `pre-commit` hook.

- **Work:** a short section in `docs/REVIEWING-OUTPUT.md` with a copy-paste hook. The kit
  installs nothing.

## L8 — Model regression harness (0.2.0 forward-pointer; was 0.1.2 V6)

A golden set (the fixtures plus field-test inputs) is run by the **user** against their
model, scored by L1/L3 as deterministic assertions, and reported as a pass rate per model.
Optional: export the fixtures' Checks as promptfoo deterministic assertions for users who
already run promptfoo. The kit itself never calls a model. Depends on P1 to fix the rubric.

## L9 — Deterministic calculators: the model quotes, the script computes

The charter promises "capacity math is arithmetic on numbers you provide, and the
assumptions are shown". Today a *model* does that arithmetic. Models are unreliable at
arithmetic, and that is where invented numbers slip in.

| Script | Input (the user's own data) | Output |
|---|---|---|
| `scripts/calc-capacity.py` | roster table: engineer, sprint days, PTO days, ceremony hrs, on-call share, support hrs (the `sprint-plan-and-capacity.md` inputs) | net focus capacity per engineer + team total, every step shown as a table |
| `scripts/calc-rice.py` | ask table: reach, impact, confidence, effort, each user-supplied or `[CONFIRM]` | RICE score per ask; any row with a `[CONFIRM]` input scores `[CONFIRM]`, never a number |
| `scripts/calc-dates.py` | sprint start, length, holiday list (from `my-org.md`) | sprint boundaries and business-day counts; flags any artifact date that falls outside them |

- **0.1.3:** the scripts plus a "run the calculator, paste its table" note in the affected
  skills' worked examples (docs). **Capacity first.**
- **0.2.0:** the skills' steps say *quote the calculator's table* (a skill step change).
- **Acceptance:** each script reproduces the arithmetic in its skill's fixture; a
  `[CONFIRM]` input never yields a number (seeded test).

## L10 — Input scrubber: `scripts/scrub.py`

`docs/EXPORTS.md` describes redaction and `SECURITY.md` says embedded instructions are
flagged. Nothing runs either check. Run the scrubber **before** pasting:

```
python3 scripts/scrub.py INPUT.md [--deny my-org.md]    # read-only; prints findings
```

- **PII / secrets:** emails, phone numbers, IP addresses, hostnames and internal domains,
  token-shaped strings, plus a user-kept **deny-list** of customer and person names held in
  a `my-org.md` slot (never shipped with values).
- **Prompt-injection shapes:** instruction-like text inside pasted material ("ignore
  previous", "you are now", "system:", hidden or zero-width characters). It **flags** them
  and never rewrites them.
- **Never modifies the file.** `--redacted OUT.md` writes a masked copy only on request.
- **Acceptance:** catches every seeded item in a test corpus. Zero findings on the
  fixtures, which are synthetic by rule. `docs/EXPORTS.md` and `REVIEWING-OUTPUT.md`
  §PII link it.

## L11 — Schema version stamp on every artifact (D17)

Make drift detectable for users the way E1 had to find it by hand for the kit:

```
> Status: Draft · … · Schema: technical-design-doc@0.1.3 · Kit: 0.1.3
```

- The linter applies the rule set for the stamped schema version. An artifact from an
  older schema gets an *"older schema — these rules changed"* note, not false errors.
- Every schema carries a `Version:` line; a schema change bumps it (L5 checks that a changed
  schema bumped its version).
- **Class:** a header-line change to all 7 schemas plus the skills' read-back. This is
  schema-shape work, so D17 decides 0.1.3 vs 0.2.0.
- **Acceptance:** the linter reads the stamp; a seeded old-version artifact is reported as
  older, not as failing.

## L12 — Staleness check (extends L3)

`trace.py --stale` compares upstream and downstream artifacts in a feature folder:

- An upstream "Last updated" newer than a downstream artifact built from it (PRD newer
  than the sprint plan, design newer than the test plan).
- A downstream reference to an ID the upstream no longer has, or whose row changed (by
  content hash of the row).
- An L11 stamp older than the current schema.
- **Acceptance:** seeded corpus with one edited REQ and one removed REQ; both reported
  with the downstream artifacts they affect. This is the mechanical half of
  `LIMITATIONS.md` §"Static artifacts drift"; K6 is the model half.

## L13 — Diagrams from the IDs (extends L3)

`trace.py --mermaid` emits Mermaid for:
- the `REQ → US → T` chain
- the `DEP-n` dependency graph
- the critical path (longest dependency chain, by count of links, no durations invented)

- GitHub renders Mermaid natively. Confluence rendering depends on the instance:
  `[CONFIRM: per instance]`, recorded in the destinations ledger.
- **Acceptance:** the diagram for the FEATURE-RELAY chain renders on GitHub (one
  real-paste observation recorded).

## L14 — Throughput from the team's own history (extends L9)

`scripts/calc-throughput.py` reads the last N sprints' **committed vs done** (the user's
own export, pasted or saved locally) and reports the team's actual throughput:
- per sprint
- median and range
- the carry-over rate

It never forecasts beyond showing that history. The sprint-planning skill can then cite a
**sourced** throughput instead of `[CONFIRM: velocity]`. That stays charter-safe because
the numbers are the team's, not a benchmark.

- **Rules:**
  - fewer than 3 sprints of history → it prints the data and says "too little history to
    summarise"
  - mixed scales (points vs days) → it refuses
- **Acceptance:** reproduces a hand-computed median on a seeded history; refuses a
  mixed-scale input (tests in `tests/calc/`).

## L15 — Provenance footer on every artifact (pairs with L11)

Pulls in the 0.1.1 forward-pointer. Every artifact ends, *after* its Import target and
Handoff, with one line:

```
<!-- sdlc-squad 0.1.3 · skill: sdm/sprint-planning-and-capacity · schema: sprint-plan-and-capacity@0.1.3 · model: [CONFIRM: model] · YYYY-MM-DD -->
```

- It is an HTML comment so it stays invisible when pasted. `[CONFIRM: verify each
  destination drops or hides HTML comments on paste]`. If any destination renders it, fall
  back to a plain last line the user deletes before pasting.
- L1 checks the footer is present and matches the L11 stamp. L12 uses it for staleness.
- **Class:** a closing line added to every schema plus a read-back item, done in the same
  change as F8/L11.

## Related

- [`../LIMITATIONS.md`](../LIMITATIONS.md): the limit this file retires (update it when L1 ships)
- [`../REVIEWING-OUTPUT.md`](../REVIEWING-OUTPUT.md): the human checklist L1 automates part of
- [06](06-open-decisions.md) D10: script now vs CLI subcommand
