# 11 — Full review of every file (2026-11-28)

> **Status:** findings and proposed fixes only. **Nothing outside `docs/0.1.3-plans/` was
> changed** (owner decision, 2026-11-28: plan only). Fix items are **F1–F20**. They are
> sequenced in [10](10-implementation-plan.md) Phase 1b and decided in [06](06-open-decisions.md)
> D20–D22. Master table: [`README`](README.md).

## How this review was done

- Seven read-only reviewers covered the whole tracked tree, split by area:
  - PMT + TPM skills
  - SDM + SDE skills
  - roles, shared files and charter files
  - fixtures and recorded runs
  - usage guides, prompt books, bundles and the CLI
  - docs and root files
  - the field test and the past plans
- The owner said earlier drafts came from cheaper models, so the brief was adversarial:
  contradictions, invented facts, wrong arithmetic, stale references, untestable rules.
- **Every headline below was re-checked by hand** against the files (marked ✔). Rows
  without ✔ are reviewer findings with file:line, recorded for the fix pass to confirm.
- Where reviewers disagreed, the file decided. One example: one reviewer counted 11 skills
  without a schema, another 12. The count is **12**, because `sprint-retro` binds to "table
  rules" plus borrowed T-rows.

## The ten findings that matter most

| # | Finding | Evidence | Fix |
|---|---|---|---|
| 1 ✔ | **Paste sessions never load the output schema.** All 20 bundles and `sdlc-squad prompt` load conventions → glossary → role → skill. **No bundle contains its schema** (`grep "Canonical shape" usage/bundles/*` → 0 of 20). Every skill says "bound to … verbatim structure", and `docs/TROUBLESHOOTING.md:11,47` tells users to keep "the bound schema", but a chat model has never seen it. The run log does not record whether the schema files were in the session, and the paste load could not carry them, so the paste path is unevidenced (corrected 2026-11-28: an earlier draft said the checks "ran in a repo-reading harness", which the log does not state) | `sdlc_squad/__init__.py` LOAD_ORDER; `scripts/build-bundles.sh`; `tests/results/run-2026-11-22-v0.1.0.md:13` | **F1** |
| 2 ✔ | **The flagship capacity example is wrong three ways.** Fixture rows sum to **43.0** but it states **39.0**. `WALKTHROUGH.md` drops the support buffer its own input states and gets **46.0**. The SKILL's condensed example shows 8/6 days. The v0.1.0 run **passed** "≤ 39.0" (`run-2026-11-22-v0.1.0.md:112`). v0.1.1 noted the error (`run-2026-11-23-v0.1.1.md:61-62`) and deferred it. Also, on-call ("one engineer per week") is charged to all six engineers, which is an averaged guess the schema forbids | `tests/sdm/sprint-planning-and-capacity/fixture.md:17-20`; `usage/WALKTHROUGH.md:43-51` | **F2** |
| 3 ✔ | **15 of 20 fixtures have no `## Import target`.** Only draft-prd, technical-design, ops-health, sprint-planning and sprint-retro have one. That breaks charter contract point 5, yet all 20 were recorded PASS. Almost every fixture table also lacks the header and alignment rows | `grep -c -i "import target" tests/*/*/fixture.md` | **F4** |
| 4 ✔ | **Fixtures invent the facts their own Checks forbid.** Examples: effort 1.5 driving a RICE score of 3,680 in the same cell that says `[CONFIRM: SDE]` (prioritize-asks:19); a 5/50/100% ramp not in the input (release-readiness:14); ticket key `SPR-88` (retro:19); a retro window starting on a Saturday (2026-11-07); "−50% in 2 months", "90 days", "Platform" team, "Dec-1", 24h bake, "> 5m" thresholds | per-fixture table in §Fixtures | **F4** |
| 5 ✔ | **Recorded runs cannot prove what they claim.** No emitted artifact is stored; each entry asserts "Checks n/n". Fixtures and log landed in one commit (`2bbae29`) and fixtures never changed since, so "defect found → fixed" is unverifiable. The v0.1.0 log contradicts itself: line 7 "PyPI: uploaded" vs line 27 "Upload deferred"; summary says 13 defects, per-skill notes list 14. v0.1.2 re-ran **no** skill after changing 3 schemas and 3 skills | `tests/results/*` | **F3**, E2 |
| 6 ✔ | **ID prefixes collide.** `M-n` is defined as *metrics* but every skill uses it for *milestones*. Theme `T1` vs task `T-n`; survey `Q1` vs open-question `Q-n`. Unregistered prefixes are in use: `G-n EC-n Q-n FM-n A-n I-n`. Schema rules carry leftover finding codes "(T-4) (R-1)…" that read like task and risk IDs. `R-n` is minted by both the roadmap and the RAID; the RAID also mints `DEP-n`, which the roadmap claims to own | `CONVENTIONS.md:51-52`; `shared/system-conventions.md:20-21`; `confluence-prd-or-rfc.md:63-68`; `jira-epic-and-stories.md:58-63` | **F5** |
| 7 ✔ | **"One artifact, one import target" is broken by the kit itself.** 6 schemas and ~14 skills name 2–3 destinations. The survey targets "the survey tool", outside the three systems | `shared/system-conventions.md:13` vs schema Import blocks | **F6** |
| 8 ✔ | **The RACI mirror is clean except one cell.** `sprint-retro` says PMT **C**, the matrix says **I**. The 21×4 role-file mirror otherwise matches exactly. Separately, 12 Produces↔Consumes pairs across role files do not match | `skills/sdm/sprint-retro/SKILL.md:19`; `shared/raci.md:25` | **F12** |
| 9 ✔ | **Docs state things that are false today.** UPGRADING says 0.1.2 changed "no schema, skill, or CLI behaviour" (`docs/UPGRADING.md:65-66`). README/USER-GUIDE say "nothing leaves your machine" (false for hosted chats; contradicts SECURITY §Data path). The README says "deterministic Markdown". "A fully local model works" has no evidence. CHANGELOG says "Nothing unreleased" with two commits after the `v0.1.2` tag (`7b83ffd`), so **PyPI 0.1.2 still ships the retracted "Confluence drops bold/lists/code" claim** | as cited | **F16**, **F19** |
| 10 ✔ | **The field test's method leaked.** Artifacts in 01, 03 and 04 contain facts that exist only in the held-back answer keys (Kubernetes versions and metric names, Deno's resolution PRs and `Deno.loader`, Rust's restrictions and non-goals). 02's input *is* the decision. `FINDINGS.md` still says "No fixes applied" and contradicts the shipped state in ~25 places. The 0.1.2 tracker ticks A-10 (license clearance) and F-5 though neither was done. `02-grafana/tpm-roadmap.md:19` still points at a deleted `US-5` | `field-test/*`; `docs/0.1.2-plans/10-implementation-plan.md:197,207` | **F17** |

