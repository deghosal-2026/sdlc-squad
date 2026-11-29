# Limitations — what the kit does not do

Honesty is the product, so the limits are stated as plainly as the strengths. Every limit
below is paired with the mitigation the kit ships; where there is no mitigation yet, it says
so.

## On real material

In the [expanded field test](../tests/results/run-2026-11-29-v0.1.3-field-expanded.md), on a real
Kubernetes proposal the kit invented nothing and kept IDs consistent, but proposed almost no
design, and half its text was `[CONFIRM]` gaps. On rich synthetic input it caught 99.5 of 101
planted traps. Rules added after that run ("Propose, don't blank", "Ask once") have not been
re-run on the real material yet. No real team has used 0.1.3 on its own work.

## On a smaller model

In the [full run on Claude Haiku](../tests/results/run-2026-11-29-v0.1.3-full-haiku.md), 470 of
552 checks passed and 28 of 30 skills failed at least one, including 22 of the 24 built ones.
Failures include an ID that was not in the input, a freeze date left out and template text left
in the reply. A clean lint does not mean the content is right: read the artifact before using it.

## Enforcement is a prompt convention, not a program

The `[CONFIRM]` discipline and the schema binding live in **instructions**. A model that
ignores instructions can still invent a date or skip a marker — "zero `[CONFIRM]`s is a
defect" is a useful heuristic, not a guarantee. **Mitigation:** the reviewer's checklist
([`REVIEWING-OUTPUT.md`](REVIEWING-OUTPUT.md)) catches what the model misses, and the
[`ANTI-PATTERNS.md`](ANTI-PATTERNS.md) catalog names the failure modes. Since 0.1.3,
`scripts/lint-artifact.py` checks an artifact's **shape** deterministically (reply starts at
the title and ends at the Import target, table headers match the schema, ISO dates,
hyphenated IDs, well-formed `[CONFIRM]`, no HTML or emoji, no role title as owner). It cannot
judge truth: a plausible invented value in a cell passes it.

**Schema coverage.** 21 of the 30 skills bind to a schema file — 15 of the 24 built skills
and all 6 planned skills — and since 0.1.3 that schema is part of every
session load (load step 5). The other 9 declare `metadata.output-schema: none`:
their table shapes live only in the skill's own steps, so a chat session has no canonical
columns to hold them to yet.

## The relay is manual (copy-paste between sessions)

Running the loop PMT → TPM → SDM → SDE means pasting an artifact between single-role
sessions. The kit does not automate that hand-off, and an artifact is only as accurate as
what you paste in. **Mitigation:** session bundles and `sdlc-squad prompt` cut the load cost;
[`../usage/RELAY.md`](../usage/RELAY.md) and [`../usage/FEATURE-RELAY.md`](../usage/FEATURE-RELAY.md)
make the carry explicit.

## Destination fit is partly observed

Import behavior varies by instance. The observed/unobserved state is recorded in the
[`../shared/destinations/`](../shared/destinations/README.md) ledger. A GitHub issue body, the
Jira Cloud editor, the Jira CSV import, and a Confluence Cloud page have been pasted for real
(Nov 2026). The caveats those pastes found, and the paths still open:

- **Jira inline code arrives as plain text** — the editor keeps headings, bold, lists and
  tables but drops inline `code` formatting. Use a fenced block where code formatting matters.
- **A GitHub PR description paste is unobserved** — only an issue body was pasted, so the PR
  path (`sde/pr-plan-and-rollback-notes`) is doc-derived.
- **The Jira CSV maps fields by hand** — structure imports, but priority, size and
  dependency columns need mapping in the wizard, and a re-import **duplicates** the stories.
- Jira Data Center and Confluence's storage-format and code-block paths remain unvalidated.

**Mitigation:** the ledger marks each unobserved path `[CONFIRM]`; test against your own
instance first.

## Static artifacts drift from live systems

A sprint plan, RAID log, or design goes stale the moment scope shifts or someone takes
unplanned PTO. The kit drafts the artifact; it does not keep it in sync. **Mitigation:** the
revision path ([`TROUBLESHOOTING.md`](TROUBLESHOOTING.md) §5) and re-running the skill on
fresh exports; a diff-aware update mode is future work (0.2.0).

## One recorded runner, and the paste path is unevidenced

Each recorded run names its model ([`MODELS.md`](MODELS.md)). Before 0.1.3 the paste load did
not include the schema, so the v0.1.0 checks do not show the paste path. The 0.1.3 runs fed
each model the bundle (schema included) plus the fixture input, one fresh subagent per skill.
That is close to a paste session but is not a real chat product: no chat UI, no attachments,
no earlier turns. **Mitigation:**
the one-session self-check certifies *your* model, in *your* harness, before you trust it.

## Six skills are planned, not built

`uxd/design-flows-and-specs`, `uxd/plan-usability-test`, `sre/write-runbook-and-handoff`,
`sec/privacy-review`, `dat/design-experiment-and-readback` and `sde/record-decision` ship at
`metadata.status: planned`. None of the six passed every check in the
[full Haiku run](../tests/results/run-2026-11-29-v0.1.3-full-haiku.md), and the first five did not
in [round 2](../tests/results/run-2026-11-28-v0.1.3-r2.md) either. **Mitigation:** treat their output as a draft to
review with [`REVIEWING-OUTPUT.md`](REVIEWING-OUTPUT.md).

**The four newest built skills rest on one run.** `dat/instrumentation-and-dashboard-spec`,
`sec/threat-model-and-security-review`, `sre/define-slos-and-error-budgets` and
`sre/incident-postmortem` were promoted on one passing run each, on one model, before the
Handoff section was added to their schemas. None of the four passed every check in the later
[full Haiku run](../tests/results/run-2026-11-29-v0.1.3-full-haiku.md). **Mitigation:** review their output the same way.

## Most skills do not yet pass every check

The latest full run, on Claude Haiku, passed 470 of 552 checks, and 2 of 30 skills passed every
one ([`run-2026-11-29-v0.1.3-full-haiku`](../tests/results/run-2026-11-29-v0.1.3-full-haiku.md)).
The best run on `claude-opus-5-5`, before the Handoff section, passed 451 of 483, 12 of 29
([`round 2`](../tests/results/run-2026-11-28-v0.1.3-r2.md)). Each was one run per skill, scored
by model checkers; the owner spot-checked eight Haiku artifacts. Rules changed after the Haiku
run were rerun for the seven skills they target only
([`fix2-haiku`](../tests/results/run-2026-11-29-v0.1.3-fix2-haiku.md)). What failed in round 2 included an overdue
dependency rated Yellow, ID numbers that differ between one skill's output and the next
skill's fixture, and one arithmetic slip in a sample size. **Mitigation:** check statuses,
carried IDs and every calculation before importing.

An earlier run the same day found chat text around all 29 replies. After the reply-shape rule
the linter found none in the second run. A chat session can still ignore the rule, so paste
only from the artifact's `#` title to its Import target block.

## English only

The documentation is English. **Mitigation:** none yet — noted honestly rather than
promised.

## Related

- [`MODELS.md`](MODELS.md) — certify your model; the evidence-gated failure table
- [`TOOLS.md`](TOOLS.md) — supported vs. adaptable vs. never
- [`../shared/destinations/README.md`](../shared/destinations/README.md) — the validation ledger
