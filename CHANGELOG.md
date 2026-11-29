# CHANGELOG.md

All notable changes to sdlc-squad are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/); releases are tagged, starting at
v0.1.0.

## [Unreleased]

### Removed

- The social-preview card (`docs/assets/social-preview.png` and `.svg`), its image in the README
  and its line in the README layout tree.

## [0.1.3] — 2026-11-29

Built on branch `vfeat-0.1.3`. Plan: [`docs/0.1.3-plans/`](docs/0.1.3-plans/README.md).
Migration notes: [`docs/UPGRADING.md`](docs/UPGRADING.md).

**Exit criteria changed (owner, 2026-11-29).** X7 (the head-to-head benchmark) moves to the next
release with P1; 0.1.3 makes no head-to-head claim. X2 asked for all 30 skills on two models; it
was met as 29 on `claude-opus-5-5` (round 2) and 30 on Claude Haiku, at different kit versions.
A full run on a second model at one version moves to the next release. X3 is met as lint-clean
artifacts; chains are checked by the fixture-chain trace test, since the Haiku run's artifacts
were separate runs, not one chain. Two template fixes made the last two lint findings pass: the
metrics `Tier` header, and a response table in the survey read-back.

### Changed

- Doc audit fixes: MODELS lists the field-test runs and current bundle sizes; LIMITATIONS schema
  sentence and heading; EVIDENCE leads with the field test; copilot instructions say all 30 built;
  USER-GUIDE "four files when no schema"; CLI script tables both marked clone-only, duplicate removed.
- Docs point to the final field tests (Sonnet and Haiku) as the evidence behind `built`: LIMITATIONS,
  EVIDENCE, EXAMPLES, README results tree; EXTENDING states the `Proposed:` rule for skill authors.
- **All 30 skills pass on Claude Haiku** (`tests/results/run-2026-11-29-v0.1.3-field-haiku.md`):
  25 of 30 on the first pass, 30 after five rule fixes (deploy gating, experiment formula, scope-cut
  arithmetic and ranking, postmortem factor evidence, program status tables every item).
- **One-paste first run:** `sdlc-squad prompt … --example` appends the skill's sample request to the
  load (its `[PASTE: …]` line removed). After `prompt`, the CLI prints a next-step line on stderr
  (not copied with the load). README, USER-GUIDE quickstart, PKG-README, START-HERE and CLI.md use it.
- **Where to start:** a "Start here" block at the top of the README (new user → Quick start and
  USER-GUIDE; known task → START-HERE; one run end to end → WALKTHROUGH). README status leads with
  "review every artifact" and the Sonnet/Haiku result, not the Haiku score alone. `Proposed:` is
  explained in the README terms, PKG-README (the PyPI page) and REVIEWING-OUTPUT §1b;
  PKG-README and START-HERE mention `sdlc-squad example`.
- **`make check-sync` in the gate:** fails when the local `sdlc_squad/kit/` copy is older than the
  sources, so a pip install of the checkout (or a build) cannot ship a stale kit. Found by a
  newcomer test: the installed kit still said 24 built. Doc fixes from the same test: kit-path
  sentence, first-run org questions, RACI letters and RAID spelled out, plans link marked GitHub-only.
- **Usable on first try:** `sdlc-squad example --role R --skill S` prints any skill's sample input
  (works for all 30); the quickstart uses it. `python -m sdlc_squad` runs the CLI. The CLI reports
  file and encoding errors as `sdlc-squad: …` with exit 2, not a traceback.
- **RACI explained:** "Who decides what" in the README and USER-GUIDE.
- **Charter:** a skill may propose a missing design choice, labelled `Proposed:`; `[CONFIRM]` is for
  facts.
- **Code review fixes:** the linter reads the bound schema's headers; `check-links`,
  `check-frontmatter` and `check-kit` fail on an empty or wrong root; check-kit's evidence match
  has a leading boundary; calculators refuse NaN, Infinity and huge values; `calc-dates` bad
  `--holidays` exits 2; unknown `--skill` and a missing Expected artifact exit 2; `make build`
  clears `build/` and excludes `.DS_Store`; bundle build ignores `.DS_Store`.
- **All 30 skills built** (owner, 2026-11-29): `uxd/design-flows-and-specs`, `uxd/plan-usability-test`,
  `sre/write-runbook-and-handoff`, `sec/privacy-review`, `dat/design-experiment-and-readback`,
  `sde/record-decision` promoted, and role `uxd`, on the final field test
  (`tests/results/run-2026-11-29-v0.1.3-field-final.md`): every skill works as claimed on one judged
  run. Further rule fixes from it: instrumentation uses component metrics for system measures;
  design labels proposed behaviour; metrics engineering guardrails are labelled or "none
  supplied"; usability test proposes the decision and method; scope cut states no unsupplied
  timing and keeps its rank order.
- **Expanded field test** (`tests/results/run-2026-11-29-v0.1.3-field-expanded.md`): Kubernetes
  (15 skills, chained), Grafana (4), and 13 synthetic cases with planted traps for the skills
  with no field data. Fixes from it: "Propose, don't blank" and "Ask once" rules; technical
  design proposes without pasted code; roadmap, deploy-plan, decision-record, instrumentation,
  metrics, privacy, prioritize-asks, survey and SLO skill fixes (see the run record).
- **Secret scanner** (`sdlc_squad/scrub.py`): catches env-style names (`DB_PASSWORD`,
  `AWS_SECRET_ACCESS_KEY`, `GITHUB_TOKEN`), short and quoted passwords, `sk-`/`sk-ant-`/`sk-proj-`,
  Stripe, npm, GitLab and Bearer tokens, credentials in URLs, and PGP private keys; placeholders
  are not flagged. Before this, `pack` passed them through.
- Newcomer doc fixes: README terms and install step, linter needs a clone (with sample output),
  walkthrough artifact labelled a reference answer, `init` in USER-GUIDE, canonical-story links
  point to GitHub.
- **Pre-release review** (four independent reviews, findings checked against the files):
  `## Handoff` added to the PR-plan, program-status and RAID fixtures and to `sde/record-decision`;
  reply-shape rules read "first non-blank line" (a PR description has no H1); `draft-prd` step 8
  (an exception-only need is an `EC-n`), sprint-planning step 4 ("next in backlog" is not a
  candidate), UXD flows step 3 (an `EC-n` with its own trigger is its own flow); fixture
  corrections (met milestone reads "no change; met", an alternative and a test claim not in the
  input removed, metrics input names the adoption metric). USER-GUIDE, FEATURE-RELAY,
  WALKTHROUGH, MODELS, LIMITATIONS, EVIDENCE, README, SECURITY, CONTRIBUTING and
  `tests/README.md` corrected to the tree.