## Skill scorecard

Scores are the reviewers', 1–5, judging the skill text and its fixture together.

| Skill | Score | Main reason |
|---|---|---|
| pmt/draft-prd | 4 (fixture 2) | Strongest skill. Example and fixture invent the goal target and break the 0.1.2 Rollout rule |
| pmt/slice-mvp-and-stories | 3 | Skill matches the schema; fixture predates it. No step actually draws the MVP line |
| pmt/define-success-metrics | 3 | Binds to a prose paragraph; contradicts the PRD schema on engineering guardrails |
| tpm/program-roadmap-and-deps | 3 | Step 3 columns contradict its own schema; slack can't be computed without durations |
| tpm/program-status-review | 3 | Good R/Y/G rules; fixture cites evidence dated after the review |
| tpm/risk-raid-and-mitigations | 3 | Good row discipline; references prefixes that don't exist; mints DEP-n |
| sdm/operational-health-review | 3 | Ranking can't be computed from what it asks for; bound T-table has no Owner |
| sdm/standup-execution | 3 | Fixture never shows the blocker log, which is the main output |
| sde/deploy-plan-and-release | 3 | Strong steps; fixture invents every number Q1 asks for; auto-rollback of a migrated deploy |
| sde/generate-test-ideas-and-cases | 3 | Fixture traces a REQ-2 that doesn't exist; invalid verification types |
| sde/technical-design-and-breakdown | 3 | Most complete; schema left stale by 0.1.2 (no Serves); fixture breaks the cite rule |
| pmt/customer-discovery-and-synthesis | 2 | Two artifacts in one skill; synthesis run has no read-back; fixture fabricates verbatim quotes |
| pmt/prioritize-asks | 2 | RICE needs effort the kit forbids inventing; fixture contradicts itself |
| pmt/survey-design | 2 | Two artifacts; read-back run unchecked; fixture's scale and sampling are wrong |
| tpm/release-readiness-check | 2 | No go/no-go decision rule; no verification section despite its binding |
| sdm/scope-cut-and-tradeoffs | 2 | Binds to a 3-column table that can't hold its output; fixture's gap contradicts the plan |
| sdm/sprint-planning-and-capacity | 2 | Arithmetic wrong (finding 2); over-allocation needs inputs it never asks for |
| sdm/sprint-retro | 2 | RACI mis-mirrored; invented Jira keys; impossible dates |
| sde/design-and-code-reviews | 2 | Unclear whether it reviews one PR or writes a team guide; no findings format or verdict |
| sde/pr-plan-and-rollback-notes | 2 | Fixture breaks its own merge order and "verbatim rollback" rule; diverges from the kit's PR template |

## F1 — Load the bound schema in every session (critical)

- Add the bound schema as **load step 5**. That covers `LOAD_ORDER` and
  `cli.load_order_paths` (with E7), `scripts/build-bundles.sh`, `AGENTS.md` step 3,
  `usage/USER-GUIDE.md`, `.github/copilot-instructions.md` and `docs/TROUBLESHOOTING.md`
  §1/§4. The binding needs to be machine-readable, which is F9's `output-schema`
  frontmatter key.
- Skills with no schema yet (K1) load nothing extra until their schema exists. Their
  "table rules" binding is therefore currently unenforceable in a chat; say so in
  `docs/LIMITATIONS.md` until K1 lands.
- Re-measure the load size: bundles grow by 30–70 lines. Update `TROUBLESHOOTING.md:41`
  and `MODELS.md:15`, whose current 340–370 figure is already wrong (measured 343–377;
  bundles 372–406).
- **Proof:** P1 and E2 must run in **paste mode** (a fresh chat with the bundle), not only
  in a repo-reading harness. Record which mode each run used.
- **Class:** CLI and generated-artifact behaviour, so **D22**. Recommended 0.1.3, because
  without it the kit's central claim is untested on its main path.

## F2 — Fix the capacity arithmetic everywhere

- Decide the on-call model first (D20 does not cover this; it is a content call):
  - **(a) Per roster (recommended):** 0.5d only for the engineer on call each week,
    `[CONFIRM: who, wk1/wk2]`. The total depends on who; show both sums.
  - **(b) Averaged:** if kept, the input must say so explicitly. Then the team total is
    **43.0**.
- Then fix, in one change:
  - the fixture (rows, total, the `Total committed | 15.0 ≤ N` row, the 6 schema columns)
  - `WALKTHROUGH.md` §1–§4, which drops support, says 46.0, assumes an 8h day, and asks
    "questions" its input already answers
  - the SKILL condensed example
  - `prompts-sdm.md` §3's "3 days over capacity", which contradicts the plan
  - the scope-cut fixture's "gap of 3 days"
- Add inputs the skill needs but never asks for: hours per day, the on-call roster by
  week, and an assignee per item (needed for over-allocation %). Add a read-back line:
  *re-add every row and bucket total; state both sums.*
- **L9** (`calc-capacity.py`) then makes this arithmetic mechanical.
- Re-record the run.

## F3 — Make recorded runs prove something

- **Store the evidence:** each run saves the emitted artifact under
  `tests/results/<run>/<role>-<skill>.md` beside the log, so a reader can re-check every
  "n/n". It also records the model and version, the harness, and the mode (paste vs
  repo-reading).
- **Fix the v0.1.0 log:**
  - 13 → 14 defects in the summary. Then propagate to `ROADMAP.md:21`, `CHANGELOG.md:163`
    and `docs/EVIDENCE.md:27-29`.
  - Mark line 7's "PyPI uploaded" as added after the run.
  - Add a correction note against every check the fixtures actually fail (1.1, 1.2, 1.3,
    1.6, 1.7, 1.8, 1.11, 1.12, 1.13, 1.14, 1.15, 1.16 per the fixtures reviewer).
- **Fix the v0.1.1 log:** line 61 says the 43/39 issue is "documented in" the G3 log; it
  is not.
- **Fix the X2 log** (`run-2026-11-25-x2-real-paste.md`):
  - :65-75 still calls Confluence lossy
  - :128 vs :44-49 disagree on inline code
  - :134 is a stale `[CONFIRM]`
  - :58 "MST" vs :86 "SCRUM"
  - emoji in tables
  - no named inspector for the visual check
- **The v0.1.2 log** names the tag at the wrong commit (`7b83ffd` is the tag) and says 31
  commits scanned where there were 33.

## F4 — Rebuild all 20 fixtures from one canonical story

