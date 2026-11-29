# 15 — Learnings log (living)

> **Status:** updated as 0.1.3 work lands. This is the source for writing about what the
> 0.1.3 review and fix pass taught. Each entry names **what was found**, **how it was
> found**, and the **evidence** a reader can check (a file, a commit, a recorded run). An
> article quotes these entries; it never adds claims they don't support. Field-test-specific
> findings stay in [`../../field-test/FINDINGS.md`](../../field-test/FINDINGS.md), which links
> here.

## How to read an entry

`L-n · date · area`. **Found:** the fact. **How:** who or what caught it. **Evidence:**
where to check it. **Fix:** the commit or plan item. **Lesson:** the general point, in one
or two sentences.

---

## The kit's own claims

**L-1 · 2026-11-28 · loading**
- **Found:** no paste session ever loaded the output schema. All 20 bundles and
  `sdlc-squad prompt` loaded conventions, glossary, role and skill, but not the
  schema that every skill said it was "bound to, verbatim".
- **How:** a docs reviewer noticed the load order omits `shared/output-schemas/`. I confirmed
  it with `grep "Canonical shape" usage/bundles/*`: 0 of 20.
- **Evidence:** `tests/results/run-2026-11-28-v0.1.3-baseline.md` §2.
- **Fix:** `c0ca34d` makes the schema load step 5.
- **Lesson:** a contract the model never sees is not a contract. Check what is actually in
  the context window, not what the instructions say is bound.

**L-2 · 2026-11-28 · evidence**
- **Found:** the recorded v0.1.0 run marked the sprint-planning fixture as passing
  "committed ≤ net focus (39.0d)", but the fixture's own rows sum to 43.0. The v0.1.1 log
  noticed this and deferred the fix. The WALKTHROUGH said 46.0, and the skill's own example
  disagreed with both.
- **How:** a reviewer re-added the rows by hand. I re-checked them.
- **Evidence:** `tests/sdm/sprint-planning-and-capacity/fixture.md` (pre-0.1.3);
  `tests/results/run-2026-11-22-v0.1.0.md:112`; `run-2026-11-23-v0.1.1.md:61-62`.
- **Fix:** the canonical story with sums checked by script (45.0), and F2/F4.
- **Lesson:** a kit that sells "arithmetic shown" needs arithmetic checked by a program. A
  pass recorded by the same model that did the sums proves nothing.

**L-3 · 2026-11-28 · evidence**
- **Found:** 15 of 20 fixtures had no `## Import target` block, which is contract point 5,
  yet all 20 were recorded as PASS. Several fixtures also contained facts their own Checks
  forbid: invented effort, ramps, Jira keys, and a retro window starting on a Saturday.
- **How:** two fixture reviewers; I verified with `grep -c "import target"` per file.
- **Evidence:** the pre-0.1.3 fixtures in git history (`2bbae29`); `docs/0.1.3-plans/11-full-review.md`
  §Fixtures.
- **Fix:** F4 rebuilt all 20 fixtures from one story.
- **Lesson:** a recorded run that stores no emitted artifact can only assert "Checks n/n".
  Store the output, or the record is a claim, not evidence.

**L-4 · 2026-11-28 · docs**
- **Found:** shipped documentation said false things:
  - `UPGRADING.md` told 0.1.2 users "no schema, skill, or CLI behaviour changed", when 0.1.2
    changed three schemas and three skills.
  - PyPI 0.1.2 still ships a Confluence "styling loss" claim retracted two commits after
    the tag.
  - "Nothing leaves your machine" is false for hosted chats.
- **How:** the docs reviewer compared claims to the git log and the run files.
- **Evidence:** `docs/UPGRADING.md` at `v0.1.2`; `git log v0.1.2..main`.
- **Fix:** F16 and F19 (CHANGELOG `### Fixed`).
- **Lesson:** release notes and upgrade guides drift fastest. Check them against the git log
  at release time.

**L-5 · 2026-11-28 · method**
- **Found:** the field test's "answer key held back" method didn't hold. Artifacts for 01,
  03 and 04 contain facts that exist only in the held-back answer keys, and 02's input *is*
  the decision.
- **How:** the field-test reviewer compared each artifact's facts with `input.md` and
  `answer-key.md`.
- **Evidence:** `field-test/FINDINGS.md` Resolution banner; per-repo READMEs.
- **Fix:** F17 disclosure. P1's benchmark must use the originating issue as input.
- **Lesson:** when one context sees both the input and the answer key, the test measures
  recall, not reasoning. Isolate them physically, not by instruction.