- Owner spot-check of eight full-run artifacts recorded ("these look good").
- **Rules from the full run** (`tests/results/run-2026-11-29-v0.1.3-fix2-haiku.md`): three honesty
  rules in `shared/system-conventions.md` ("not supplied" is not "absent"; cite only IDs in the
  input; no skeleton text in the reply); runbook steps with data effects name their condition;
  release readiness states every date constraint; SLOs keep every named indicator; Handoff
  placeholders in `raid-log`, `pr-description`, `program-status` and two skills match the others.
  Six of seven reruns on Haiku changed as intended; the seventh was not a failure (L-45).
- **Full run recorded** (all 30 skills, Claude Haiku): 470 of 552 checks, 2 of 30 skills in full;
  `tests/results/run-2026-11-29-v0.1.3-full-haiku.md`. `docs/EVIDENCE.md` and
  `docs/LIMITATIONS.md` report it.
- **Four new-role skills promoted to `built`** (owner, 2026-11-29): `sre/define-slos-and-error-budgets`,
  `sre/incident-postmortem`, `sec/threat-model-and-security-review`,
  `dat/instrumentation-and-dashboard-spec`, on the round-2 run (every check passed; it predates
  the Handoff section). Roles `sre`, `sec`, `dat` are `built`; `uxd` stays `planned`. 24 built, 6
  planned. Role codes, RACI cells and canonical-story additions ratified (D24, D25). oMLX will
  not be used.
- `docs/LIMITATIONS.md` and `docs/EVIDENCE.md` report the round-2 results in place of round 1,
  and the schema-coverage count is corrected (9 skills have no schema, not 12).

### Fixed (round-2 residue)

Checked before and after on Claude Haiku, targeted behaviour only
([run](tests/results/run-2026-11-29-v0.1.3-fix-verify.md)): four fixes changed the output; the
Red rule, the status-code rule and the rounding rule showed no difference. Learnings L-37 to L-40.

- `tpm/program-status-review` and its schema: the "stays Yellow" rule covers risks only; an
  overdue dependency or milestone is Red; a closed item reads `closed`.
- Four places where a skill and its fixture check disagreed (design review, sprint retro, MVP
  slicing, technical design).
- Found while verifying: the new runbook order rule contradicted that skill's own fixture
  (fixture updated), and "closed" could be read to cover a met milestone (now risks and issues
  only).
- Rules for three round-2 slips: sample size computed from the stated z-values; runbook step
  order `[CONFIRM: order]` when none is given; no unsupplied value in a task's DoD.

### Added

- **Version stamp (L11, L15):** the second line of every artifact names the kit version, skill
  and schema version. Every schema has a `Version:` line; the linter checks the stamp and reports
  an older one as a note. One header line instead of the planned footer, so nothing follows the
  Import target.
- `scripts/calc-rice.py`, `calc-dates.py` (L9) and `calc-throughput.py` (L14), and
  `trace.py --mermaid` (L13; not yet pasted into GitHub to check it renders) (`tests/calc/`).
- `scripts/trace.py` (L3, K9): checks that requirement, story, task and dependency IDs agree across a
  folder of one feature's artifacts, and lists the tasks that are ready. It catches the recorded
  field-test ID collision (R-3) and missing traceability (R-4).
- `scripts/scrub.py` (L10): flags secrets, personal data, internal hostnames, deny-listed names and
  prompt-injection shapes before you paste; never edits the input (`tests/scrub/`). `sdlc-squad pack`
  still gates on the secrets subset only.
- `scripts/check-kit.py` (L5), in `make gate`: a `built` skill needs a fixture and a run record that
  names it, and every schema needs a skill that binds it.
- `docs/REVIEWING-OUTPUT.md`: an optional pre-commit recipe for your own repo (L7).
- `scripts/confirm-ledger.py` (L4): every `[CONFIRM]` in a file or folder as a table, owner/date/dependency
  cells first (`tests/lint/test_ledger.py`).
- `tests/results/run-2026-11-28-v0.1.3-baseline.md` — the pre-0.1.3 baseline (gate output,
  bundle hashes, fixture Checks counts) that every 0.1.3 run is measured against (S-3).
- `docs/README.md` — index row for `docs/0.1.3-plans/` (S-6).
- `CONVENTIONS.md` §Versioning — the patch / minor rule and how a fence exception is
  recorded. The 0.1.2 plans cited this rule to `CONVENTIONS.md`, but it was never written
  there (E9).
- **Four new roles (D23, NR1–NR11): UX / Product Designer (`uxd`), Site Reliability Engineer
  (`sre`), Security & Privacy (`sec`), Data & Analytics (`dat`).** The kit goes from 4 roles
  to 8 and from 20 skills to 29. Each new role has a role file, its skills, one schema per
  skill, a fixture per skill and a prompt book:
  - UXD: `design-flows-and-specs`, `plan-usability-test`.
  - SRE: `define-slos-and-error-budgets`, `incident-postmortem`, `write-runbook-and-handoff`.
  - SEC: `threat-model-and-security-review`, `privacy-review`.
  - DAT: `design-experiment-and-readback`, `instrumentation-and-dashboard-spec`.

  The nine skills are `metadata.status: planned` until a recorded paste-mode run exercises
  them (F3). `shared/raci.md` grows to 8 columns and 30 rows (nine new decision rows, one A
  each), and every role file and skill RACI row mirrors it. New ID prefixes: `FL`, `ST`,
  `A11Y`, `UT`, `UI`, `SLI`, `SLO`, `INC`, `RB`, `TM`, `PD`, `EXP`, `EV`, `DB`. The canonical
  story gains UX, reliability, security and data evidence and two people (Priya Nair, UXD;
  Avery Chen, DAT). The role codes (D24) and the RACI cells for existing rows (D25) are the
  plan's proposals, open for the owner to change. `--role` accepts the four new codes; the
  skill-count test is derived from the tree, and the RACI test checks one A per row instead of
  a fixed row count. An independent check before the commit found 1 blocking item (fixture
  inputs citing IDs whose source fixture the canonical page did not name) and 11 should-fix
  items; all were fixed.
- **Existing skills reference the new roles (NR7).** The launch checklist always carries SRE
  and SEC sign-off rows and is NO-GO while either is `[CONFIRM]` (its fixture updated to
  match). The design cites `SLI-n` and `TM-n` verbatim when supplied, the deploy plan may cite
  `SLO-n` burn-rate alerts, success metrics hand new events to DAT (`EV-n`), PRD journeys cite
  UXD `FL-n` once a flow spec exists, and the ops-health review takes incident data from SRE
  postmortems (`INC-n`). All eight role files' Consumes and Produces tables are symmetric for
  the new artifacts.
