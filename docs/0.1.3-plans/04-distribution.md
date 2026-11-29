# 04 — Usage & distribution: cut the paste, meet the tools people use

> **Status (2026-11-28):** planned, not started. Master table: [`README`](README.md).

Today the main path is "paste four files in order" or one generated bundle. Every tool in
the landscape installs natively into the agent: Spec Kit's slash commands, OpenSpec's CLI
and slash commands, Agent OS, GSD and BMAD via `npx`, and Agent Skills via `npx skills add`
([08](08-landscape-delta.md)). That gap is the kit's biggest adoption ceiling. The kit's
differentiators still hold in every format below: `[CONFIRM]`, schemas, RACI, import
targets, and recorded runs.

## U1 — Native Agent Skills / plugin export (reopens G4, D11)

G4 was declined on 2026-11-23 ("distribution stays GitHub + PyPI"). The landscape has moved
since: four of the eight tools scanned are install-first. **D11** reopens it.

- **Design:** a generated tree, `make agent-skills` → `dist-skills/<role>-<skill>/`. It is
  built like the bundles and freshness-checked like `check-bundles`:

```
<role>-<skill>/
  SKILL.md            # name + description (from the kit's frontmatter); body = the skill
  references/
    system-conventions.md
    glossary-and-org.md   # template; points at the user's my-org.md
    role.md               # the role file
    schema.md             # the bound output schema (if any)
```

- The `SKILL.md` body opens with the **load instruction**: read the references in this
  order, and stay in this one role.
- **Targets:** Agent Skills folders (Claude Code, and the agents skills.sh lists), a Claude
  Code plugin manifest, Cursor rules, and Copilot instructions. Which ones is part of D11.
- **Charter check:** these are generated files with no runtime and no telemetry from the
  kit. Registry install telemetry belongs to the registry, as the 0.1.1 scan already noted.
- **Acceptance:**
  - generated tree is fresh in `make gate`
  - one recorded run per target harness, showing the skill loads and emits a schema-bound
    artifact
  - `docs/TOOLS.md` updated

## U2 — CLI verbs (D1 resolved: `list`, `--org`, `init` in 0.1.3; D10 for wrappers)

| Verb | Does | Notes |
|---|---|---|
| `sdlc-squad list [--role R]` | prints roles, skills, their one-line descriptions and status | E10 gives the data |
| `sdlc-squad prompt … --org my-org.md` | substitutes the user's filled glossary for the template in the assembled load | removes the "paste my-org after the bundle" step from `docs/UPGRADING.md` |
| `sdlc-squad init [DIR]` | scaffolds `my-org.md` (from the template) and an `output/` folder outside the kit | the Spec Kit `constitution` / Agent OS `plan-product` analog, using the kit's existing customization point |
| `sdlc-squad prompt … --out FILE` | writes the load to a file instead of stdout | 0.1.2 W1 |
| `sdlc-squad lint` / `trace` / `ledger` | wraps L1 / L3 / L4 | if D10 = CLI |

- **Acceptance:** each verb has tests in `tests/cli/`; `--help` text matches
  `usage/USER-GUIDE.md`.

## U3 — Interop exports to spec-driven coding tools (0.2.0, D13)

**The positioning this unlocks:** *the kit plans; your coding agent builds.* Spec Kit,
OpenSpec, Kiro and Task Master all start from a spec and stop where code begins. None of
them covers PM/TPM/SDM work. The kit's PRD + design + T-table can become their input.