## Design and conventions

**L-6 · 2026-11-28 · ids**
- **Found:** `M-n` was defined as *metrics*, while four skills and the TPM role used it for
  *milestones*. Theme `T1` collided with task `T-n`, and survey `Q1` with open-question
  `Q-n`. `R-n` was minted by two artifacts, and the RAID minted `DEP-n`, which the roadmap
  claimed to own.
- **How:** multiple reviewers, independently.
- **Evidence:** `shared/system-conventions.md` before `19da7ca`.
- **Fix:** `19da7ca` adds a registry with "minted by / referenced by" columns.
- **Lesson:** an ID scheme needs an owner per prefix, not just a list of prefixes.

**L-7 · 2026-11-28 · conventions**
- **Found:** "one artifact, one import target" was contradicted by six of seven schemas and
  most skills.
- **How:** the roles/shared reviewer listed every Import block.
- **Fix:** `eaa124a` adopts "one primary target + one optional *Also:* line".
- **Lesson:** a rule the kit's own files break is a wish. Either enforce it or restate it to
  match practice.

**L-8 · 2026-11-28 · binding**
- **Found:** prose output bindings could not be parsed. Three skills mentioned the test-plan
  schema only for their `TC-n` row form, and loading that schema would have pushed the model
  to emit a test plan.
- **How:** while wiring the schema into the load (L-1), parsing "Output binding" sections
  gave wrong answers for 5 of 20 skills.
- **Fix:** a declared `metadata.output-schema` per skill (`c0ca34d`).
- **Lesson:** anything a program must act on belongs in a machine-readable field, not a
  sentence.

**L-9 · 2026-11-28 · frontmatter**
- **Found:** the new descriptions contain `: ` and double quotes. These are invalid as plain
  YAML scalars, so Agent Skills harnesses would reject them, even though the kit's own
  minimal parser coped.
- **How:** writing the descriptions; checked with PyYAML.
- **Fix:** quoted values plus a test that loads every frontmatter block as real YAML
  (`822e85b`).
- **Lesson:** test against the consumer's parser, not your own.

## Process: running the fix pass with AI agents

**L-10 · 2026-11-28 · verification**
- **Found:** an independent checker caught three blocking defects in a 20-skill rewrite done
  by four separate editing sessions:
  - a redaction step that would have pseudonymised the teammates who own the work;
  - a rule deleted with a pointer to a file that didn't contain it;
  - a missing CHANGELOG entry.
- **How:** the R3 protocol: a separate session given the files and the rules, not the
  authors' summaries.
- **Evidence:** commit `87b16d1` message.
- **Lesson:** "author ≠ checker" catches what authors' self-reports miss. Every author
  reported success.

**L-11 · 2026-11-28 · verification**
- **Found:** I repeated a reviewer's claim (that the v0.1.0 checks "ran in a repo-reading
  harness") in the CHANGELOG plan and in LIMITATIONS. The run log doesn't say that.
- **How:** a later editing session noticed the log's own wording and flagged it.
- **Evidence:** `tests/results/run-2026-11-22-v0.1.0.md:13`; corrected in
  `docs/LIMITATIONS.md`.
- **Lesson:** a reviewer's summary is a lead, not a source. Quote the primary record.

**L-12 · 2026-11-28 · verification**
- **Found:** reviewers disagreed on counts: 9 vs 8 schema-bound skills, and 11 vs 12
  schema-less ones. The files decided each time.
- **How:** recounting with a script.
- **Lesson:** every count in a review or a README should be recomputed from the tree, never
  carried over.

**L-13 · 2026-11-28 · fixtures**
- **Found:** "invent nothing" applied strictly to thin source material produces fixtures
  that are mostly `[CONFIRM]`. They test the refusal to invent but not the skill's logic
  (slack, yellow vs red, scores). Editors either invented supporting facts (disclosed) or
  left the logic unexercised.
- **How:** two of the four fixture editors reported it.
- **Fix:** a single canonical story with a "supporting evidence" section
  (`14-canonical-story.md`). New facts go there first, so fixtures stay consistent and
  sourced.
- **Lesson:** synthetic test data needs one authored source of truth, rich enough to
  exercise every rule.

## Tooling and packaging

