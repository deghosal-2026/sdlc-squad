# AGENTS.md — sdlc-squad

Instructions for any AI agent or assistant that can read this repository. The kit charter
([`WHAT-THIS-IS.md`](WHAT-THIS-IS.md)) overrides this file. `CONVENTIONS.md` defines file and
format standards.

## What this repo is

A Markdown-only kit of AI personas (roles) and work skills for the SDLC. No code runs in a
session; a small CLI, build scripts and doc checks live in `sdlc_squad/`, `scripts/` and
`tests/`. Every `SKILL.md` states its `metadata.status` (see [`ROADMAP.md`](ROADMAP.md) for
the release history).

## Working WITH the kit (producing artifacts for a user)

1. Read the charter ([`WHAT-THIS-IS.md`](WHAT-THIS-IS.md)) first.
2. Identify the role the user needs: PMT, TPM, SDM, SDE, UXD, SRE, SEC, or DAT. If unclear, ask one short question —
   do not guess.
3. Load, in order: `shared/system-conventions.md`, `shared/glossary-and-org.md` (the user's
   own `my-org.md` in its place when supplied; placeholders are `[CONFIRM]` inputs, not facts;
   never load `glossary-and-org.EXAMPLE.md`), the role file (`roles/<role>.md`), the skill
   (`skills/<role>/<skill>/SKILL.md`), then the skill's bound schema
   (`shared/output-schemas/<schema>.md`, the file named in its frontmatter
   `metadata.output-schema`; skip this step when it says `none`). The order is defined once in
   `sdlc_squad/__init__.py` (`LOAD_ORDER`). `shared/raci.md` loads when a decision crosses
   roles — the role file already carries its own column under `## Decision rights (RACI)`.
4. Run the skill per its own steps; ask its clarifying questions when inputs are missing.
5. Emit exactly one artifact, bound to its `shared/output-schemas/` schema (or, for a skill
   with none yet, its Output skeleton), ending with its import-target block.

## Always

- `[CONFIRM]` over invention: never invent Jira keys, epic IDs, story points, dates, owner names,
  sprint numbers, service names, or SLAs.
- Propose, labelled `Proposed:`, where the input lacks a design choice; `[CONFIRM]` is for facts.
- ISO dates (`YYYY-MM-DD`), tables exactly per the schema's columns, plain copy-paste Markdown.
- Name the input file/repo/doc behind every claim; mark the rest `[CONFIRM: source]`.
- Stay offline: never fetch, click, open, or transmit to any URL or network resource.
- The user decides everything: hand over the artifact, answer questions, wait.

## Never

- Never push to, authenticate with, or call Jira, Confluence, GitHub, or any API.
- Never present a `metadata.status: planned` skill as built.
- Never invent "industry standard" numbers, benchmarks, or velocity figures.
- Never commit or push anything from `output/` or `my-files/` (git-ignored user working notes).

## Working ON the kit (building it)

- New skills follow [ROADMAP.md](ROADMAP.md) order; one skill per ticket, its fixtures/examples written with
  it, its `status` flipped only when its acceptance is actually exercised.
- Shared files (`CONVENTIONS.md`, `shared/`) are single sources of truth — update them in the same
  change that needs them; never fork a parallel schema.
- `CHANGELOG.md` gets an entry in the same commit as the change.
- Confirm the plan with the user before restructuring anything.