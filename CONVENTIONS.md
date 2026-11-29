# CONVENTIONS.md — sdlc-squad standards

The kit's file and format rules. The charter ([`WHAT-THIS-IS.md`](WHAT-THIS-IS.md)) overrides
this file. When a skill's playbook and this file disagree, this file wins unless the charter
says otherwise.

## Repo layout

```
roles/_TEMPLATE.md                  # the canonical role format; new roles are filled from it
roles/<role>.md                     # one persona file per role: pmt, tpm, sdm, sde, uxd, sre, sec, dat
skills/<role>/<skill>/SKILL.md      # one folder per skill; SKILL.md is the playbook
shared/system-conventions.md        # tool mapping, output rules, ID prefixes (loaded every session)
shared/glossary-and-org.md          # domain terms + org placeholders (template; never edited for real use)
shared/glossary-and-org.EXAMPLE.md  # a filled example for a fictional org — never loaded
shared/raci.md                      # canonical decision-rights matrix (one A per row)
shared/output-schemas/<name>.md     # canonical templates; skills bind to these, never re-invent
shared/destinations/<system>.md     # paste contracts per destination (GitHub, Jira, Confluence)
usage/                              # how to run the kit; usage/bundles/ is generated
docs/                               # user docs; docs/<version>-plans/ are release plans
tests/<role>/<skill>/fixture.md     # one fixture per skill; tests/results/ holds recorded runs
```

- A **role** file defines perspective, priorities, decision boundaries, tone, default
  assumptions, and handoff contracts. It never contains steps.
- New roles are filled from `roles/_TEMPLATE.md`; every section ships filled — no `[brackets]`
  in a shipped role file.
- `shared/raci.md` is the canonical decision-rights matrix; each role mirrors **only its own
  column** under `## Decision rights (RACI)`. The same change updates the matrix and every
  affected role file — never a second matrix.
- A **skill** file defines steps, required inputs, clarifying questions, and its output binding.
  It never redefines the persona; it inherits the role.

## Frontmatter (skills and roles)

Skills use the [Agent Skills](https://agentskills.io/specification) shape: only `name` and
`description` (plus the optional `license`, `compatibility`, `allowed-tools`) sit at the top
level, and the kit's own fields live under `metadata:`.

```yaml
---
name: draft-prd          # 1–64 chars, lowercase + hyphens, equals the folder name
description: >-          # third person: what one run produces AND when to use it (≤ 1024 chars)
  Drafts one Confluence-ready PRD … Use when a PM says "write a PRD", …
metadata:
  role: pmt              # owning role, equals the role directory
  status: planned        # planned | in-progress | built
  created: YYYY-MM-DD
  output-schema: shared/output-schemas/confluence-prd-or-rfc.md   # or: none
---
```

`metadata.output-schema` is the binding the session load reads: it becomes load step 5
(`sdlc_squad/__init__.py` `LOAD_ORDER`). `none` means the skill has no schema file yet.

Role files keep flat frontmatter: `name` (equals the file stem), `role`, `status`, `created`.
`scripts/check-frontmatter.py` enforces both shapes, and frontmatter must start on line 1.

`status` is the honesty mechanism: `planned` files are skeletons and say so in the body. `built`
means what the charter says (`WHAT-THIS-IS.md` contract point 6): the skill's fixture exists
under `tests/` and its run is recorded under `tests/results/`.

## Naming

- Folders: `kebab-case`. Skills: verb-first (`draft-prd`, `slice-mvp-and-stories`).
- No spaces anywhere; no vendor product names in folder names.

## Markdown contracts (output rules)

The output rules — one artifact per run, the one-primary-import-target rule, table form, ID
prefixes, Given/When/Then, ISO dates, owner cells, no HTML or emoji, no collapsible sections
— live in **`shared/system-conventions.md`**, the file every session loads, so a chat model
actually sees them. This file does not repeat them. Headings and table columns come from the
bound schema in `shared/output-schemas/`, or, when `metadata.output-schema` is `none`, from
the skill's Output skeleton.

## Honesty discipline

- `[CONFIRM: ...]` marks every unknown the artifact needed. An artifact whose claims carry neither
  a cited input nor a `[CONFIRM]` is a defect: something was invented. A clean artifact is
  correct when every fact was supplied (see `docs/REVIEWING-OUTPUT.md`).
- No benchmark, "industry standard," or velocity number appears without the user's own data behind
  it.
- The kit never claims an artifact is synced anywhere. Import state is the user's fact.

## Privacy

- Skills may ask for rosters, backlogs, and design context — remind the user to redact customer
  personal data before pasting.
- Generated artifacts are the user's to save; the kit keeps nothing, sends nothing.

## Versioning

The kit versions as a whole (`pyproject.toml` / `sdlc_squad/__init__.py`), never per file.

- **Patch (0.1.x):** documentation, generated artifacts (bundles), repo presentation, and
  offline tooling that checks the kit (scripts, gates, tests). It changes no schema, no
  `SKILL.md` step, and no CLI behaviour.
- **Minor (0.x.0):** anything that changes what a session emits or how it is loaded: a
  schema's sections or columns, a skill's steps, a new skill or role, the load order, or
  CLI behaviour.
- **Fence exception:** the owner may pull minor-class work into a patch. The exception is
  recorded in that release's plan (`docs/<version>-plans/`) and in its CHANGELOG entry,
  with the reason. Precedents: 0.1.1 (the `prompt` CLI), 0.1.2 (the field-test schema
  fold-in), 0.1.3 (fixes, enforcement, and pulled-in skills, schemas and CLI verbs:
  `docs/0.1.3-plans/06-open-decisions.md` D8).
- Every schema or skill change, in any release class, re-runs the affected skills'
  fixtures and records the run in the same change (`WHAT-THIS-IS.md` contract point 6).

## Testing

- Every built skill ships with fixtures: representative inputs and expected artifact shapes
  (per its output schema), stored under `tests/` when the skill is built (see ROADMAP).
- A skill without fixtures is a guess, not a skill.