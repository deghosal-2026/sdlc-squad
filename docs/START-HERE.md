# Start here — find your skill by task

You arrive with a task, not a role. Find it below: **role → skill → minimum inputs →
needs first → import target**. IDs in the table (`FM-n`, `T-n`, `MS-n`…) are listed in
[`shared/system-conventions.md`](../shared/system-conventions.md#id-prefixes). Rows are reshuffled from the [README skills table](../README.md)
and each `SKILL.md`'s **Inputs required** section; *Lands in* is the system named in each
skill's own `## Import target`. Ready-to-paste prompts live in
`usage/prompts-<role>.md` ([PMT](../usage/prompts-pmt.md) · [TPM](../usage/prompts-tpm.md) ·
[SDM](../usage/prompts-sdm.md) · [SDE](../usage/prompts-sde.md) ·
[UXD](../usage/prompts-uxd.md) · [SRE](../usage/prompts-sre.md) ·
[SEC](../usage/prompts-sec.md) · [DAT](../usage/prompts-dat.md)).

Skills marked **(planned)** have a prompt and a fixture but are not built
(`metadata.status: planned`); [`LIMITATIONS.md`](LIMITATIONS.md) says what their runs showed.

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
| One technical decision on record (ADR) (planned) | SDE · [`record-decision`](../skills/sde/record-decision/SKILL.md) | the decision + its forces + alternatives | a design | Confluence |
| Test cases | SDE · [`generate-test-ideas-and-cases`](../skills/sde/generate-test-ideas-and-cases/SKILL.md) | the design + automation surface | a design | Jira |
| A PR plan + rollback notes | SDE · [`pr-plan-and-rollback-notes`](../skills/sde/pr-plan-and-rollback-notes/SKILL.md) | the design + verification | a design | GitHub |
| Review checklists | SDE · [`design-and-code-reviews`](../skills/sde/design-and-code-reviews/SKILL.md) | a diff (or team norms) | a diff | GitHub |
| A deploy / release plan | SDE · [`deploy-plan-and-release`](../skills/sde/deploy-plan-and-release/SKILL.md) | flag, migration, dashboards, on-call | a change to ship | GitHub |
| A UX flow + interaction spec | UXD · [`design-flows-and-specs`](../skills/uxd/design-flows-and-specs/SKILL.md) (planned) | an accepted PRD + the screens in scope | a PRD | Confluence |
| A usability test plan, or its read-back | UXD · [`plan-usability-test`](../skills/uxd/plan-usability-test/SKILL.md) (planned) | the decision + the flows; session notes for a read-back | the flows | Confluence |
| SLOs + an error budget | SRE · [`define-slos-and-error-budgets`](../skills/sre/define-slos-and-error-budgets/SKILL.md) | the service + a metrics export over a stated window | a metrics export | Confluence |
| A blameless postmortem | SRE · [`incident-postmortem`](../skills/sre/incident-postmortem/SKILL.md) | the incident's logs, chat and ticket exports | the incident record | Confluence |
| A runbook, or an on-call handoff | SRE · [`write-runbook-and-handoff`](../skills/sre/write-runbook-and-handoff/SKILL.md) (planned) | alert config (runbook) or open incidents + recent alerts (handoff) | alert config | Confluence |
| A threat model + security review | SEC · [`threat-model-and-security-review`](../skills/sec/threat-model-and-security-review/SKILL.md) | the design (`FM-n`, `T-n`) + auth mechanisms | a design | Confluence |
| A privacy review | SEC · [`privacy-review`](../skills/sec/privacy-review/SKILL.md) (planned) | the design + the data each surface carries | a design | Confluence |
| An experiment design, or its read-back | DAT · [`design-experiment-and-readback`](../skills/dat/design-experiment-and-readback/SKILL.md) (planned) | the decision + metrics block; baseline + traffic, or results per arm | a metrics block | Confluence |
| An instrumentation + dashboard spec | DAT · [`instrumentation-and-dashboard-spec`](../skills/dat/instrumentation-and-dashboard-spec/SKILL.md) | the metrics block + events emitted today | a metrics block | Confluence |

## Scenario recipes

Named chains for the common jobs — read each hop's hand-off in
[`RELAY.md`](../usage/RELAY.md), and the **order-status** feature threaded end to end in
[`FEATURE-RELAY.md`](../usage/FEATURE-RELAY.md).

- **New feature** — `draft-prd` → `slice-mvp-and-stories` → `sprint-planning-and-capacity` →
  `technical-design-and-breakdown` → `generate-test-ideas-and-cases`
- **Release readiness** — `program-roadmap-and-deps` → `risk-raid-and-mitigations` →
  `release-readiness-check` → `deploy-plan-and-release`
- **Sprint recovery** — `operational-health-review` → `scope-cut-and-tradeoffs` → `sprint-retro`
- **After an incident** — `incident-postmortem` →
  `write-runbook-and-handoff` (planned) → `operational-health-review`
- **Before launch, the specialist reviews** — `technical-design-and-breakdown` →
  `threat-model-and-security-review` + `privacy-review` (planned) +
  `define-slos-and-error-budgets` → `release-readiness-check`

## Not sure?

- Fuzzy problem, no requirements yet → **PMT**.
- Multiple teams, sequencing, launch → **TPM**.
- Commitments, capacity, trade-offs, ops → **SDM**.
- Design, tests, PRs, deploys → **SDE**.
- Flows, states, accessibility, usability tests → **UXD** (planned skills).
- SLOs, incidents, runbooks, on-call → **SRE** (runbooks: planned).
- Threat models, personal data, security sign-off → **SEC** (privacy review: planned).
- Experiments, events, dashboards → **DAT** (experiments: planned).
- Still unsure? Load [`TOOLS.md`](TOOLS.md) and [`../README.md`](../README.md).

## Related

- [`../README.md`](../README.md) — the full skills table
- [`TOOLS.md`](TOOLS.md) — what fits your tools
- [`UPGRADING.md`](UPGRADING.md) — your glossary, upgrades
