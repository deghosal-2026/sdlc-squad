## What this PR is

<!-- One skill, one schema fix, or one governance change. Nothing batched. -->

- [ ] A skill (`skills/<role>/<skill>/SKILL.md`) — issue linked below
- [ ] A schema change (`shared/output-schemas/`) — no second copy created
- [ ] A governance change (`AGENTS.md`, `CONVENTIONS.md`, `WHAT-THIS-IS.md`, `ROADMAP.md`)
- [ ] Community files (README, CONTRIBUTING, SECURITY, SUPPORT, CODE_OF_CONDUCT, CHANGELOG)

## The charter holds

- [ ] Every unknown in examples/artifacts is `[CONFIRM: ...]` — no invented keys, dates, owners
- [ ] Dates are ISO `YYYY-MM-DD`; tables match their schema columns
- [ ] Fixture material is synthetic — no real personal or company data
- [ ] No network calls, API usage, or telemetry were introduced anywhere

## Honesty

- [ ] `status` frontmatter matches reality (`planned` stays `planned` unless this PR exercises it)
- [ ] `CHANGELOG.md` entry added in this same PR
- [ ] ROADMAP checkbox updated only if acceptance was actually exercised here
- [ ] `make gate` green (bundles regenerated if a skill/role/shared file changed)

Closes #