- **Usage and docs for eight roles (NR9, NR10).** Prompt books for the four new roles;
  `usage/RELAY.md` gains the new roles' transitions; `usage/FEATURE-RELAY.md` places their
  steps in the order-status chain; START-HERE and EXAMPLES list all 29 skills, with each
  destination read from the skill's own Import target and every new row marked planned;
  README, PKG-README, ROADMAP, LIMITATIONS and the package description carry counts read from
  the tree (29 skills, 20 built and 9 planned; 8 roles; 30 RACI rows; 17 skills bound to a
  schema).

- **First stored paste-mode run of all 29 skills (F3, E2):**
  `tests/results/run-2026-11-28-v0.1.3.md`, with every emitted artifact, every check sheet
  and a hash manifest under `tests/results/run-2026-11-28-v0.1.3/`. 420 of 488 checks pass
  (86.1%); 2 of 29 skills pass every check. Failure patterns: chat text around every artifact,
  `[CONFIRM]` cells filled with authored text, verbatim fields edited, the run date stamped,
  added scope and ID drift. The 9 new-role skills stay `planned`. LIMITATIONS and the docs that
  said "no recorded run" now point to this run.

- **Artifact linter (L1, L2, L6):** `scripts/lint-artifact.py REPLY.md --skill ROLE/SKILL`
  (`make lint FILE=… SKILL=…`). It checks shape, not truth: the reply opens at the artifact's
  title and ends at its Import target, every table header matches the bound schema or Output
  skeleton, plus ISO dates, hyphenated IDs, well-formed `[CONFIRM]` (counted), no HTML or
  emoji, no role title as an owner. `make gate` lints every fixture's expected artifact; the
  stored 2026-11-28 replies serve as a known-bad corpus. REVIEWING-OUTPUT and LIMITATIONS
  describe it.
- **Reply shape rule** in `shared/system-conventions.md`: the reply is the artifact (first
  line its title, last block its Import target); questions and gaps go inside it; a
  `[CONFIRM]` is never filled with a plausible value; today's date is not the artifact's date;
  verbatim text is copied exactly; nothing is added beyond the input. Step 0 of every skill
  now asks for redaction through a `Q-n` inside the artifact, not a note before it.
- **Fixture checks restated as rules (F3 findings):** sample size rounded up from the formula
  shown, boundary and data-element counts as "at least, each from the input", the Full-stage
  bake as in the skill's example, and the design fixture's input now names the status-read
  event its check requires.

- **CLI verbs (U2, U11):** `sdlc-squad list [--role R]` (roles and skills with status, from the
  tree); `prompt --org PATH` (the user's org file replaces the glossary template; never the
  EXAMPLE file) and `--out FILE` (never overwrites); `init [DIR]` (a `my-org.md` copy and an
  `output/` folder, create-only, outside the kit); `pack PATH...` (code excerpts with path
  markers and line numbers, refused if a secret is found). Docs: `usage/CLI.md`.