**L-14 · 2026-11-28 · cli**
- **Found:** in a source checkout, `sdlc-squad prompt` served a stale `make sync` build copy
  (`sdlc_squad/kit/`) instead of the live files.
- **How:** testing the new schema step showed 0 schema matches on output that should have
  had one.
- **Fix:** `c0ca34d` makes the source checkout always win.
- **Lesson:** test the actual command output, not the function in isolation.

**L-15 · 2026-11-28 · packaging**
- **Found:** after dropping `field-test/` and the plans from `make sync`, the wheel still
  shipped them. `rsync --delete` does not remove top-level directories that are no longer in
  its source list.
- **How:** inspecting the built wheel's file list instead of trusting the Makefile.
- **Fix:** `2ee97c7` regenerates the copy from scratch.
- **Lesson:** verify the artifact, not the recipe.

**L-16 · 2026-11-28 · fixtures**
- **Found:** after the canonical page gained a "supporting evidence" section (people, dates,
  ratings, interview notes, survey results), the redone fixtures exercise the skills' logic:
  - DEP-1 slack computed (3 days), with DEP-2 flagged as unknown slack;
  - status deltas such as yellow → red;
  - a numeric RAID sort (9 before 6);
  - RICE pre-scores (1,977.6 and 15.0);
  - survey cross-tabs (58 of 96 vs 18 of 41).

  One rule is still unexercised: no canonical risk lacks an early-warning signal.
- **How:** the TPM and PMT fixture editors re-ran against the richer page; every sum was
  re-verified by script.
- **Evidence:** `tests/tpm/*/fixture.md`, `tests/pmt/*/fixture.md`; `14-canonical-story.md`
  §Supporting evidence.
- **Lesson:** a test fixture proves a rule only if its input gives the rule something to
  decide. Write the data first, then the expected outputs.

**L-17 · 2026-11-28 · docs**
- **Found:** the START-HERE and EXAMPLES tables listed two or three destinations per skill,
  contradicting the one-primary-target rule the skills had just adopted.
- **How:** the docs editor flagged it as outside its brief.
- **Fix:** both tables are regenerated from each skill's own `## Import target` line by
  script (commit `48a8468`).
- **Lesson:** a summary table that restates per-file facts should be derived from those files,
  or it will drift the next time they change.

**L-18 · 2026-11-28 · process**
- **Found:** running several editing sessions at once worked only because each owned a
  disjoint set of files.
- **How:** commits staged only one item's own paths, so each plan step stayed a separate,
  revertible commit even with other work uncommitted in the tree (`2ee97c7`, `2e8bd53`,
  `48a8468`, `cd58f8c`).
- **Lesson:** split parallel AI work by file ownership, not by topic, and commit by path.

**L-19 · 2026-11-28 · fixtures**
- **Found:** every fixture passed its own checks, but the set contradicted itself:
  - the standup blocked US-1 on Checkout's events, which the roadmap fixture shows shipped on
    2026-12-04;
  - the retro marked US-1 done while the status review showed its dependency not started.
- **How:** an independent checker read all 20 fixtures together against the canonical page.
- **Evidence:** [16](16-fixture-check.md).
- **Fix:** the canonical page was made consistent first (US-1 carries; the blocker is DEP-2);
  fixtures follow.
- **Lesson:** per-file checks cannot see cross-file contradictions. A shared story needs a
  check that reads it whole.

**L-20 · 2026-11-28 · fixtures**
- **Found:** a second independent check, after the first check's items were fixed, found six
  new defects of one kind: an editor turned an unknown into a fact while copying or
  inferring. Examples:
  - a pasted test row dropped its `[CONFIRM: flag-off behavior]` and asserted "prior
    behavior";
  - a blocker owner was taken from the ticket's assignee;
  - a critical path gained an MS-2 → MS-3 edge that no input gives;
  - an event trigger appeared that no input describes.
- **How:** a fresh checker given the files, not the editors' reports. All four editors had
  reported that nothing was invented.
- **Evidence:** [16](16-fixture-check.md) §Second check.
- **Fix:** each fact reverted to `[CONFIRM]`, or recorded on the canonical page (Derived IDs
  (PMT)), in the F4 commit.
- **Lesson:** invention hides in copies and in "obvious" inferences, not in new content. Check
  that every `[CONFIRM]` in a source survives every downstream paste.

**L-21 · 2026-11-28 · process**
- **Found:** my own script, which added the new RACI and review rows to the four existing role
  files, appended them after the paragraph that follows each table instead of inside the
  table. The mirror test still passed, because it reads every line that starts with `|`. In
  rendered Markdown, though, the rows became a broken second table.
