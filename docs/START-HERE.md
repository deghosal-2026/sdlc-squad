# Start here — find your skill by task

You arrive with a task, not a role. Find it below: **role → skill → minimum inputs →
needs first → import target**. Rows are reshuffled from the [README skills table](../README.md)
and each `SKILL.md`'s **Inputs required** section. Ready-to-paste prompts live in
`usage/prompts-<role>.md` ([PMT](../usage/prompts-pmt.md) · [TPM](../usage/prompts-tpm.md) ·
[SDM](../usage/prompts-sdm.md) · [SDE](../usage/prompts-sde.md)).

## By task

| I need… | Role · Skill | Minimum inputs | Needs first | Lands in |
|---|---|---|---|---|
| A PRD | PMT · [`draft-prd`](../skills/pmt/draft-prd/SKILL.md) | problem + users + outcome | — | Confluence |
| An epic + stories | PMT · [`slice-mvp-and-stories`](../skills/pmt/slice-mvp-and-stories/SKILL.md) | an accepted PRD | a PRD | Jira |
| Success metrics | PMT · [`define-success-metrics`](../skills/pmt/define-success-metrics/SKILL.md) | a goal + a baseline if you have one | a goal | Confluence |
| Customer interviews + synthesis | PMT · [`customer-discovery-and-synthesis`](../skills/pmt/customer-discovery-and-synthesis/SKILL.md) | a decision to explore / pasted notes | — | Confluence |
| A survey | PMT · [`survey-design`](../skills/pmt/survey-design/SKILL.md) | one objective | an objective | Confluence |
| A ranked ask list | PMT · [`prioritize-asks`](../skills/pmt/prioritize-asks/SKILL.md) | a pile of asks with sources | — | Confluence |
| A program roadmap + dependencies | TPM · [`program-roadmap-and-deps`](../skills/tpm/program-roadmap-and-deps/SKILL.md) | accepted PRD + owning teams | a PRD | Confluence |
| A RAID log | TPM · [`risk-raid-and-mitigations`](../skills/tpm/risk-raid-and-mitigations/SKILL.md) | program context + open risks | a program | Confluence |
| A launch go/no-go checklist | TPM · [`release-readiness-check`](../skills/tpm/release-readiness-check/SKILL.md) | the launch + its sections | a launch | Confluence |
| A program status rollup | TPM · [`program-status-review`](../skills/tpm/program-status-review/SKILL.md) | items + last report + cadence | a program | Confluence |
| A sprint plan that survives PTO/on-call | SDM · [`sprint-planning-and-capacity`](../skills/sdm/sprint-planning-and-capacity/SKILL.md) | roster, PTO, ceremonies, candidates | candidate backlog | Confluence |
| Scope-cut options | SDM · [`scope-cut-and-tradeoffs`](../skills/sdm/scope-cut-and-tradeoffs/SKILL.md) | a plan that doesn't fit + value order | a plan | Confluence |
| An ops-health review | SDM · [`operational-health-review`](../skills/sdm/operational-health-review/SKILL.md) | reopen/toil/flaky evidence | — | Confluence |
| A sprint retrospective | SDM · [`sprint-retro`](../skills/sdm/sprint-retro/SKILL.md) | last 2 sprints' done tickets | done-ticket exports | Confluence |
| A standup format + blocker log | SDM · [`standup-execution`](../skills/sdm/standup-execution/SKILL.md) | board state | — | Confluence |
| A technical design + breakdown | SDE · [`technical-design-and-breakdown`](../skills/sde/technical-design-and-breakdown/SKILL.md) | requirements + code excerpts | requirements | Confluence |
| Test cases | SDE · [`generate-test-ideas-and-cases`](../skills/sde/generate-test-ideas-and-cases/SKILL.md) | the design + automation surface | a design | Jira |
| A PR plan + rollback notes | SDE · [`pr-plan-and-rollback-notes`](../skills/sde/pr-plan-and-rollback-notes/SKILL.md) | the design + verification | a design | GitHub |
| Review checklists | SDE · [`design-and-code-reviews`](../skills/sde/design-and-code-reviews/SKILL.md) | a diff (or team norms) | a diff | GitHub |
| A deploy / release plan | SDE · [`deploy-plan-and-release`](../skills/sde/deploy-plan-and-release/SKILL.md) | flag, migration, dashboards, on-call | a change to ship | GitHub |

## Scenario recipes

Named chains for the common jobs — read each hop's hand-off in
[`RELAY.md`](../usage/RELAY.md), and the **order-status** feature threaded end to end in
[`FEATURE-RELAY.md`](../usage/FEATURE-RELAY.md).

- **New feature** — `draft-prd` → `slice-mvp-and-stories` → `sprint-planning-and-capacity` →
  `technical-design-and-breakdown` → `generate-test-ideas-and-cases`
- **Release readiness** — `program-roadmap-and-deps` → `risk-raid-and-mitigations` →
  `release-readiness-check` → `deploy-plan-and-release`
- **Sprint recovery** — `operational-health-review` → `scope-cut-and-tradeoffs` → `sprint-retro`

## Not sure?

- Fuzzy problem, no requirements yet → **PMT**.
- Multiple teams, sequencing, launch → **TPM**.
- Commitments, capacity, trade-offs, ops → **SDM**.
- Design, tests, PRs, deploys → **SDE**.
- Still unsure? Load [`TOOLS.md`](TOOLS.md) and [`../README.md`](../README.md).

## Related

- [`../README.md`](../README.md) — the full skills table
- [`TOOLS.md`](TOOLS.md) — what fits your tools
- [`UPGRADING.md`](UPGRADING.md) — your glossary, upgrades