- **Offline tools (L9, U4, U12):** `scripts/calc-capacity.py` (net focus per engineer, exact
  decimal, reproduces the fixture's 45.0; a `[CONFIRM]` input yields no number);
  `scripts/stories-to-csv.py` (Jira create-import CSV from a linted stories artifact; never
  calls Jira); `scripts/roadmap-to-ics.py` (one all-day event per dated milestone; `[CONFIRM]`
  dates listed, not guessed).
- **Three new schemas (K1):** `raid-log.md`, `program-status.md`, `pr-description.md`;
  `tpm/risk-raid-and-mitigations`, `tpm/program-status-review` and
  `sde/pr-plan-and-rollback-notes` now bind to them (21 of 30 skills bound).
- **ADR skill (K3), planned:** `sde/record-decision`, bound to `decision-record.md`, with a
  fixture on the canonical story. It reuses the `Technical design & breakdown` RACI row; an
  ADR adds no new decision right.
- **Second recorded run (F3 round 2):** `tests/results/run-2026-11-28-v0.1.3-r2.md`, 451 of
  483 checks (93.4%), 12 of 29 skills in full, after the reply-shape rule and fix pass.

### Changed

- **The bound output schema is now part of every session load (F1).** Until now, paste
  sessions loaded conventions → glossary → role → skill, and **no bundle contained its
  schema** (0 of 20), so "bound to … verbatim structure" was unenforceable in a chat. The
  load order is now defined once in `sdlc_squad/__init__.py` (`LOAD_ORDER`, E7) with the
  schema as step 5; `sdlc-squad prompt`, the 20 bundles, `AGENTS.md`, the README,
  PKG-README, USER-GUIDE, WALKTHROUGH, RELAY, TROUBLESHOOTING and MODELS follow it. 8 skills
  bind a schema; 12 declare `none` (see `docs/LIMITATIONS.md` §Schema coverage).
- **Skill frontmatter uses the Agent Skills shape (D21).** `name` and `description` stay
  top-level; `role`, `status`, `created` and the new `output-schema` binding move under
  `metadata:`. `scripts/check-frontmatter.py` enforces the Agent Skills top-level key set,
  the name and description limits, and that a declared schema exists; `CONVENTIONS.md`
  §Frontmatter, `skills/_TEMPLATE.md` (comment now below the frontmatter, so a copied
  template passes), `docs/EXTENDING.md` and `.github/copilot-instructions.md` updated.
- **One ID-prefix registry (F5).** `shared/system-conventions.md` §ID prefixes now lists every
  prefix, what it means, which skill **mints** it and which artifacts **reference** it. The
  old list defined `M-n` as metrics while four skills and the TPM role used it for
  milestones; milestones are now **`MS-n`** (renamed in the skills, `roles/tpm.md` and the
  usage files) and `M-n` means metrics only. Newly registered: `G-n EC-n Q-n MS-n A-n I-n
  FM-n ASK-n TH-n QT-n SQ-n`. IDs are always hyphenated (`G-1`, not `G1`). The rule
  "numbered within one artifact" becomes "minted in one artifact type, referenced verbatim
  downstream". `CONVENTIONS.md` points to the registry instead of keeping a second list.
  Leftover field-test finding codes (`(T-4)`, `(R-1)` …) are removed from the PRD and
  stories schema rules, where a model could read them as task or risk IDs.
- **One primary import target per artifact (F6).** `shared/system-conventions.md` replaces
  "one artifact, one import target" — which six schemas and most skills contradicted — with
  a rule they all now follow: one destination for the artifact, an optional single `Also:`
  line for a section pasted elsewhere by hand. Every schema and all 20 skills' Import target
  sections are rewritten to it; the stories schema chooses CSV **or** per-ticket paste per
  run; the survey targets the research page; RAID logs and status reports map to Confluence.
- **Schema fixes (F8, E3, E4)**, each with its bound skills aligned in the same change:
  - `technical-design-doc`: the Sub-tasks table gains **`Serves`** and **`Owner`** (the
    traceability rule had no column), plus External dependencies (`DEP-n` referenced),
    Security & privacy, Alternatives considered and Open questions sections; §Observability
    carries the engineering metric; status line uses *Owner*.
  - `program-roadmap`: Milestones get an `MS-n` ID and owning team; Dependencies gain
    *Blocks* and *Status*; Program risks gain likelihood, impact and owner and reuse the RAID
    log's `R-n`; slack is computed only from supplied dates.
  - `jira-epic-and-stories`: `MVP:` and `Order:` lines; the Dependencies table uses the
    roadmap's columns; every table row needs its story block.
  - `sprint-plan-and-capacity`: `Sprint [CONFIRM: number]`, a written-out *Team net focus*
    sum, an *Uncommitted capacity* line; on-call is charged per week, not averaged.
  - `test-plan-and-cases`: a *Serves* column; one exact spelling of the five layers; a fixed
    set of verification types.
  - `confluence-prd-or-rfc`: `G-n`, `EC-n` and `Q-n` ID columns; edge-case rule matches the
    skill ("none identified yet — [CONFIRM]"); no longer claims to be the design's spec half.
  - `decision-record` is now bound: `sdm/scope-cut-and-tradeoffs` rebinds to it, with an
    Options table (it had pointed at a 3-column sprint table that could not hold its output).
  - Skills aligned: draft-prd, slice-mvp-and-stories, program-roadmap-and-deps,
    sprint-planning-and-capacity, scope-cut-and-tradeoffs, technical-design-and-breakdown,
    generate-test-ideas-and-cases; `roles/tpm.md` and `roles/sdm.md` bindings corrected.
  - **The fixtures for these skills are not yet updated**; they are rebuilt and re-run in
    0.1.3 step F4. Until then their recorded runs predate these schemas.
- **New descriptions for all 20 skills (F9).** Each is now third person, says what one run
  produces **and when to use it**, with phrases a user would actually type (the drafts in
  `docs/0.1.3-plans/11-full-review.md`, adopted as written). They are YAML-quoted so Agent
  Skills harnesses parse them; `sdlc_squad/frontmatter.py` reads quoted values, and
  `check-frontmatter.py` now requires a "Use when …" clause.
- **`skills/_TEMPLATE.md` rules (F9):** a Boundaries section; a redaction step 0 for
  person- or customer-bearing inputs; clarifying questions ask for inputs, never the skill's
  own analysis; no numbers in step text; a mandatory read-back + hand-over pair; an Output
  skeleton section listing every table header; one primary import target; "table rules"
  alone no longer counts as a binding. The unused `> **Status:**` banner is dropped. The 20
  skills adopt these sections in step F10.
- **All 20 skills rebuilt on the new template (F7, F10, F11).** Every skill now has, in order:
  What it produces · RACI row (checked cell by cell) · **Boundaries** · Inputs · Clarifying
  questions that ask for inputs, never the skill's own conclusions · Steps ending in a
  **Read-back pass** and **Hand over** · Output binding · **Output skeleton** (every table
  header; copied verbatim from the schema where one is bound) · Import target · Worked
  example. Numbers in step text and invented facts in the condensed examples (targets,
  ramps, bake times, thresholds, Jira keys, payload fields, status codes) are replaced with
  `[CONFIRM: …]`. Step 0 redaction where inputs carry customer data; teammates who own work
  keep their real names.
  - Split into explicit runs: `customer-discovery-and-synthesis` (guide **or** synthesis),
    `survey-design` (instrument **or** read-back), `design-and-code-reviews` (one PR, with an
    optional design-doc review run).
  - Per-skill fixes from the full review, among them: a no-effort pre-score path for RICE;
    a GO / NO-GO / GO-WITH-CONDITIONS decision line and verification section in the launch
    checklist; "a named risk with no mitigation owner is red" in status reviews; a numeric
    RAID sort with the RAID minting `R-n`/`A-n`/`I-n`; flag-first rollback on migrated
    deploys (never auto-reverse); merge order "migrations → code with its tests → flag
    wiring" in PR plans; on-call charged per week and both sums re-added in sprint plans;
    standups hand escalations to TPM instead of minting `R-n`; `sprint-retro` RACI corrected
    to PMT **I**.
- **Role files and RACI (F12).** Every Produces row has a matching Consumes row in the role
  that receives it; schema-less outputs say "none yet — columns in the skill's Output
  skeleton"; each role's "Reviews in others' artifacts" has exactly one row per cell where it
  is **C** in `shared/raci.md`; the RACI legend's two definitions of **A** are reconciled;
  `roles/sdm.md` uses net focus days and no invented 90% threshold.
- **Charter, conventions, agent files (F13).** `WHAT-THIS-IS.md` gains contract point 7 (the
  user decides everything — previously cited by the RACI and every role but absent); point 4
  now forbids network resources only (it literally forbade opening the kit's own files); the
  skills bullet admits schema-less skills. `CONVENTIONS.md` stops duplicating the output rules
  (`shared/system-conventions.md` is their single home, now with "no HTML anywhere, no emoji,
  no collapsible sections" and the `P-n` prefix) and its layout lists the real tree.
  `AGENTS.md` and `.github/copilot-instructions.md` match.
- **Destination contracts match the evidence (F14).** `shared/destinations/README.md` no longer
  says "not yet instance-validated" above a ledger of observed rows; the ledger now records
  exactly what each recorded paste saw — GitHub issue (not PR) bodies; Jira editor, where
  inline code arrives as plain text; Jira CSV, where structure imports but field mapping is
  manual and **a re-import duplicates**; Confluence, with styling confirmed visually on one
  page. `jira.md` adds the duplicate-on-reimport and inline-code findings and closes the
  answered priority question; `confluence.md` tags doc-derived claims; `github.md` drops
  unused elements and states PR-description paste is unobserved.
- **Prompt books** carry each skill's own import target; the PMT discovery and survey
  prompts ask for one run each.
- `scripts/build-bundles.sh` now delegates to `scripts/build_bundles.py`, which reads the
  same load order as the CLI, and refuses to clean an output directory holding anything it
  did not generate (it used to `rm -rf` any directory passed in).

### Fixed

- `sdlc-squad prompt --skill` accepted any string and joined it into a path, so `../`
  segments resolved outside `skills/<role>/`. It now accepts only an existing skill folder
  name and lists the valid ones on a miss (exit 2) (E10).
- `sdlc-squad prompt` in a source checkout served the stale `make sync` build copy
  (`sdlc_squad/kit/`) whenever one existed. A checkout now always uses the live files.

- **Usage guides on one story (F15, F2).** `USER-GUIDE.md` leads with the one-paste `sdlc-squad prompt … | pbcopy` route, `pipx` install, one quickstart, one data-path section, one `my-org.md` rule, and honest Jira CSV wording. `WALKTHROUGH.md` is rebuilt on the canonical Sprint 14 with correct, written-out sums (45.0 net focus; 15.0 committed; 30.0 uncommitted). `RELAY.md` describes the real loop (PMT → TPM → SDE → SDM → SDE → TPM), places the Handoff line just before the Import target, and lists every transition the role files define. `FEATURE-RELAY.md` shows ID continuity hop by hop (REQ → MS/DEP → US → T → TC). The prompt books draw every input from the canonical story (`docs/0.1.3-plans/14-canonical-story.md`).
- **Docs and root files (F16).** README: "schema-bound" (not "deterministic"), an honest data
  path, local models marked uncertified, a repaired layout tree, a three-line status, one
  "Ways to run" section. `REVIEWING-OUTPUT.md` gains schema checks; `ANTI-PATTERNS.md` links
  every row to its recorded source and adds the field-test failures; `EVIDENCE.md`,
  `LIMITATIONS.md`, `MODELS.md`, `UPGRADING.md` (the false 0.1.2 line replaced with the real
  schema changes), `EXTENDING.md` (Path 2 now passes CI), `GITHUB-TEMPLATES.md` (PR template
  aligned with the PR skill), `START-HERE.md` and `EXAMPLES.md` (one destination per skill,
  read from each skill), `COMPANION-SKILLS.md` (external claims sourced), `CONTRIBUTING.md`,
  `SECURITY.md` (scope includes the package), `SUPPORT.md`, `CODE_OF_CONDUCT.md` (reporting
  contact `[CONFIRM]` for the owner), ROADMAP counts and a v0.1.3 milestone, and the issue/PR
  templates.
- **Field-test records corrected (F17).** `field-test/FINDINGS.md` and every per-repo
  README and findings file carry a dated Resolution layer: the sample fixes that shipped, the
  artifacts that predate the 0.1.2 schemas, the **answer-key leakage** (high for 01/03/04;
  02 not scoreable), T-4's recurrence in 03 and 04, the broken table rows, the dangling
  `US-5`, and the 01 DEP collision mapped to the roadmap's IDs. A real maintainer's handle in
  `03-deno/answer-key.md` is replaced. The 0.1.2 tracker un-ticks F-5 and A-10 (not done) and
  marks A-5 partial; its "all phases done" banner carries a correction.
- **Learnings log** `docs/0.1.3-plans/15-learnings.md`: a living, evidence-linked record of
  what the 0.1.3 review and fix pass found (L-1…L-20), linked from `field-test/FINDINGS.md`.
- **All 20 fixtures rebuilt on the canonical story (F4).** Every fixture now has
  a full expected artifact per its skill's Output skeleton (tables with header + alignment
  rows, ending with its Import target — previously 15 of 20 had none) and facts drawn only
  from `docs/0.1.3-plans/14-canonical-story.md`; every sum was recomputed by script. A first
  independent check found 7 blocking cross-fixture inconsistencies; all are fixed, with the
  should-fix items, a "paste-clean: no HTML, no emoji" check in every fixture, and one fence
  convention (none). A second independent check of all 20 together found no blocking items
  and six should-fix items, which are also fixed (`docs/0.1.3-plans/16-fixture-check.md`).
  The skills stay unverified until they are re-run against these fixtures (F3).
### Fixed — corrections to shipped claims (F19)

- **PyPI 0.1.2 carries a retracted claim.** The package was built at `030fcdf`; two commits
  after the `v0.1.2` tag (`a52e3f7`, `8b9db88`) retracted the field test's "Confluence drops
  bold, bullet lists and inline code" finding — it was a PDF-export / extraction artifact, and
  a visual check showed the page rendering cleanly
  (`tests/results/run-2026-11-25-x2-real-paste.md`). 0.1.3 ships the corrected
  `docs/LIMITATIONS.md`, README and destinations ledger.
- **Capacity arithmetic.** The sprint-planning fixture's team total said 39.0 days while its
  own rows sum to 43.0, and the v0.1.0 run recorded it as a pass; the WALKTHROUGH said 46.0.
  0.1.3 rebuilds both on one story with script-checked sums (45.0 on the corrected input).
- **"No schema, skill, or CLI behaviour changed"** in 0.1.2's `docs/UPGRADING.md` was false
  (0.1.2 amended three schemas, added two, and changed three skills); corrected.
- **Overstated statements** — "nothing leaves your machine", "deterministic Markdown", "a
  fully local model works" — reworded to what is true; "13 defects" → 14.
- **Field-test method.** Artifacts in field tests 01, 03 and 04 contain facts that exist only
  in the held-back answer keys; the "answer key held back" method did not hold there.
  Disclosed in `field-test/FINDINGS.md`.

### Packaging & CI (F18)

- The wheel ships **kit content only** (D15): no `docs/*-plans/`, no `field-test/`; `make
  sync` now rebuilds its gitignored copy from scratch (an `rsync --delete` kept stale
  directories). The README image now ships (`*.png`, `*.svg`); the unused `*.sql` glob is gone.
- PEP 639 licence expression (`license = "MIT"`), Development Status and Python-version
  classifiers; build backend `setuptools>=77`.
- The sdist includes `scripts/`, so `make gate` works from it.
- CI runs the gate on Python 3.9 (the declared floor) and the latest; the release pack runs
  once per `v*` tag (it ran twice on tag + release). SHA-pinning the actions is still open.

### Tests

- `tests/cli/test_prompt.py`: every skill's load carries its declared schema; the source
  checkout wins over a build copy. New `tests/cli/test_load_order.py` (E7): `AGENTS.md`,
  the bundles and the CLI all follow `LOAD_ORDER`. `tests/docs/test_doc_checks.py`: the
  frontmatter tests use the new shape and add top-level-key, missing-schema and
  leading-comment cases. New `tests/docs/test_frontmatter_yaml.py`: every skill's
  frontmatter loads as real YAML and matches the kit's parser (CI installs PyYAML for it).
  New `tests/docs/test_raci_mirror.py`: role columns, review rows per C cell, and every
  skill's RACI cells (row by row) against `shared/raci.md`. `make test` runs 30 tests (was 11).

## [0.1.2] — 2026-11-25

**Shipped:** https://pypi.org/project/sdlc-squad/0.1.2/ · tag `v0.1.2`. Recorded run:
[`tests/results/run-2026-11-25-v0.1.2.md`](tests/results/run-2026-11-25-v0.1.2.md).

### Changed — 2026-11-25 (0.1.2 schema work — driven by the field test)

The X2 field test surfaced 11 kit gaps; by owner decision they are folded into **0.1.2** (a
deliberate fence exception, like 0.1.1's G1 — schema-shape work would normally be a minor).

- `shared/output-schemas/technical-design-doc.md` — **T-1/T-3**: "cite file paths/symbols or
  `[CONFIRM]`" and mandatory failure-mode **Detection** made explicit; sub-tasks carry
  `REQ-n → US-n → T-n` **traceability** (R-4).
- `shared/output-schemas/confluence-prd-or-rfc.md` — **T-4/R-1/R-2**: journey rows require a
  user action; **milestones are TPM-owned** (the PRD references the roadmap, not asserts);
  the PRD carries the **product** metric, the design the engineering one.
- `shared/output-schemas/jira-epic-and-stories.md` — **T-5/R-3/R-4**: the stories table holds
  **stories only**; dependencies reference the TPM's `DEP-n`; a **`Serves`** column adds `REQ-n`.
- `shared/output-schemas/program-roadmap.md` *(new)* — **T-2**: the TPM program plan
  (milestones + `DEP-n` + critical path) — the sixth schema, previously unbound.
- `shared/output-schemas/decision-record.md` *(new)* — **N-1**: a lightweight ADR schema.
- `usage/RELAY.md` — **N-2**: a **cross-team mode** (TPM owns the roadmap; the SDM sprint plan is
  scoped to one squad or `N/A`).

### Added — 2026-11-25 (field test — X2)

- `field-test/` — the **X2 validation**: four real, popular OSS features run through the kit's
  whole loop (PMT → TPM → SDM → SDE) with the project's own record held back as an answer key —
  Kubernetes **KEP-1287** (in-place Pod resize), Grafana **#77704** (Go back to x), Deno
  **#8327** (Node-compatible loader API), Rust **RFC 3137** (`let-else`). Each folder carries
  `input.md`, `answer-key.md`, `artifacts/` (six schema-bound artifacts), and `findings.md`.
- `field-test/FINDINGS.md` — the deep review: template (T-1…T-5) and RACI (R-1…R-4) findings
  plus the second-pass corrections and remedy actions.
- `tests/results/run-2026-11-25-x2-real-paste.md` — the real-paste half of X2: the artifacts
  pasted into **GitHub, Jira (editor + CSV), and Confluence** and observed. All render; the
  **Jira CSV import** maps structure (8/8) but not fields (`Priority` → default, `Size` →
  `Labels`) and is not idempotent. (An apparent Confluence "styling loss" in the PDF exports was
  an **export/extraction artifact**, not a render defect — see the file's corrected caveat.)
- `.gitignore` — `.firecrawl/` (the local PDF/Word parse cache).

### Added — 2026-11-25 (0.1.2 work in progress)

- `docs/REVIEWING-OUTPUT.md` — claim-to-source tagging (review by exception), the
  assumption-vs-fact separation, the clean-artifact rule (when zero `[CONFIRM]`s is
  correct), and a PII/hostname pre-paste check (V2 · V7 · V8 · V9).
- `docs/ANTI-PATTERNS.md` — the failure-mode catalog mapped to the rule that catches each,
  seeded from the recorded pass; every entry traces to a recorded run, field feedback, or
  `EVIDENCE.md` (R5 · R8).
- `scripts/check-links.py` + `scripts/check-frontmatter.py` + `tests/docs/test_doc_checks.py`
  and the Makefile's `check-links` / `check-frontmatter` targets; `make test` now runs the
  doc-check tests alongside the CLI test (I7).
- `docs/DESTINATION-PROFILES.md` — the instance-profile pattern (`my-jira.md`,
  `my-confluence.md`, `my-github.md`), kept outside the kit, mapping priority names,
  estimate unit, and formatting rules (I1).
- `docs/GITHUB-TEMPLATES.md` — ready-to-copy `.github/` PR and design-issue templates
  aligned with the SDE skills (I5).
- `shared/destinations/confluence.md` — callouts / status-badge / code-block guidance (I4);
  `shared/destinations/README.md` — the observed/unobserved **validation ledger** (I6).
- `usage/RELAY.md` — the **Handoff Block** (from / carried-open / next), making a role
  hand-off mechanical (W7); `usage/FEATURE-RELAY.md` — the order-status feature threaded
  PMT → TPM → SDM → SDE (W6).
- `docs/TROUBLESHOOTING.md` §4 — the **long-load recipe** (which files are droppable, which
  are not); `docs/MODELS.md` cross-links it (W8).
- `Makefile` — a `gate` target aggregating the release checks (`check-bundles` ·
  `check-links` · `check-frontmatter` · `test`); `README.md` and `docs/START-HERE.md` link
  `usage/FEATURE-RELAY.md` (closes the I7 gate and the W6 README-link acceptance).
- `docs/MODELS.md` — a 60-second benchmark prompt and an evidence-gated failure-mode table
  (V5); `docs/LIMITATIONS.md` — the honest limits, each with its mitigation (R6).
- `docs/README.md` — the docs index; `tests/docs/test_docs_index.py` proves every page is
  listed (R7); `docs/PILOT.md` — the 2-week, one-team trial (R2); `docs/EXAMPLES.md` — three
  scenarios by company size (R3); `docs/UPGRADING.md` — the 0.1.2 migration note (R9).
- `.github/workflows/checks.yml` — CI on commit + release pack (D2/D6); `docs/EXPORTS.md` —
  the no-puller boundary (I2). `make test` now also runs the docs-index test.

### Added — 2026-11-25 (0.1.2 planning)

- `docs/0.1.2-plans/` — the v0.1.2 plan, split by theme, derived from the external
  review of the launch post + this repo at v0.1.1: verification (`01`), workflow (`02`),
  integrations (`03`), adoption (`04`), carry-over (`05`), open decisions (`06`),
  scope + release (`07`), the review reproduced and enumerated (`08`), the gaps the
  review left unnamed (`09`), and the sequenced implementation plan with a Done (Y/N)
  tracker (`10`). Every review idea is classified **0.1.2 (docs-only)** /
  **0.2.0 (forward-pointer)** / **refused**, per the plan's fence (`docs/0.1.2-plans/07`; the
  rule was written into `CONVENTIONS.md` §Versioning only in 0.1.3) — no schema, skill, or
  CLI change is scheduled in the patch without a decision.

## [0.1.1] — 2026-11-23

### Added — 2026-11-23 (0.1.1 work in progress)

- `docs/0.1.1-plans/` — the v0.1.1 patch plan, split by theme (launch article, first-run
  experience, trust surface, storefront, lifecycle, open decisions, scope + release,
  competitive landscape, mattpocock/skills analysis), with a living build-status table.
- `docs/UPGRADING.md` — your files vs the kit's: keep the filled org glossary **outside**
  the kit (`my-org.md`) so upgrades never clobber it; pip + clone paths; team usage.
- `shared/destinations/` — paste-destination contracts `github.md`, `jira.md`,
  `confluence.md`, written from the vendor specs (doc-derived; not yet
  instance-validated — G3 closes the `[CONFIRM]`s).
- `shared/glossary-and-org.EXAMPLE.md` — a filled (fictional) glossary example.
- `usage/bundles/` — 20 generated session bundles, plus `scripts/build-bundles.sh` and
  the Makefile's `make bundles` / `make check-bundles` (freshness gate).
- `usage/USER-GUIDE.md` — a five-minute first run; the load step now points at your own
  `my-org.md`. `docs/EXTENDING.md` and `PKG-README.md` aligned to the same convention;
  the four prompt books' load-order headers name the bundle alternative.
- `docs/` — `START-HERE.md` (task chooser + scenario recipes), `EXPORTS.md` (getting input
  in + a redaction recipe), `REVIEWING-OUTPUT.md`, `TROUBLESHOOTING.md`, `MODELS.md`,
  `EVIDENCE.md`, `EXAMPLES.md`, `TOOLS.md` (supported & adaptable matrix),
  `COMPANION-SKILLS.md` (wrapping other skill sets in kit conventions).
- `usage/WALKTHROUGH.md` (one full run), `usage/RELAY.md` (role-to-role hand-off),
  `.github/ISSUE_TEMPLATE/field-feedback.md` (opt-in feedback).
- CLI: `sdlc-squad prompt --role <role> --skill <skill>` prints a skill's full session
  load, concatenated; `tests/cli/test_prompt.py` (`make test`) proves it equals the four
  canonical files, in order. The default CLI output now names the subcommand.
- `README` — two-ways-to-run, a "why not just ask the chat directly?" section, and the
  Mermaid relay loop; `SECURITY.md` — a Data-path section (kit vs. provider);
  `PKG-README.md` — links to the new docs, and the upgrade-safety note.
- The 20 `SKILL.md` `description:` fields now state what each skill does **and when to
  use it** — no step or fixture changes.
- `tests/results/run-2026-11-23-g3-real-paste.md` — the G3 real-destination spot check:
  GitHub issue paste, Jira Cloud editor paste, the Jira CSV bulk import, **and the
  Confluence Cloud page paste all observed** — headings/tables/lists convert (Confluence bold
  was confirmed only later, visually, in the 0.1.2 field test),
  `[CONFIRM: …]` literal everywhere; CSV: 3/3 stories landed, priority values must match
  the instance's scheme (P1/P2 → Medium), Size needs a custom-field target (landed in
  Labels). `shared/destinations/github.md` / `jira.md` / `confluence.md` `[CONFIRM]`s
  closed accordingly; the import-target wording in README and USER-GUIDE updated to say
  what is paste-verified vs. still intended. (Jira Data Center and Confluence's
  storage-format path remain unobserved.)
- `docs/assets/social-preview.png` (1280×640) + `docs/assets/social-preview.svg` — the
  repo social-preview card (E3), listed in the README layout tree; uploaded to the repo
  settings by the owner.

### Added — 2026-11-22 (detailed test log)

- `tests/results/run-2026-11-22-v0.1.0.md` expanded from summary to **detailed log**: per-skill
  walkthrough (fixture, input, playbook steps, 97 checks itemized, recorded-pass defect, this-run
  verdict), structural gates (fixtures/frontmatter/RACI/prompt books), packaging gates (build,
  twine, wheel layout, sdist, clean-venv install + CLI — upload still deferred), security gates
  (trufflehog 0/0 on the full 11-commit history, git audit clean). Verdict: 20/20, zero open
  defects.

## [0.1.0] — 2026-11-22

### Added — the full kit

- All 20 skills built: full step playbooks replacing the skeletons, frontmatter `status: built`.
- New since the scaffold: PMT discovery trio (`customer-discovery-and-synthesis`,
  `survey-design`, `prioritize-asks`); TPM `program-status-review` (bi-weekly/monthly R/Y/G
  against objectives/Jira milestones, fixed definitions); SDM `sprint-retro` (last 2 sprints'
  done tickets → retro + action items) and `standup-execution` (daily round format + blocker
  log with aging/escalation); SDE `design-and-code-reviews` (author gate + reviewer pass +
  etiquette) and `deploy-plan-and-release` (deploy/release split, canary ladder,
  automatic-first rollback triggers, flag ledger).
- `tests/`: 20 synthetic fixtures (input + expected artifact + checks list per skill) and
  `tests/results/run-2026-11-22-v0.1.0.md` — 20/20 pass, defects found and fixed in the
  same pass, none shipped open (the log's summary says 13; its per-skill notes record 14 —
  corrected in 0.1.3). `tests/README.md` added.
- RACI: 19 → 21 decision rows (`Sprint retrospective & action items`;
  `Standup execution & blocker log`); mirrors verified in `shared/raci.md` and all four role
  files; every skill's `## RACI row` section bound to its row(s).
- Roles: SDM routing + produces now cover standup and retro artifacts.
- ROADMAP restructured: v0.1.0 is the full kit (v0.2.0 absorbed); README badge, tree, and
  skill table now say 20/built.

### Added — 2026-11-22 (usage directory + executable frontmatter)

- `usage/` created: `USER-GUIDE.md` moved in (links fixed in README, SUPPORT, CHANGELOG), plus
  four prompt books — `prompts-pmt.md`, `prompts-tpm.md`, `prompts-sdm.md`, `prompts-sde.md` —
  one ready-to-paste prompt per skill, all 20, with load order, realistic sample input, and
  import targets.
- Frontmatter made harness-executable: `description:` added to all 20 `SKILL.md` files (the
  field agent harnesses route on; name/role/status/created were already consistent).
- `skills/_TEMPLATE.md` added — the canonical skill stencil (frontmatter incl. description,
  contracts, steps, output binding, import target, worked example) with the standing rules.

### Changed — 2026-11-22 (public flip, in v0.1.0)

- The repo flipped **public** as part of v0.1.0 (the former v1.0.0 milestone absorbed into
  it): history audited clean (no secrets, no private material), community files verified
  rendering on the public repo (LICENSE, issue templates, PR template), release notes
  updated. README, AGENTS, ROADMAP, and this changelog re-framed: v0.1.0 is the major public
  release. Open: v0.1.x end-to-end validation; the dev.to launch article.

### Added — 2026-11-22 (PyPI distribution)

- `sdlc-squad` on [PyPI](https://pypi.org/project/sdlc-squad/): `pyproject.toml` +
  `PKG-README.md` + `MANIFEST.in` + `Makefile` (`make sync` copies the kit into the package
  as a generated, gitignored build artifact — the repo root stays the single canonical copy).
- `sdlc_squad/` — the Python package: `sdlc-squad` CLI prints the kit path and the per-session
  load order. No server, no runner, no telemetry — a file distribution.
- `usage/USER-GUIDE.md` + README quick start: the optional `pip install sdlc-squad` path,
  alongside clone-and-paste. PyPI badge added.
- **v0.1.0 published to PyPI** (user's go, ~22:40 PST): `twine upload` → live at
  https://pypi.org/project/sdlc-squad/0.1.0/ → verified from the public index (JSON API +
  clean-venv `pip install sdlc-squad` → CLI exit 0). Test log section 3 records the ship +
  post-ship verification.

### Added — 2026-11-22 (docs + README tree fix)

- `WHAT-THIS-IS.md` (charter) caught up with the kit: twelve → twenty skills (PMT 6 · TPM 4 ·
  SDM 5 · SDE 5), persona enumeration now includes the consumes/produces/depends-on contracts
  and the RACI column + one-role-per-session rule, and the skill contract gains point 6 —
  `built` means fixture + recorded run, a status without evidence is a defect.
- README status badge: `private scaffold` → `v0.1.0 public` (stale from the scaffold era — the
  Status section, tree, skills table, and license line were already current).
- `docs/EXTENDING.md`: how to expand and customize — four paths (customize for your org via
  `shared/glossary-and-org.md`; add a skill; add a role; change a schema), the five standing
  rules (one canonical copy, mirror rule, CONFIRM-over-invention, honest statuses, one role
  per session), and the what-not-to-do list. Linked from CONTRIBUTING and the usage guide.
- README layout tree caught up with the repo: `tests/` (fixtures + recorded runs) and
  `skills/_TEMPLATE.md` (the skill stencil) added to the tree — both existed on disk since the
  v0.1.0 and usage commits but were missing from the tree. Badge (20 built), status (public),
  skills table, and usage/ block verified current against the audit.

### Added — 2026-11-22

- Initial private scaffold: repo, MIT license, community files
  (CONTRIBUTING, CODE_OF_CONDUCT, SECURITY, SUPPORT).
- Kit governance: `WHAT-THIS-IS.md` (charter), `AGENTS.md`, `CONVENTIONS.md`, `ROADMAP.md`,
  this changelog, `usage/USER-GUIDE.md`.
- Shared contracts: `shared/system-conventions.md`, `shared/glossary-and-org.md`.
- Five canonical output schemas in `shared/output-schemas/`: `confluence-prd-or-rfc.md`,
  `jira-epic-and-stories.md`, `sprint-plan-and-capacity.md`, `technical-design-doc.md`,
  `test-plan-and-cases.md`.
- Four role personas in `roles/`: `pmt.md`, `tpm.md`, `sdm.md`, `sde.md`.
- Twelve skill skeletons in `skills/` — frontmatter `status: planned`, purpose, required inputs,
  output bindings, import targets. Not yet playable playbooks; see ROADMAP.md for the build order.

### Changed — 2026-11-22 (roles restructure)

- All four roles (`roles/`) restructured onto the canonical `roles/_TEMPLATE.md` format:
  when-to-load routing, consumes/produces/depends-on contracts, per-role RACI column,
  reviews-in-others'-artifacts, failure modes & corrections, session behavior, tone &
  vocabulary, worked examples (synthetic, `[CONFIRM]`-demonstrating).
- Added `shared/raci.md` — the canonical decision-rights matrix: one **A** per decision, C/I
  kept minimal, the user ratifies every A. Each role file mirrors only its own column; the same
  change updates both (the mirror rule).
- `AGENTS.md` + `CONVENTIONS.md`: template rule, RACI mirror rule, session load order.
- README: layout tree now shows `shared/raci.md` and `roles/_TEMPLATE.md`.

### Added — 2026-11-22 (research + coverage pass)

- Six skills added to close the RACI↔skill match (every A/R row now has a skill; every skill
  names its row): PMT `customer-discovery-and-synthesis` (Mom Test grounding: past behavior,
  never hypotheticals), `survey-design` (bias-checked instrument + read-back),
  `prioritize-asks` (RICE — Reach × Impact × Confidence ÷ Effort — or the org's own stated
  framework); TPM `program-status-review` (bi-weekly/monthly cadence, fixed R/Y/G
  definitions: green on track, yellow named risk + open mitigation, red milestone missed/no
  credible path — never a mood); SDE `design-and-code-reviews` (author self-review first,
  small reviewable diffs, `nit:` etiquette), `deploy-plan-and-release` (deploy≠release split,
  canary stages, automatic-first rollback triggers, flag owner + removal date).
- All 18 `SKILL.md` files now carry a `## RACI row` section bound to `shared/raci.md`;
  `program-roadmap-and-deps` names its two rows (milestone sequence + dependency
  commitments).
- Roles enriched from the same research: PMT discovery/prioritization lens + interview drift
  correction; TPM program-review routing, status-report handoff, R/Y/G-with-evidence lens,
  yellow-as-a-feeling drift correction; SDM consumes the launch checklist (mirror gap
  closed); SDE review/deploy routing, small-diffs + flag-loan lens, rehearsed-rollback drift
  correction, review/deploy produces.
- README skills badge/table 12 → 18; ROADMAP v0.2.0 now lists all thirteen non-core skills.

[Unreleased]: https://github.com/deghosal-2026/sdlc-squad/compare/v0.1.3...HEAD
[0.1.3]: https://github.com/deghosal-2026/sdlc-squad/compare/v0.1.2...v0.1.3
[0.1.2]: https://github.com/deghosal-2026/sdlc-squad/compare/v0.1.1...v0.1.2
[0.1.1]: https://github.com/deghosal-2026/sdlc-squad/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/deghosal-2026/sdlc-squad/releases/tag/v0.1.0