- **How:** the four role editors, working in parallel, each reported it independently as
  something outside their brief. No test caught it.
- **Evidence:** this step's commit; the fix moved the rows back inside each table.
- **Lesson:** a structural test that parses loosely passes broken output. The orchestrator's
  own edits need the same independent check as any editor's.

**L-22 · 2026-11-28 · fixtures**
- **Found:** four editors each added story facts their fixtures needed. Each set was
  consistent with itself, but two did not fit together: SRE's 1.2M route requests in 28 days
  next to DAT's 18,000 order-tracking page visits a month.
- **How:** reading the four proposals together before merging them into the canonical page.
- **Fix:** editors wrote proposals to separate files, and one merge step reconciled them (here,
  by naming the route's callers: the web page and the mobile app's order screen).
- **Lesson:** when parallel authors extend a shared story, they propose and one person merges.
  Plausibility across sections is a check of its own.

## The first stored run (F3, 2026-11-28)

**L-23 · 2026-11-28 · output**
- **Found:** all 29 replies wrapped the artifact in chat text (reminders, assumed answers,
  questions before it; read-backs and next steps after it, in 14 of 29). Every skill says "one
  artifact, ending with its Import target", yet no run obeyed it.
- **How:** checkers flagged it per role; the orchestrator confirmed it by script over the 29
  stored replies.
- **Evidence:** `tests/results/run-2026-11-28-v0.1.3.md` §Method, §What failed.
- **Lesson:** a model's helpfulness habits beat a per-skill format rule. Paste-clean output needs
  a rule at the top of the load, plus a test that the reply begins at the title and ends at the
  Import target.

**L-24 · 2026-11-28 · honesty**
- **Found:** across all eight roles, runs filled `[CONFIRM]` cells with plausible authored text:
  inferred owners, HTTP 200, environments, event properties, "the purge cannot be undone". Fields
  meant to be copied verbatim (the Import target, the design's rollback) got small edits.
- **How:** eight independent checkers, one per role, found the same two patterns separately.
- **Evidence:** the per-skill sheets under `tests/results/run-2026-11-28-v0.1.3/checks/`.
- **Lesson:** "invent nothing" fails at the edges, not the core. Numbers were all correct, but
  the gaps around them got filled. Test what the model was not told, not just what it was told.

**L-25 · 2026-11-28 · dates**
- **Found:** 5 of 29 replies stamped "Last updated: 2026-11-28", the run date, where no input
  gives a date.
- **How:** checkers flagged it; confirmed by grep over the stored replies.
- **Root cause, found in the fix pass:** three skills' own header lines said "Last updated
  (ISO date of the run)". The kit told the model to stamp the run date, then its fixtures
  marked that as invention.
- **Lesson:** a model knows today's date and treats it as a fact, and a template can quietly
  tell it to. Before blaming the model, grep the instructions for the behaviour.

**L-26 · 2026-11-28 · fixtures**
- **Found:** five fixture checks failed correct or reasonable runs: a pinned sample size from
  rounded z-values, pinned row counts, a check that the input cannot satisfy, and a check that
  contradicts the skill's own example.
- **How:** the checkers separated "the run broke the rule" from "the check pins a value".
- **Evidence:** run record §Fixture defects.
- **Lesson:** a check should state a rule ("rounded up from the formula shown"), not a literal
  answer. Two independent fixture reviews missed this; only a real run exposed it.

**L-27 · 2026-11-28 · relay**
- **Found:** downstream fixtures copy derived IDs (FM-n, T-n, TC-n, M-n, REQ-n) from the
  upstream fixture's *expected* artifact, but real runs number them differently (M-3 became
  M-5, REQ-2 became REQ-4, TC-6 became TC-8). A relay of real runs would not match the
  downstream fixtures.
- **How:** the SDE and PMT checkers compared numbering across artifacts.
- **Lesson:** a chain of fixtures tests each hop against an ideal predecessor. To test the
  relay itself, feed hop n the stored output of hop n−1.

**L-28 · 2026-11-28 · method**
- **Found:** isolation was by instruction only. Each runner could have read the repo,
  including the expected answers.
- **How:** stated in the run record; each runner's tool log shows exactly 2 calls (read
  packet, write reply), which is the evidence it did not.