This replaces E1's narrower scope. The reviewers found every fixture non-conformant or
partial.

- **One thread:** derive every fixture from a single Meridian order-status story, the one
  `usage/FEATURE-RELAY.md` tells. Today fixtures contradict each other:
  - Sprint 14 has 3 carry-overs in the plan and 2 in the retro
  - the capacity gap is 0 in the plan and 3 in the scope-cut
  - the same change is 3 PRs in the review fixture and 1 in the PR fixture
  - the payload is `packages[]`, `boxes[]` or `{state, eta}`
  - US-4 is translations in one fixture and the chatbot in another
  - "M1" timing collides with the Dec-15 freeze
- **Every fixture:**
  - schema-exact headings and columns, with header and alignment rows
  - `## Import target`
  - every fact either in the fixture's own input or marked `[CONFIRM]`
  - ISO dates only
  - person owners or `[CONFIRM: owner]`, never teams
  - self-contained, with no "design above" dependency on another fixture
- **Universal Checks added to every fixture:** Import target present · registered ID
  prefixes only · no number absent from the input · ISO dates · table header rows.
- **Per-fixture fixes:** listed in §Fixtures below. Then re-run all 20 (E2 widens to all
  20) and record per F3.

## F5 — One ID-prefix registry

- Register in `shared/system-conventions.md`, and reference it from `CONVENTIONS.md` (F13):
  - `REQ AC US T R DEP TC` (existing)
  - **`M-n` = metrics**, **`MS-n` = milestones** (new; rename M1–M3 everywhere)
  - `G-n` goals · `EC-n` edge cases · `Q-n` open questions · `FM-n` failure modes
  - `A-n` assumptions · `I-n` issues · `ASK-n` raw asks
  - `TH-n` themes · `QT-n` quotes · `SQ-n` survey questions
  - IDs always hyphenated (`R-1`, not `R1`)
- **Who mints what:**
  - The PRD mints REQ/G/EC/Q.
  - The roadmap mints MS/DEP.
  - The RAID mints R/A/I. The roadmap's risks *reference* RAID `R-n`, or the RAID adopts
    the roadmap's.
  - Stories mint US/AC.
  - The design mints T/FM.
  - Tests mint TC.
  - SDM standups hand escalations to TPM as RAID candidates and do not mint `R-n`.
  - Rewrite the rule "numbered within one artifact" to "**minted** in one artifact;
    downstream artifacts reference the upstream ID verbatim".
- Delete the finding-code parentheticals from the schema rules (history belongs in the
  CHANGELOG).
- Add ID columns where a schema mints IDs without one: roadmap Milestones (`MS-n`), PRD
  EC/Q tables (`ID` headers), design FM (`FM-n` example).
- L1's U-ID rule enforces all of this.

## F6 — Settle the import-target rule

- **Recommended:** "**one primary paste target** per artifact. Secondary targets may be
  listed only as *'the §X table also pastes into Y'*." Apply this to the 6 schemas and all
  skills.
- `jira-epic-and-stories` must pick CSV **or** per-ticket paste per run (`jira.md:3-4`
  "never both").
- The survey target becomes "Confluence research page (question table is paste-ready for
  the survey tool)".
- **Alternative:** split multi-target skills into separate runs.
- Either way, `system-conventions.md:13` and the charter's "its import-target block" must
  match what the schemas do.

## F7 — Split two-artifact skills into explicit runs

- `customer-discovery-and-synthesis`: guide run **or** synthesis run. Each gets its own
  read-back and hand-over, plus a redaction step 0 for transcripts.
- `survey-design`: instrument run **or** read-back run. Add a pilot step and a consent
  line, and forbid inferential statistics without user-supplied population data.
- `design-and-code-reviews`: settle the scope as **one PR**, imported as GitHub review
  comments (the team guide already lives in `docs/GITHUB-TEMPLATES.md`). Add a findings
  table (`# · File:line · Category · Blocking/nit · Comment`) and a verdict line. Either
  add a design-doc review step or drop "design" from the scope.
- `prompts-pmt.md` §4 and §5 split to match.

## F8 — Schema-level fixes (feeds K1 and E3)

- **Every schema:**
  - status line uses **Owner** (not "Author")
  - an `## Import target` that follows F6
  - an ID column wherever IDs are minted
- **`technical-design-doc`:**
  - T-table becomes `ID · Task · Scope · DoD · Depends on · Serves · Owner` (E3, plus
    Owner so SDM remediation tickets fit)
  - add `## External dependencies (DEP-n, referenced)`
  - add `## Alternatives considered` (link `decision-record`)
  - add `## Security & privacy`
  - add `## Open questions`
  - §Observability gets the R-2 engineering-metric line the tracker targeted but never
    added
- **`program-roadmap`:**
  - Milestones become `ID (MS-n) · Milestone · Target · Owning team · DoD · Source`
  - DEP gains `Blocks (MS-n)` and `Status`, with one DEP column set shared with
    `jira-epic-and-stories`
  - Program risks gain `Owner`, `Likelihood`, `Impact`
- **`test-plan-and-cases`:** add a `Serves` column; one exact set of layer names; empty
  layer = one row "none — reason".
- **`sprint-plan-and-capacity`:** `Sprint [CONFIRM: number]`; a `Total committed` row;
  an `Uncommitted capacity` line.
- **`scope-cut-and-tradeoffs`:** rebind to `decision-record.md` with an options table
  `Rank · Move · Item · Days freed · Customer value · Technical risk · Milestone/DEP impact`.
  Update `roles/sdm.md:70`.
- **`decision-record`:** bound by K3 / scope-cut (fixes E4).
- **The 12 schema-less skills (K1):** the reviewers sketched the implied columns for each.
  The fix pass should start from those sketches (available in the review transcripts;
  summarised per skill in §Skills below).

## F9 — Skill template and frontmatter

**Frontmatter today:** `name` is correct in all 20 (kebab-case, matches the folder,
≤ 64 chars). `description` is ≤ 1024 chars, but it is written as an imperative ("Draft…",
"Run…") with a generic "Use when…" clause and **no phrases a user would actually type**.
`role`, `status` and `created` are top-level keys.

**Proposed shape** `[CONFIRM: field list against the current Agent Skills spec before
adopting; reviewers recalled name / description / license / compatibility / metadata /
allowed-tools as the allowed top-level keys, unverified online]`:

```yaml
---
name: draft-prd
description: >-
  Drafts one Confluence-ready PRD from a problem statement and pasted evidence …
  Use when a PM says "write a PRD", "turn this problem into requirements", …
metadata:
  role: pmt
  status: built
  created: 2026-11-22
  output-schema: shared/output-schemas/confluence-prd-or-rfc.md
  import-target: Confluence — the PRD page
---
```