| Target | Kit source → target layout (per the 2026-11-28 search results; `[CONFIRM]` against each tool's current docs) |
|---|---|
| Spec Kit | PRD → `spec.md`; design → `plan.md`; T-table → `tasks.md` |
| OpenSpec | PRD/design → a `changes/<id>/` proposal with spec deltas |
| Kiro | REQs → `requirements.md` (EARS, see K5); design → `design.md`; T-table → `tasks.md` |
| Task Master | the PRD as a `parse-prd` input file (plain text) |

- **Phase 1 (0.1.3 docs, optional):** a mapping page, `docs/INTEROP.md`, telling the user
  where each section goes.
- **Phase 2 (0.2.0):** an offline transform script, linted by L1 on the way in.
- **Refused:** running or calling those tools. The kit writes files; the user runs their
  tools.

## U4 — Jira CSV exporter (0.2.0 forward-pointer; was 0.1.2 I3)

An offline transform from the stories table to CSV, matching the paste-verified CSV
contract in `shared/destinations/jira.md`. It depends on L1 so it never exports a
malformed table.

## U5 — Docs diet (D15)

- Move `docs/0.1.x-plans/` out of the docs index's main table into a "Project history" line,
  and out of the wheel if D15 = (a).
- README: a three-line status (E6), and the "60-second first run" before the layout tree.
- **Acceptance:** a first-time reader reaches a running skill without passing a plan
  document. Measured as the link path length from README to `USER-GUIDE.md`'s first run.

## U6 — "Why this works" notes in prompt books (optional)

This comes from the 0.1.1 scan (deanpeters' two-layer prompts): one sentence per
`usage/prompts-*.md` entry explaining which kit rule the prompt triggers. Docs only.

## U7 — `make new-skill ROLE=x NAME=y` (contributor scaffolding)

This turns `docs/EXTENDING.md` into a command:

- scaffolds `skills/<role>/<name>/SKILL.md` from `skills/_TEMPLATE.md` with `status: planned`
- adds a `tests/<role>/<name>/fixture.md` stub, a placeholder row for `shared/raci.md` and
  the role file, and a CHANGELOG line
- L5 then **fails until the placeholders are filled**, so a half-made skill cannot pass the
  gate as `built`
- **Acceptance:** scaffold, then `make gate` fails naming each placeholder; fill them, then it
  passes; a test covers both states.

## U8 — Team pack (template repo)

A separate template repository a team clones once, kept outside the kit as
`docs/UPGRADING.md` requires:

```
my-org.md · my-jira.md · my-confluence.md · my-github.md   # DESTINATION-PROFILES overlays
standards/            # from K4 repo-standards-capture
artifacts/<feature>/  # where runs land; linted
.github/workflows/lint-artifacts.yml   # runs L1/L3/L10 on PRs (first-party actions only)
```

- **Class:** a new repo plus a docs page (`docs/TEAM-PACK.md`). Whether it lives in a second
  repo or a `templates/` folder here is part of D18.
- **Acceptance:** a fresh clone, then `init`, then one skill run, then a green lint job,
  recorded once.

## U9 — Static examples gallery (D18)

A site built offline from the fixtures and field test: per skill, **input → artifact →
linter output**, with the `[CONFIRM]`s highlighted. It is the fastest answer to "why not
just ask the chat", for someone who will not clone anything.

- **Build:** a script that renders Markdown to static HTML, with no runtime and no analytics.
- **Publish:** GitHub Pages is an outward action and the owner's call (D18). The kit makes
  no calls.
- **Acceptance:** generated, freshness-checked, every page links its source fixture/run.

## U10 — Output-language slot

`LIMITATIONS.md`: "English only". A `my-org.md` slot (`Artifact language: <lang>`) lets the
model write prose in the user's language while **schema headings, column names, IDs and
`[CONFIRM]` stay fixed**, so L1 and import contracts still work.

- **Class:** a shared glossary template change plus one line in `system-conventions.md`:
  0.2.0.
- **Proof:** one recorded non-English run, linted clean.

## U11 — Code excerpt packer: `sdlc-squad pack`

Every SDE skill needs pasted code ("unread code is `[CONFIRM]`"), and assembling it by
hand is the most tedious step of an SDE session.

```
sdlc-squad pack PATH... [--max-lines N] [--out FILE]
```

- Emits:
  - the file tree of the named paths
  - then each file's contents under a `<!-- path: services/checkout/status/router.py -->`
    marker, so the design's "cite path and symbol" rule has something to cite
  - with line numbers kept
- It runs **L10's scrubber first** and refuses to emit if it finds a secret-shaped string,
  unless `--allow-findings` is given. It **only reads local files** the user names. It
  never walks outside them, never follows symlinks out of the tree, and never fetches.
- **Acceptance:** tests for path markers, the scrubber gate, the symlink refusal, and the
  `--max-lines` truncation note.

## U12 — Calendar export from the roadmap

`scripts/roadmap-to-ics.py ROADMAP.md` turns `MS-n` rows that have real ISO dates into an
`.ics` file the user imports themselves.

- Rows whose target is `[CONFIRM]` are skipped and listed. They are never given a date.
- **Acceptance:** a seeded roadmap gives the expected events; `[CONFIRM]` rows are
  absent and reported.

## Related

- [`../TOOLS.md`](../TOOLS.md): the supported/adaptable matrix U1 extends
- [`../UPGRADING.md`](../UPGRADING.md): the `my-org.md` discipline U2's `--org` automates
- [`../0.1.1-plans/06-open-decisions.md`](../0.1.1-plans/06-open-decisions.md): G4, the decision D11 reopens