- **Lesson:** when isolation cannot be physical, record the evidence that it held (here, the
  tool-call count), and say so in the run record rather than claiming isolation.

## Round 2 (after the fix pass, 2026-11-28)

**L-29 · 2026-11-28 · fix pass**
- **Found:** a reply-shape rule plus one rule sentence per failing skill raised the score from
  420/488 (86.1%) to 451/483 (93.4%), and full passes from 2 to 12 of 29. Chat text around the
  artifact went from 29 of 29 replies to 0, and the run date from 5 to 0.
- **How:** the same fresh-runner and fresh-checker method, plus the linter over the replies.
- **Evidence:** `tests/results/run-2026-11-28-v0.1.3-r2.md`.
- **Lesson:** one rule placed at the top of the load fixed what 29 per-skill rules had not. Put
  output-shape rules where every skill inherits them.

**L-30 · 2026-11-28 · over-correction**
- **Found:** the fix for "R-2 re-rated Red" said a named risk with an open mitigation stays
  Yellow. The next run applied it to a dependency and a milestone, which should have been Red.
- **How:** the round-2 TPM checker.
- **Lesson:** a rule written to fix one failure is read as broadly as its words allow. Scope
  every fix rule to the ID kind it is about (`R-n`), and re-run to see what it broke.

**L-31 · 2026-11-28 · tooling**
- **Found:** the linter's schema-header rule never read the bound schema. A dictionary lookup
  went one level too deep, so the rule checked headers only against each skill's own skeleton.
  The linter's own tests passed, because skeleton and schema headers matched.
- **How:** an editor adding three new schemas noticed it while reading the linter.
- **Fix:** the lookup handles the map `skill_meta` returns.
- **Lesson:** a check that passes because two sources agree has not been shown to read either
  of them. Seed a case where only the second source has the right answer.

**L-32 · 2026-11-28 · tooling (25a–25d, 23a)**
- **Found:** the brief and the plan disagreed in three places. U11 `pack` is a code-excerpt
  packer in the spec, not "write the assembled prompt to a file". The tracker names
  `stories-to-csv.py` and `roadmap-to-ics.py`, and the brief named other files. Row 23a puts
  calc tests in `tests/calc/`, and the brief said `tests/cli/`.
- **How:** reading `04-distribution.md` U11/U12 and tracker rows 25b–25d before writing code.
- **Fix:** built `pack` per the spec and used the tracker's script names. Kept the tests in
  `tests/cli/` as briefed. All three choices are reported for the owner to confirm.
- **Lesson:** when a brief paraphrases a spec, the spec wins. Report the gap, don't pick silently.