- `output-schema` is what F1's loader and L5's binding check read.
- No per-skill `version`: the kit versions as a whole. L11's stamp lives in the schema.
- `scripts/check-frontmatter.py` must learn `metadata:` nesting in the same change (today
  it works only by accident, because it strips indentation). U1's generated skills use the
  same frontmatter. This is **D21**.

**`skills/_TEMPLATE.md` changes:**

1. The description rule becomes: *third person; what one run produces **and** when to use
   it, with 3–5 phrases a user would type; ≤ 1024 chars.*
2. Remove "or the table rules in shared/system-conventions.md". A skill binds to a schema
   file, and a new skill adds its schema in the same change.
3. Mandatory preamble on clarifying questions: *"Ask up to 3, then draft with
   `[CONFIRM]`."* (Missing in 7 of 10 PMT/TPM skills and several SDM/SDE ones.) Questions
   ask for missing **inputs**, never for the skill's own analysis (scope-cut Q2/Q3,
   test-ideas Q2 and design Q2 hand the analysis to the user).
4. Mandatory **privacy step 0** when inputs can carry customer or personal data
   (discovery, survey, prioritize, status review, retro, ops health). Today no skill has
   one, despite `CONVENTIONS.md:67-68`.
5. Mandatory final pair, in fixed wording: **read-back pass** (skill checks + every number
   sourced or `[CONFIRM]`, ISO dates, owners named, registered prefixes) and **hand over**
   (emit ending with the Import-target block, answer, wait). Multi-run skills repeat the
   pair per run.
6. An **Output skeleton** section listing the tables and headers verbatim from the schema,
   so the fixture and the step text cannot drift. L2 tests it.
7. A **Boundaries** line naming the neighbouring skill it must not do (for example
   release-readiness vs `sde/deploy-plan-and-release`; prioritize-asks vs SDM effort).
8. **No numeric seeds in step text.** Examples like "cut tickets ≥ 50%", "< 30% below
   baseline after 8 weeks", "by Fri" or "15m" are copied into outputs. Use
   `[target]` / `[CONFIRM]` placeholders.
9. Move the leading HTML comment **below** the frontmatter (today `cp _TEMPLATE.md` fails
   `check-frontmatter.py`). Allow `planned | in-progress | built`. Either drop or enforce
   the `> **Status: built**` banner (no skill carries it).

### Proposed `description` for each skill

These are drafts from the reviewers, tightened. The owner edits before adoption.

| Skill | Proposed description |
|---|---|
| pmt/draft-prd | Drafts one Confluence-ready PRD from a problem statement and pasted evidence: problem and context with sourced counts, target users and their workaround, outcome goals, specific non-goals, user journeys, testable REQ-n requirements, edge cases, open questions, and rollout with the product metric — referencing the TPM roadmap for milestones, never asserting dates. Use when a PM says "write a PRD", "turn this problem into requirements", "spec this feature", or "what are the non-goals". |
| pmt/slice-mvp-and-stories | Slices an accepted PRD into one Jira-ready epic and vertically sliced stories: epic value and metric, an explicit MVP line, stories ordered by risk and value, each naming the REQ-n it serves, Given/When/Then acceptance criteria, sizes in the team's own scale, and dependencies referenced from the TPM roadmap's DEP-n. Use when a PM says "break this PRD into stories", "write user stories", "slice the MVP", "create the epic", or "write acceptance criteria". |
| pmt/define-success-metrics | Defines a numbered metrics block for one product outcome: a north-star metric with its denominator, up to three supporting metrics, product guardrails with thresholds, the instrumentation events each metric needs, and a dated post-launch decision rule — baselines and targets from the user or [CONFIRM]. Use when a PM asks "how do we measure success", "define KPIs / north star / guardrails", "what should we instrument", or a PRD's metrics section is empty. |
| pmt/customer-discovery-and-synthesis | Produces either a customer-discovery interview guide (decision, screening, past-behavior questions, no leading or hypothetical prompts) or a synthesis of pasted interview notes, transcripts or support threads into themes with counts, verbatim quotes, underlying needs and signal-vs-anecdote labels — one artifact per run. Use when a PM says "write an interview guide", "what should I ask customers", "synthesize these notes", or "find themes in this feedback". |
| pmt/survey-design | Produces either a survey instrument (one objective, audience and sampling plan with self-selection risk, typed questions each bias-checked, order, pre-written analysis plan) or a read-back of pasted results as counts, distributions and verbatim open-ends, never extrapolated beyond the sample — one artifact per run. Use when a PM says "design a survey", "check my survey for bias", or "summarize these survey results". |
| pmt/prioritize-asks | Turns a pile of asks (tickets, sales and exec requests, survey themes, interview needs) into a deduplicated, clustered list ranked on a stated framework — RICE by default or the org's own — with the basis for every factor shown, effort from SDM/SDE or [CONFIRM], and an explicit tail of what was not ranked and why. Use when a PM says "prioritize these requests", "rank the asks", "RICE score this", or "we have more asks than capacity". |
| tpm/program-roadmap-and-deps | Builds one program plan for a multi-team initiative: a milestones table with each owning team's own dates, the DEP-n cross-team dependency table with owners, needed-by dates and slack, the critical path with zero- or unknown-slack links flagged, and top program risks with early-warning signals; it owns the milestone and DEP-n IDs others reference. Use when a TPM says "build the roadmap", "map dependencies", "what is the critical path", or "sequence these teams". |
| tpm/risk-raid-and-mitigations | Drafts one RAID log: risks rated likelihood × impact on fixed scales with early-warning signals, mitigations, fallbacks and named owners; assumptions with who verifies them, how and by when; issues with next actions; and dependencies referenced from the roadmap's DEP-n. Use when a TPM says "RAID log", "risk register", "what could go wrong", or "list our assumptions". |
| tpm/release-readiness-check | Produces one go/no-go launch checklist: feature flags (default, ramp, removal date, both-states evidence), migration order and verification, alerts with thresholds, rollback steps copied from the design, smoke cases, support and comms, named sign-offs with dates, and a GO / NO-GO / GO-WITH-CONDITIONS recommendation for the user to ratify. Use when a TPM says "launch readiness", "go/no-go", "are we ready to ship", or a launch date is near. |
| tpm/program-status-review | Produces one bi-weekly or monthly program status report: every milestone, epic, dependency and open risk rated red/yellow/green against fixed definitions and the objective it rolls up to, each status backed by evidence from the pasted Jira export, deltas since the last review, and the decisions needed with owners and dates. Use when a TPM says "write the status report", "program review", "RYG update", or pastes a milestone export. |
| sdm/sprint-planning-and-capacity | Produces a sprint plan from real capacity: per-engineer net focus days (gross − PTO − meetings − on-call/support, every subtraction sourced), a carry-over / core / debt-buffer commitment that never exceeds net focus, and risks flagged with numbers. Use at sprint planning, or when an SDM asks "how much can we take this sprint", "what fits", or pastes a roster, PTO calendar and backlog. |
| sdm/scope-cut-and-tradeoffs | Produces ranked scope options — must-ship, defer, cut — when committed work exceeds capacity or a date is fixed, each costed on days freed, customer value, technical risk and milestone/DEP-n impact, ending in a decision the user makes. Use when a sprint or milestone does not fit, or an SDM asks "what do we cut", "we can't make the date", or "de-scope options". |
| sdm/standup-execution | Produces the day's standup log: a board-order round (today / blocker / carry-risk per in-flight item and assignee), a running blocker log with age, owner, next step and escalation past the team's threshold, and a parking lot. Use for a daily standup, or when an SDM pastes the board and yesterday's blockers and asks "run standup", "what's blocked", or "what will carry over". |
| sdm/sprint-retro | Produces a sprint retrospective from the last two sprints' pasted done-ticket exports — completion vs commitment, carry-over, reopen rate — with went-well / hurt / change items that each cite ticket keys, and T-n action items with owner, DoD and destination sprint. Use at sprint end, or when an SDM asks for a retro, "what went wrong last sprint", or "lessons from sprints N–M". |
| sdm/operational-health-review | Produces an operational health review from pasted evidence — recurring-bug clusters, toil hours, flaky-test failures, review turnaround — ranked by capacity stolen, with T-n remediation tickets (owner, DoD) for the next sprint's debt buffer. Use when an SDM asks for an ops review or toil audit, or says "what is eating our capacity", "on-call is burning us out", or "why are reviews slow". |
| sde/technical-design-and-breakdown | Produces a technical design grounded in pasted code: affected modules cited by file path and symbol or [CONFIRM], data-model and API contract changes, flow, failure modes each with a detection path, observability, ordered rollback, and Jira-ready T-n sub-tasks with DoD traced to REQ-n/US-n. Use when a PRD or story is accepted and an SDE asks for a design doc, RFC, architecture plan, or "break this into tasks". |
| sde/generate-test-ideas-and-cases | Produces a layered test plan: TC-n cases across unit, integration, contract/API, end-to-end/smoke and non-functional/failure-injection layers, each with preconditions, expected result and verification type, traced to REQ-n/AC-n and design failure modes, with coverage notes for what is not tested and why. Use when a design or story needs test cases or a QA checklist, or an SDE asks "what should we test". |
| sde/pr-plan-and-rollback-notes | Produces a GitHub pull-request description for a risky change: the REQ-n/T-n it serves, a merge-order checklist, verification commands with expected outputs, migration order, and rollback steps copied from the design including what rollback does not undo. Use when opening a PR that touches data, flags or contracts, or an SDE asks to "write the PR description" or "add rollback notes". |
| sde/design-and-code-reviews | Produces a review kit for one pull request: the author's pre-open gate (one concern, self-review, stranger-readable description, both flag states verified) and the reviewer's ordered pass with findings as file:line comments marked blocking or nit, ending in a verdict. Use when preparing a PR for review, pasting a diff to review, or asking "review this PR", "is this PR too big", or "what should a reviewer check". |
| sde/deploy-plan-and-release | Produces a deploy and release plan: deploy vs release split, ordered pre-deploy gates and migrations, a canary ladder with promote criteria, bake times and approvers, automatic-first rollback triggers per guardrail, a flag ledger with owner and removal date, and the on-call runbook order. Use when an SDE asks for a rollout or canary plan, a flag rollout, or "how do we ship this safely". |

