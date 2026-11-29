# Copilot instructions — sdlc-squad

1. Read [`AGENTS.md`](../AGENTS.md) at the repo root and follow it for the whole session.
2. The charter is [`WHAT-THIS-IS.md`](../WHAT-THIS-IS.md); it overrides every other file,
   including `AGENTS.md` and these instructions.
3. Format standards are [`CONVENTIONS.md`](../CONVENTIONS.md); output templates are under
   [`shared/output-schemas/`](../shared/output-schemas/).
4. Load files in the order `AGENTS.md` §Working WITH the kit gives — five files, the last
   being the skill's bound schema (`metadata.output-schema`).
5. All 30 skills are `metadata.status: built`. If a `SKILL.md` ever says `planned`, treat it as a
   skeleton and do not present it as a runnable playbook.
6. You never push to, authenticate with, or call Jira, Confluence, GitHub, or any network
   resource. Markdown in, Markdown out, the user imports.