**L-33 · 2026-11-28 · tooling**
- **Found:** `pack` depends on L10's scrubber, which does not exist yet. A `docs/CLI.md` page
  would fail `test_docs_index.py` unless `docs/README.md` (another editor's file) listed it.
  Shared-tree edits also made `check-bundles` stale, so `make gate` was red for reasons outside
  this change.
- **Fix:** a minimal secrets-only `sdlc_squad/scrub.py` for L10 to absorb; the doc is
  `usage/CLI.md`; bundles are left for whoever owns them (`make bundles` once edits settle).
- **Lesson:** with parallel editors, check which gate rules touch files you don't own before
  you choose a path. A red gate needs its cause named, not "fixed" in someone else's file.

**L-34 · 2026-11-28 · process**
- **Found:** the commit (asked for mid-run) was blocked by the permission classifier. The
  CHANGELOG entry was in the same blocked command, so it was lost too.
- **Lesson:** put file edits and the commit in separate steps, so a blocked commit doesn't
  take the edits with it.

**L-35 · 2026-11-29 · skills vs fixtures**
- **Found:** four round-2 failures were the skill and its fixture check asking for different
  things (absent-tests file reference; a hurt row with no ticket; the flag-off AC; a task
  with no `US-n`/`REQ-n` to serve).
- **How:** the round-2 checkers named the skill step each failing output had followed
  (`tests/results/run-2026-11-28-v0.1.3-r2/checks/`).
- **Fix:** each pair now says one thing. Two skills moved (design review, MVP slicing), two
  fixture checks moved (retro, technical design). Not re-run.
- **Lesson:** a failed check is not always a failed output. Read the skill step beside the
  check before editing either.

**L-36 · 2026-11-29 · verification**
- **Found:** a rule added to the runbook skill the same morning contradicted that skill's
  expected artifact, and `make gate` stayed green.
- **How:** reading each new rule beside the fixture it governs, when asked to verify.
- **Fix:** the fixture's step cells now read `[CONFIRM: order]`.
- **Lesson:** the gate checks shape, not whether a rule and its fixture agree. After adding a
  rule, read the expected artifact under it before committing.

**L-37 · 2026-11-29 · verification**
- **Found:** of seven fixes checked before and after, four changed the output. For the other
  three the "before" side was already right, because the failure had been seen on a different
  model (`claude-opus-5-5`; the check used Haiku). A scorer bug also marked one correct
  answer wrong (it read "10,794.8" as a second sample size).
- **How:** `tests/results/run-2026-11-29-v0.1.3-fix-verify.md`; reading the text behind each
  score.
- **Fix:** the three are recorded as "not shown", not "verified"; the scorer ignores decimals.
- **Lesson:** run the "before" side. Without it, three unproven fixes would have counted as
  passes. Verify on the model that showed the failure, and read what a scorer scores.

**L-38 · 2026-11-29 · cost**
- **Found:** 14 Haiku verification runs used 951,314 subagent tokens, about 60k to 74k each,
  for packets of roughly 32 to 39 KB with two tool calls apiece. The estimate given before
  the larger-model option was "a few hundred thousand" for six runs.
- **How:** the token count in each run's completion notice.
- **Fix:** none yet. A run through the API, without an agent around it, would be the thing to
  measure next (not tried).
- **Lesson:** price a verification by agent runs, not by packet size, and say the number
  before launching.

**L-39 · 2026-11-29 · verification**
- **Found:** the same packet to the same model gave three different results: one reply refused
  to compute a sample size, two computed it, with two different formulas (10,793 and 10,796).
- **How:** two extra samples after the first one looked like a regression
  (`tests/results/run-2026-11-29-v0.1.3-fix-verify/`).
- **Fix:** recorded as "2 of 3"; no skill change on one sample.
- **Lesson:** one bad sample is not a regression and one good sample is not a pass. Re-sample
  before editing the skill.

**L-40 · 2026-11-29 · method**
- **Found:** a before/after script read the "after" bundle from `HEAD` while fixes were still
  being committed, so later samples would have used a different bundle from earlier ones.
- **How:** noticed when a second fix needed committing mid-run.
- **Fix:** stopped the run, pinned both sides to commit hashes, and stored packet hashes in
  the run manifest.
- **Lesson:** pin every input of a comparison to a hash before the first sample.

**L-41 · 2026-11-29 · tooling (L4)**
- **Found:** the ledger's first version scanned line by line and missed a `[CONFIRM: …]` that
  wraps onto a second line in `field-test/01-kubernetes/README.md`. The planned acceptance
  (`grep -c`) counts lines, so it would not have noticed either.
- **How:** the test compares against a whole-text match count, not `grep -c`.
- **Fix:** the ledger matches over the whole text.
- **Lesson:** an acceptance command that shares the tool's blind spot proves nothing.

**L-42 · 2026-11-29 · design (L10)**
- **Found:** the plan put the scrubber's customer-name deny-list in a `my-org.md` slot. Users
  paste `my-org.md` into chat sessions, so the list of names to keep out of the model would
  have been sent to it.
- **How:** reading the load order before adding the slot.
- **Fix:** the deny-list is a separate file (`--deny`), and the docs say to keep it out of
  `my-org.md`. A departure from the plan for the owner to confirm.
- **Lesson:** check where a config file travels before putting sensitive values in it.

**L-43 · 2026-11-29 · evidence (full run)**
- **Found:** on Claude Haiku, 470 of 552 checks passed but only 2 of 30 skills passed every
  check. The version stamp held 30 of 30 and lint was clean on 27.
- **How:** one run per skill, graded by three independent subagents
  (`tests/results/run-2026-11-29-v0.1.3-full-haiku.md`).
- **Fix:** none yet; recorded.
- **Lesson:** a clean lint is not a passing artifact. The shape rules held far better than the
  content rules.

**L-44 · 2026-11-29 · method (grading)**
- **Found:** two grader summaries said more than the artifacts did (a threshold "missing" that
  was in the next row; owner names "replaced" that were still there in parentheses).
- **How:** the serious claims were opened against the artifacts before being written down.
- **Fix:** the run record states what the files show.
- **Lesson:** a grader's one-line summary is a lead, like any reviewer's.

**L-45 · 2026-11-29 · method (my own check)**
- **Found:** I recorded "TC-6 and TC-7 are not in the input" as a confirmed failure of the code
  review. The input lists verification as "TC-1..TC-5, TC-8, TC-9"; the model named the gap.
- **How:** the rerun produced the same finding, so I opened the input line itself.
- **Fix:** removed from the confirmed-failures table; the run record says the grader and I were
  wrong. The new ID rule allows naming a gap in a listed range.
- **Lesson:** `grep` for a literal ID misses ranges. Read the input line, not a search count,
  before calling something invented.

**L-46 · 2026-11-29 · process**
- **Found:** the owner felt stuck ("linter hell"): lint and gate ran between every step, and
  progress was reported in fragments.
- **Fix:** lint runs go to a Haiku subagent; the gate runs once per commit; fixes are made in one
  pass and rerun once.
- **Lesson:** checks are for the end of a step, not for between every edit.

**L-47 · 2026-11-29 · evidence (fix pass 2)**
- **Found:** all six real failures from the full run changed after one short rule each, on the
  same Haiku model and input.
- **How:** seven reruns, each checked for its one target behaviour
  (`tests/results/run-2026-11-29-v0.1.3-fix2-haiku.md`).
- **Lesson:** small models follow a rule that names the exact case ("reverse a migration, purge
  a cache"); they skip a rule that only implies it.

**L-48 · 2026-11-29 · release (security scan)**
- **Found:** gitleaks flagged `api_key = '…'` in `tests/cli/test_pack.py:56`. It is the fake key
  the pack secret-gate test plants to prove `pack` refuses secrets; the test is doing its job.
- **How:** `make security` at release time; the finding was read (redacted) before acting.
- **Fix:** a `.gitleaksignore` entry by fingerprint, with a comment saying why. The test value
  was left untouched.
- **Lesson:** a secret scanner and a secret-refusal test will always meet. Allowlist the one
  finding by fingerprint, never by rule or by path, so a real key in that file is still caught.

**L-49 · 2026-11-29 · process (commit)**
- **Found:** a script that wrote the fix-pass record, CHANGELOG entry and learnings stopped at
  the CHANGELOG edit (the heading it matched appears twice). The commit ran anyway, without the
  CHANGELOG entry the repo requires in the same commit.
- **How:** the script's traceback was in the same output as the commit hash.
- **Fix:** amended the local, unpushed commit with the entry.
- **Lesson:** chain the commit on the script's success (`&&`), not after it (`;`).

**L-50 · 2026-11-29 · method (my own check)**
- **Found:** my stamp check reported 5 of 7 reruns with no stamp. All 7 had it; the replies put a
  blank line after the title, and the check read line 2 literally.
- **How:** rechecked on the second non-blank line, as the full-run check did, before reporting.
- **Lesson:** a quick recheck should reuse the original check, not a shortened copy of it.

**L-51 · 2026-11-29 · evidence (pre-release review)**
- **Found:** four independent Sonnet reviewers found about 35 real defects after the gate was
  green and the release was built: three fixtures and one skill without the `## Handoff` the
  kit says every artifact has; guides saying "all twenty are built" and listing four of eight
  prompt books; FEATURE-RELAY's Handoff in the wrong shape and place; MODELS and LIMITATIONS
  naming the wrong model and run; fixtures contradicting their own skills (draft-prd REQ count,
  sprint-planning commitment, a met milestone read `closed`).
- **How:** each reviewer had one narrow scope and was told to quote the primary record; every
  finding was opened against the files before it was fixed. One reviewer claim (a CHANGELOG
  count in a dated entry) was not verified and was left as it was.
- **Fix:** all verified findings fixed in one commit.
- **Lesson:** the gate checks shape, so a green gate says nothing about whether a sentence is
  still true. Docs drift every time a count or status changes; review them as a reader before
  each release, not only by script.

**L-52 · 2026-11-29 · product (the main finding)**
- **Found:** on real material (Kubernetes KEP-1287) the kit invented nothing and carried IDs, but
  did no design work and turned about half the output into repeated `[CONFIRM]` gaps. Judge: "for
  a team starting from a KEP motivation section it saves little and reads as a questionnaire."
  On rich synthetic input it caught 99.5 of 101 planted traps.
- **How:** the field test extended to 32 skill runs with fresh sessions and held-back answer
  keys (`tests/results/run-2026-11-29-v0.1.3-field-expanded.md`), after the owner asked whether any
  real scenario had been tested. None had in 0.1.3.
- **Fix:** "Propose, don't blank": proposals labelled `Proposed:`; `[CONFIRM]` for facts only;
  "Ask once" for gaps.
- **Lesson:** "never invent" protects facts, not thinking. A rule that forbids guessing a date
  must not also forbid proposing a design. A day of lint and fixture grading found none of this;
  one real input did.

**L-53 · 2026-11-29 · evidence (final field test)**
- **Found:** after "Propose, don't blank" and nine skill fixes, 5 of 6 Kubernetes rewrites became
  light edits on the first rerun; the last three misses (instrumentation shape, unlabelled design
  behaviour, unlabelled metric guardrails, invented scope-cut timing) each closed with one rule.
  All 30 skills work as claimed on one judged run; synthetic 101/101 traps.
- **How:** reruns on the same real and synthetic inputs, judged against held-back answer keys.
- **Lesson:** each remaining failure was a rule that named the general case but not the exact
  one the model hit. The judge's quote of the failing line was the whole fix spec.

**L-54 · 2026-11-29 · packaging**
- **Found:** a clean `pip install` of the checkout showed 7 skills `planned` and "24 built": it
  shipped the gitignored `sdlc_squad/kit/` copy, last synced hours earlier. The gate was green.
- **How:** a newcomer test that installed and ran the CLI instead of reading the repo.
- **Fix:** `make check-sync` in the gate fails when the copy is stale.
- **Lesson:** test what the user installs, not the source tree.

**L-55 · 2026-11-29 · relay (closes L-27)**
- **Found:** L-27 said a chain of fixtures tests each hop against an ideal predecessor, not the
  relay. The Kubernetes field test ran the relay for real: 15 skills, each fed the previous
  skills' stored outputs.
- **How:** `field-test/01-kubernetes/run-0.1.3/` and `run-0.1.3b/`; judges checked ID carry-over
  hop to hop (`JUDGE.md`, `JUDGE-final.md`).
- **Fix:** first chain lost `US-n`, `M-n` and `EV-n` in the design; the design skill now carries
  them (Serves). On the rerun, release readiness caught a `DEP-n` mismatch between a roadmap and a
  design from different runs and flagged it as blocking — the relay check working.
- **Lesson:** test the relay by running it; fixtures stay per-hop tests by design.

**L-56 · 2026-11-29 · evidence (closes L-43)**
- **Found:** with the same rules and inputs, Claude Haiku passed 25 of 30 skills on real and
  synthetic material, against 2 of 30 on the earlier fixture run. Its 5 misses were new ones, not
  Sonnet's; each closed with one rule and passed on one rerun.
- **How:** `tests/results/run-2026-11-29-v0.1.3-field-haiku.md`, Sonnet judges with answer keys.
- **Lesson:** the small model finds the rules that are only implied (a formula left unnamed, a
  scope rule read too widely). Run the small model; its failures are the cheapest rule audit.

**Owner decisions, 2026-11-29.** L-42: the deny-list stays a separate file (`--deny`), not a
`my-org.md` slot — approved. L-32: `pack` per the spec, the tracker's script names, and the
test locations — approved. L-16 (a fixture risk with no early-warning signal) and L-38 (token
cost outside the agent harness) move to the next release.

**L-57 · 2026-11-29 · release**
- **Found:** the release went out with `git push origin vfeat-0.1.3:main`, which updated GitHub's
  `main` but left the local checkout on the feature branch and the local `main` stale. The owner
  had to ask "are we on main?" three times before it was clear.
- **Also:** the release-time gitleaks scan flagged the scrubber tests' own fake keys (as in L-48);
  allowlisted by fingerprint. Release: tag `v0.1.3`, GitHub release, PyPI 0.1.3, verified by a
  clean `pip install` from PyPI; feature branch deleted after merge.
- **Lesson:** after releasing, check out `main`, sync it, and say where the checkout is. Once the
  owner approves a known list of release steps, run them through; one ask per step stalls it.

**L-58 · 2026-11-29 · process (what the day showed)**
- **Found:** most of the day's tokens went to lint, fixture grading and reruns on the kit's own
  story; none of it found the main product gap. One real input (Kubernetes) did, in one chain.
- **Lesson:** start a release check with real material and a judge holding an answer key; use
  lint and fixtures only for shape. Report in short answers; the owner asked for yes/no.