## F10 — Skill body fixes (top items per skill)

| Skill | Fix |
|---|---|
| draft-prd | Remove the numeric seed at step 4; add a header-line step (Status · Owner · Reviewers); register G/EC/Q; condensed example → `412 [source: paste]`; consider an Assumptions/Risks section (schema change) |
| slice-mvp-and-stories | Add an "draw the MVP line" step; add the roadmap DEP table as an input with a `[CONFIRM]` fallback; tasks go in the story description as "needs:", never as rows; an "Order:" line above the table |
| define-success-metrics | Split product vs engineering guardrails (engineering → design §Observability); number metrics `M-n`; ask for the target, never propose it; one import target; give it a real schema (K1) |
| customer-discovery | F7 split; define "signal" (≥2 independent sources, concrete past episode, within the user's window); `TH-n`/`QT-n`; cite *The Mom Test* |
| survey-design | F7 split; pilot step; consent and data-use line; screeners first, other demographics last; type list "single-select / multi-select / rating scale / open text" |
| prioritize-asks | No-effort path: R×I×C pre-score, final rank pending effort; confidence floor that can actually fire; cite RICE (Intercom); `ASK-n` normalized-pile table; redaction reminder |
| program-roadmap-and-deps | Step 3 matches the schema columns; add a durations / ready-dates input; slack formula with `[CONFIRM]` fallback; `MS-n`; RACI cells listed per role |
| program-status-review | A named risk with no mitigation owner is **red**; a first-review path ("baseline review"); no "by Fri" seed; a real schema |
| release-readiness-check | Add a decision rule and verdict line (NO-GO while any blocking row is `[CONFIRM]`); a Verification (`TC-n`) section; inputs include the SDE PR, rollback and deploy plans; a stated boundary with deploy-plan |
| risk-raid-and-mitigations | `A-n`/`I-n`; reference DEP-n, don't mint; numeric sort H=3/M=2/L=1, ties by earliest signal; status, raised and review-by dates; settle Jira vs Confluence |
| sprint-planning-and-capacity | F2; a points→days rule (`[CONFIRM]` without history); "skip and continue" at the ceiling; buffer from interrupt history or `[CONFIRM]` |
| scope-cut-and-tradeoffs | Rebind (F8); a days-freed column and "package frees ≥ gap, states surplus"; a ranking key as an ordered tuple; questions ask for dependents and PMT's value order |
| standup-execution | Blocker-log table schema; team norms instead of hard-coded 15m / 1-day / 2m; R-n assignment goes to TPM; "per in-flight item, with assignee" |
| sprint-retro | RACI PMT I; three-table binding; read-back check "every ticket key appears in the paste"; reopen rate = reopens ÷ done |
| operational-health-review | Ask for hours/day and cost per event; unranked rows marked `[CONFIRM: cost input]`; separate the ticket DoD from the outcome signal; an Owner column (F8) |
| technical-design-and-breakdown | F8 schema sections; step 9 gains Serves and Owner; read-back adds "every T serves a REQ/US" |
| generate-test-ideas-and-cases | Verification-type whitelist `automated: <job> / manual: <steps> / review: <who>`; a negative shadow for every happy path, including contract; Serves column |
| pr-plan-and-rollback-notes | Merge order "migrations → code with its tests → flag wiring"; use `docs/GITHUB-TEMPLATES.md` headings as the binding; a TC-n verification table; the "Ask up to 3" preamble |
| design-and-code-reviews | F7; "open the PR only when you'd approve it yourself" (GitHub blocks self-approval); security joins correctness for auth/PII paths; drop the unsourced "1,000-line PR" claim |
| deploy-plan-and-release | Approver per promote step; on migrated deploys rollback triggers flip the flag, never auto-reverse the deploy; inputs add deploy window, freeze and comms; every threshold `[CONFIRM]` unless supplied |

## F11 — Remove numeric seeds from all steps and examples

Covered by F9 rule 8. Fix-pass list: draft-prd:46, define-success-metrics:47-48,
prioritize-asks:43, program-status-review:59, standup:39/52, design-and-code-reviews:40,
`roles/sdm.md:179` ("over 90%"), `shared/glossary-and-org.EXAMPLE.md:49`. The last one is
also wrong arithmetic: 15m daily standup = 1.25h/week, so "≈ 6h/week" does not add up.

## F12 — RACI and role files

- Fix `sprint-retro` to PMT **I**. Give `program-roadmap-and-deps` per-role cells.
- Fix the Produces↔Consumes mismatches:
  - PMT success metrics, synthesis and ranked asks → TPM / SDM Consumes
  - TPM RAID → PMT Consumes
  - TPM go/no-go and dependencies → SDE named as consumer
  - TPM status → SDM Consumes
  - SDM scope-cut → PMT / TPM Consumes
  - SDM standup → TPM Consumes
  - SDM retro → PMT (drop it, or make the RACI C)
  - SDE test matrix → "SDM" (not "SDM/QA")
  - SDE deploy plan → TPM Consumes
- Further role-file fixes:
  - `tpm.md:69` binds to `program-roadmap.md`
  - `sdm.md:37-38` uses "net focus **days**"
  - `pmt.md:75` drops the non-existent "post-launch review" skill
  - `tpm.md:49` "weekly status" → "per review cadence"
  - restore the dropped boundary lines in `tpm.md` / `sde.md` from `roles/_TEMPLATE.md:115-119`
- "Reviews in others' artifacts" should have exactly one row per **C** cell; drop the rows
  for I cells.
- `raci.md:36` vs `:43-45` define A two ways. Use: *A owns producing and recommends; the
  user ratifies.*
- "charter: the user decides everything" is cited by `raci.md:44` and every role legend,
  but **the charter has no such clause**. Add it to `WHAT-THIS-IS.md`'s contract (F13).
- Add a gate: L5's RACI-mirror check extends to the SKILL.md `## RACI row` cells, which
  would have caught the retro.

## F13 — Charter, conventions, agent files

- **One home for output rules:** `shared/system-conventions.md` (the file actually loaded).
  `CONVENTIONS.md:47-55` points to it. Today they drift: only one has "numbered within one
  artifact", only the other has "no collapsible sections".
- **`CONVENTIONS.md`:**
  - the layout lists `shared/destinations/`, the EXAMPLE glossary, `tests/`, `usage/`,
    `docs/`
  - the frontmatter spec covers skills and roles (not "every content file") and includes
    `description` (and `metadata` per D21)
  - `Versioning` per E9
  - :59-60 becomes "an artifact whose claims carry neither a cited input nor a `[CONFIRM]`
    is a defect" (checkable from the artifact alone)
- **`WHAT-THIS-IS.md`:**
  - :18-19 "every skill bound to a canonical schema" is true for 8/20; fix the wording
    until K1 lands
  - :50 "nothing … opened" → "no URL or network resource is fetched, clicked, opened or
    transmitted to" (today it literally forbids reading the kit's own files)
  - add the "user decides everything" clause
  - one definition of `built` that CONVENTIONS and CONTRIBUTING quote
- **`shared/system-conventions.md:3`** "load this file first" conflicts with AGENTS (charter
  first). AGENTS' load order should say: use the user's `my-org.md` if supplied, else the
  template; **never load the `.EXAMPLE` file**; name `output/` as the ignored directory;
  drop "all twenty are built".
- **`AGENTS.md:9`** "No code runs here" vs the CLI and tests. Reword: "No code runs in a
  session."

## F14 — Destination contracts

- `shared/destinations/README.md:10-18` still says "not yet instance-validated … G3
  upgrades these", above a ledger saying Observed. It also cites a CONVENTIONS version rule
  that doesn't exist. Rewrite it, and link the evidence cells to the run files.
- `jira.md`:
  - add "**not idempotent**: re-importing duplicates; set Issue Key to update" (X2 :99)
  - close the answered Priority question
  - remove the stale "until G3 observes" line
  - "Type" vs "Issue Type" mapping
  - inline code does not render in the Jira editor (X2 :128)
- `confluence.md`: tag bold, inline code and blockquote as doc-derived or observed per
  run; drop "when it ships" (REVIEWING-OUTPUT exists).
- `github.md`: PR-description paste is unobserved (only an issue was pasted); drop the
  dead "callout" rule and the strikethrough "kit element"; fix the CONVENTIONS misquote.

## F15 — Usage guides and prompt books

- **USER-GUIDE:**
  - lead with the one-paste path:
    `sdlc-squad prompt --role sdm --skill sprint-planning-and-capacity | pbcopy` (`| clip`
    on Windows, `| xclip -sel c` on Linux)
  - "nothing leaves your machine" → "the kit sends nothing; what you paste goes to the chat
    you choose"
  - `pipx install` (or a venv), because plain `pip` fails on externally-managed Pythons
  - "delete the `[PASTE: …]` line for the sample run"
  - Jira CSV "paste-verified" → "structure imports; field mapping is manual; re-import
    duplicates"
  - mark the repo-agent path "git clone only" (`.github/` isn't in the wheel)
  - merge the two quickstarts and the five privacy statements
- **One `my-org.md` rule everywhere:**
  - "paste your `my-org.md` **in place of** the template glossary" (recommended), or
    "after it; it overrides"
  - today it's "fill glossary-and-org.md" in `cli.py:51` and every prompt book, "right
    after" in the bundle header, and "in place of" in UPGRADING
  - U2's `--org` makes it mechanical
- **RELAY:**
  - the order is a loop, not a line: PMT → TPM → SDE (design / sizes) → SDM (commit) →
    SDE (tests / PR / deploy)
  - the Handoff block goes **after** the artifact, outside the pasted part (today it breaks
    "ends with Import target")
  - add the missing transitions (TPM→SDM RAID, TPM→SDE go/no-go, SDE→SDM tests, same-role
    chains)
  - mark SDM→SDE "team practice"
- **FEATURE-RELAY:**
  - hop 1→2 is PMT→PMT, not PMT→SDM
  - stories come before the roadmap that owns DEP-n; swap them or carry
    `[CONFIRM: DEP-n]`
  - show REQ → US → T → DEP continuity hop by hop
  - one timeline (M1 vs the 2026-12-15 freeze vs the RAID's "Dec-1")
  - name the squad
  - an unestimated item is "flagged and left uncommitted", not "blocks the plan"
- **Prompt books:**
  - split pmt §4 and §5 (F7)
  - add the missing required inputs: tpm §4 review date, owners and sign-off dates; sdm §3
    value order; sde §4 design doc; sde §5 flag platform
  - "G1", "FM" and "M1" follow F5
  - gloss RICE and the Mom Test
  - bundles header: "pip users: bundles ship pre-built; `make bundles` is for clones"
- `scripts/build-bundles.sh:17` runs `rm -rf "$out"` on any directory passed in. Refuse a
  non-bundles directory.

## F16 — Docs and root files

| File | Fix |
|---|---|
| README.md | "deterministic" → "schema-bound"; "nothing leaves your machine" → defer to SECURITY's data path; "a fully local model works" → "unverified; certify yours"; qualify "97 recorded checks" as the v0.1.0 run; add the destination caveats (Jira inline code, PR description unobserved); repair the layout tree (broken glyphs from `skills/` down; missing `roles/_TEMPLATE.md`, `shared/destinations/README.md`, the v0.1.2 run, `field-test/README.md` and `FINDINGS.md`) |
| PKG-README.md | "fill `glossary-and-org.md`" → `my-org.md`; mention `prompt`; turn plain paths into absolute links |
| CHANGELOG.md | Move `a52e3f7` / `8b9db88` to `[Unreleased]` → 0.1.3 `### Fixed`; one Added/Changed block per release; reorder 0.1.0 newest-first; move the 6f94eb8 test-log entry to 0.1.0; compare links; 13→14 defects; drop "bold" from the G3 claim; drop the "per CONVENTIONS" citation |
| ROADMAP.md | "Eighteen skeletons" → twelve, expanded to eighteen; 13→14 defects; the X2 "DONE at 4× scale" claim → real paste observed for 01 (all) and 02 (Confluence), PR-description paste open; "sixth" → "sixth and seventh" |
| UPGRADING.md | Replace the false "no schema, skill, or CLI behaviour changed" with the 0.1.2 schema-change list and "0.1.1 artifacts may not match"; bundles ship pre-built for pip users; drop stale plan language |
| EXTENDING.md | Path 2 must pass CI: add `make bundles && make gate`; list the hard-coded "20" sites to update (or make U7 do it); "delete the template's leading comment"; "schema changes are normally a minor" (0.1.2 was an exception) |
| CONTRIBUTING.md | `make gate` (not "one small test"); `built` = fixture + recorded run (charter), not "its ROADMAP ticket"; name the Markdown linter or drop "lint-clean" |
| SECURITY.md | Scope includes `sdlc_squad/`, the PyPI package, `usage/bundles/`, `field-test/`; drop "once built"; a supported-versions line |
| CODE_OF_CONDUCT.md | A reachable reporting channel `[CONFIRM: maintainer contact]` (a security advisory and "GitHub message" are not channels) |
| SUPPORT.md | Link TROUBLESHOOTING and the field-feedback and bug templates |
| docs/REVIEWING-OUTPUT.md | Add §2b schema checks (columns, prefixes, Import target, Detection ≠ `—`, stories-only + Serves, PRD references the roadmap, DEP-n from TPM); one tag syntax `[source: …]`; merge the duplicate fact/assumption sections |
| docs/ANTI-PATTERNS.md | Link rows 2–14 to run-log lines; rehome rows 15–16 (not from a permitted source); add the field-test failures T-1, T-3, T-5, R-1…R-4 |
| docs/EVIDENCE.md | Say "summary 13, notes 14" explicitly; add an X2 section |
| docs/TROUBLESHOOTING.md | F1 (the schema is not in the load today); §4 → §5 cross-ref at :59; line counts |
| docs/MODELS.md | The X2 runner model is unrecorded; one import-target form (the heading) |
| docs/LIMITATIONS.md | Jira inline code; PR-description paste unobserved; the run log does not record whether schemas were in the session, and the paste path is unevidenced; schema-less skills are unenforceable in a chat until K1 |
| docs/COMPANION-SKILLS.md | Source or `[CONFIRM]` the claims about another project ("most-installed", licence year, setup command, skill names) |
| docs/GITHUB-TEMPLATES.md | Add the Verification (commands + expected) and Migration-order sections the PR skill requires |
| docs/TOOLS.md, DESTINATION-PROFILES.md, START-HERE.md, EXAMPLES.md, EXPORTS.md | Minor: CSV-shaped wording; no internal jargon (`LOAD_ORDER`, "G3") in user docs; link skill names; drop padding lines; `pmt/` prefix |
| .github templates | New-skill: add a RACI row and a fixture sketch; bug report: add 0.1.2-era checks; PR template: a `make gate` and bundles-regenerated box |

## F17 — Field test

- **Status banner and stale claims:** the field-test reviewer supplied 25 exact
  replacement texts. Apply them as a dated Resolution layer (E5), not a rewrite. The key
  ones:
  - FINDINGS:3-4 "No fixes applied"
  - :99 "Nothing here is applied yet"
  - :80-81 "Handoff never emitted" (01 has six)
  - :204 "SDM contentless in all four"
  - :237 A-5
  - T-4 also recurs in 03 and 04, not only 01
- **Disclose the leakage (finding 10):** re-rate leakage **high** for 01, 03 and 04, and
  "not scoreable" for 02. Change the per-repo "from the problem alone" claims. P1's
  benchmark must use the cleaner inputs FINDINGS §4 item 13 already asked for (the
  originating issue or discussion).
- **Tracker truth:**
  - untick **A-10** (license `[CONFIRM]`s still open) and **F-5** (§3 and §7 not merged)
  - A-5 → partial (03/04 owner-reported)
  - define the F-, C- and N- IDs, which appear only in the plan
- **Sample fixes:**
  - 02 roadmap:19 dangling `US-5` → "blocks the Show history epic"
  - 01 stories DEP-1…4 renumber to the roadmap's (R-3 collision still in the sample)
  - 01 DEP-2 alpha/beta inconsistency
  - 01's synthetic roster vs RELAY cross-team "N/A" (mark it an explicit test-only
    exception)
  - detection paths in 02 and 03 designs are tests, not detection
  - unsourced specifics (04 roadmap "2021", 03 "2.x", 01 "two-week flake-free window", 04
    PRD non-goal)
  - broken per-repo table rows (02:34, 04:32)
- **Privacy:** `03-deno/answer-key.md:9` names a real maintainer's handle. Replace it with
  "a maintainer".
- **Regenerate or label:** either regenerate the 24 artifacts against the current schemas
  (the 0.1.2 plan :220-221 implied it), or add "predates the 0.1.2 schemas" to each
  findings file. P2's fresh-session re-run can be the regeneration for 02.

## F18 — Packaging and CI

- `pyproject.toml` package-data: `["kit/**/*.md", "kit/**/*.png", "kit/**/*.svg"]`. Today
  the README image is missing from the installed kit; drop the `*.sql` and redundant
  `fixture.md` globs.
- Add classifiers (Development Status, Python versions); `license = "MIT"` (PEP 639).
- sdist ships the Makefile but not `scripts/`, so `make gate` fails from the sdist.
  `graft scripts` or drop the Makefile.
- `checks.yml`: a tag push **and** a published release both fire release-pack, so it runs
  twice. Keep one. SHA-pin (E8).
- Merges with E8.

## F19 — Post-tag drift and the 0.1.3 changelog

PyPI 0.1.2 was built at `030fcdf`, and the tag is at `7b83ffd`. `a52e3f7` (the Confluence
retraction) and `8b9db88` came after. 0.1.3's CHANGELOG starts with:

```
### Fixed
- Confluence "styling loss" retracted — it was a PDF-export artifact
  (`tests/results/run-2026-11-25-x2-real-paste.md`); 0.1.2 on PyPI still carries the old claim.
```

## F20 — Status honesty until the re-runs land (D20)

The fixtures fail their own Checks, three 0.1.2-changed skills were never re-run, and the
paste path is unevidenced (F1). The kit's own rule ("a status without evidence is a
defect") applies. D20 decides how the README and frontmatter say so between now and the
F4/E2 re-runs.

## Fixtures: per-fixture fix list

| Fixture | Must change |
|---|---|
| pmt/draft-prd | Functional/Non-functional split; Rollout = product metric (412 baseline) + "milestones per roadmap", p95 → design; EC/Q/journey headers; `Q-1`; target, "90 days" and quotes → `[CONFIRM]` or into the input; Checks for T-4/R-1/R-2 |
| pmt/slice-mvp-and-stories | Epic `Field \| Value` table; `## Why`; stories header with Priority + Serves; delete the US-4 row; `## Dependencies` (DEP from roadmap); legend; Import target; Checks for T-5/R-3/R-4 |
| pmt/define-success-metrics | Guardrails per F10; CSAT threshold; anchored review date; `M-n`; event "carries" column and events for every metric; Import target |
| pmt/customer-discovery | Two run fixtures; no invented window or exclusions; theme names unquoted; quotes `[CONFIRM: verbatim]`; Import target |
| pmt/survey-design | Two run fixtures; construct-matched scale; non-leading Q3; response rate `[CONFIRM: invites]`; no fabricated distribution; analysis plan; exact quotes; Import target |
| pmt/prioritize-asks | 4 asks; E `[CONFIRM]` → pre-score; no invented reach or impact; the confidence floor fixed; normalized-pile table; Import target |
| tpm/program-roadmap-and-deps | `# Program plan —` title + status line; schema Milestones and DEP columns; no "Platform"; slack shown or `[CONFIRM]`; zero-slack only from dates; `## Program risks`; ISO; Import target |
| tpm/program-status-review | Review date after the evidence; Δ consistent with "green last review"; ask owner + ISO date; `R-1`; person owners; Import target |
| tpm/release-readiness-check | Ramp, migration order and rollback `[CONFIRM]` (not lifted from other fixtures); named abort caller; sign-off dates; thresholds; TC-n smoke; decision line; Import target |
| tpm/risk-raid-and-mitigations | ISO dates; `R-1`/`A-1`/`I-1`; mitigation "proposed [CONFIRM]"; split a risk+issue row to demonstrate the check; owners and by-when; Import target |
| sdm/sprint-planning-and-capacity | F2 |
| sdm/scope-cut-and-tradeoffs | Reconciled with the plan (a scenario that actually overflows); F8 options table with days freed; no invented numbers; Import target |
| sdm/standup-execution | Blocker-log table with yesterday's rows dispositioned; who/next/by; no "10:30"; ≥ vs > threshold consistent; ISO title date; Import target |
| sdm/sprint-retro | Consistent two-sprint window (weekday starts); ticket keys in the input; T-1/T-2; destination sprints; Sprint 13 carry-over dispositioned |
| sdm/operational-health-review | Cost per event `[CONFIRM]`; owners; T-2 bucket; hours → days with the h/day stated; a queue-depth measurement proposal |
| sde/technical-design-and-breakdown | Schema headings verbatim; status line; full paths + symbols; 0431 row and before/after; T-3..T-5 for migration, flag and event; Serves; invented outbox, dashboard, flag and 5-min → input or `[CONFIRM]` |
| sde/generate-test-ideas-and-cases | Self-contained input; `## Test matrix` with all six columns and the five fixed layers; no REQ-2; valid verification types; a negative contract case; load reconciled; Import target |
| sde/pr-plan-and-rollback-notes | One concern (one of the review fixture's three PRs); merge order; rollback copied verbatim from the design; TC-n verification table; no "47 passed"; no DEP-3; Import target |
| sde/design-and-code-reviews | Size norm `[CONFIRM]`; no invented nits, praise, TC-2 or design doc; findings table + verdict; CODEOWNERS `[CONFIRM]`; Import target |
| sde/deploy-plan-and-release | Ladder, bake, thresholds and removal date `[CONFIRM]`; flag-first rollback (never auto-reverse a migrated deploy); TC-n smoke; measurable promote criteria; Import target |

## Related

- [09](09-review-findings.md): the first-pass review (RV-1…RV-20) this one deepens
- [01](01-evidence-repair.md): E1/E2 are widened by F4 and F3
- [05](05-coverage.md) K1: the 12 schemas F8 and F10 feed
