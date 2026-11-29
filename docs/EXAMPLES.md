# Examples — all 30 fixtures at a glance

Every skill ships a worked example (synthetic input + expected artifact + checks) at
`tests/<role>/<skill>/fixture.md`. This is the index: what each one feeds and where its
artifact lands (*Lands in* is the system named in each skill's own `## Import target`).
The first 20 fixtures were recorded in the v0.1.0 run and predate the 0.1.3 schemas; they
are being rebuilt and re-run in 0.1.3 ([`EVIDENCE.md`](EVIDENCE.md)). The last 9 belong to
the four new roles' skills, which are `status: planned`: their fixtures are written on the
canonical story; in the latest recorded run
([`run-2026-11-28-v0.1.3-r2`](../tests/results/run-2026-11-28-v0.1.3-r2.md)) four of the nine
passed every check. `record-decision`, also planned, has no recorded run.

| Role | Skill | Sample input | Artifact | Lands in |
|---|---|---|---|---|
| PMT | `draft-prd` | order-status self-service (support volume + tracking visits) | PRD: goals, non-goals, REQs, edge cases | Confluence |
| PMT | `slice-mvp-and-stories` | the accepted PRD + T-shirt scale | epic + vertical stories (Given/When/Then) | Jira |
| PMT | `define-success-metrics` | G-1 goal + dashboards + a guardrail | north star + guardrails + events | Confluence |
| PMT | `customer-discovery-and-synthesis` | interview guide + 5 pasted notes | themes + verbatim quotes | Confluence |
| PMT | `survey-design` | one trust question + pasted results | bias-checked instrument + read-back | Confluence |
| PMT | `prioritize-asks` | a 5-ask pile with sources | ranked list on a stated framework | Confluence |
| TPM | `program-roadmap-and-deps` | PRD + 3 teams + a freeze date | milestones + dependency table + critical path | Confluence |
| TPM | `risk-raid-and-mitigations` | a freeze-slip risk + a legal assumption | 4 tables with signals + fallbacks | Confluence |
| TPM | `release-readiness-check` | flag + migration + alerts + sign-offs | go/no-go checklist | Confluence |
| TPM | `program-status-review` | monthly cadence + Jira milestones | R/Y/G rollup with evidence | Confluence |
| SDM | `sprint-planning-and-capacity` | 6 engineers, PTO, on-call, carry-overs | capacity table + commitment + risks | Confluence |
| SDM | `scope-cut-and-tradeoffs` | a 3-day gap, fixed date, 4 items | keep/defer/cut with costs | Confluence |
| SDM | `operational-health-review` | reopen cluster + toil + flaky counts | hotspots + remediation tickets | Confluence |
| SDM | `sprint-retro` | 2 sprints' done-ticket exports | went-well/hurt/change + action items | Confluence |
| SDM | `standup-execution` | board state + yesterday's blockers | round format + blocker log | Confluence |
| SDE | `technical-design-and-breakdown` | REQ-1/REQ-2 + code excerpts | RFC + sub-tasks with DoD | Confluence |
| SDE | `generate-test-ideas-and-cases` | the design + automation surface | test matrix by layer | Jira |
| SDE | `pr-plan-and-rollback-notes` | the design + verification + migration | PR checklist + rollback steps | GitHub |
| SDE | `design-and-code-reviews` | a 1,400-line diff + team norms | author + reviewer checklists | GitHub |
| SDE | `deploy-plan-and-release` | flag + migration + dashboards + on-call | deploy/release split + canary + flags | GitHub |
| SDE | `record-decision` (planned) | one taken decision + REQ-1/REQ-2 + design alternatives and rollback | ADR: context, decision, consequences, alternatives | Confluence |
| UXD | `design-flows-and-specs` (planned) | the guest status page, one entry point, three accessibility asks | flows + screen/state inventory + accessibility requirements | Confluence |
| UXD | `plan-usability-test` (planned) | plan run: 5 participants, four tasks, the flows | test plan: tasks with success criteria (no read-back fixture yet) | Confluence |
| SRE | `define-slos-and-error-budgets` (planned) | a 28-day route metrics export + the team's 99.5% target | SLIs + SLOs + error budget + burn-rate alerts | Confluence |
| SRE | `incident-postmortem` (planned) | a stale-cache incident timeline + logs + ticket counts | blameless postmortem + action items | Confluence |
| SRE | `write-runbook-and-handoff` (planned) | runbook mode: two paging alerts + known procedures | one runbook entry per alert (no handoff fixture yet) | Confluence |
| SEC | `threat-model-and-security-review` (planned) | the design + the status link, request log, cache | trust boundaries + STRIDE + threats mapped to tasks | Confluence |
| SEC | `privacy-review` (planned) | the design + the status email, order record, request log | data inventory + exposure + logs + deletion path | Confluence |
| DAT | `design-experiment-and-readback` (planned) | design run: a 50/50 split + baseline + effect, significance, power | hypothesis + metrics + sample size + stop rules (no read-back fixture yet) | Confluence |
| DAT | `instrumentation-and-dashboard-spec` (planned) | the metrics block + today's exports | events per metric + panels + data-quality checks | Confluence |

## Scenarios by company size

The fixtures are one team's examples; these are three team **shapes**, to help you recognize
your own. All synthetic (Meridian Outfitters and neighbours — no real org data).

| Shape | What it looks like | Where to start |
|---|---|---|
| **A small startup squad** | 4–6 engineers, one PM wearing the TPM hat, no formal process | `draft-prd` → `slice-mvp-and-stories` → `sprint-planning-and-capacity` |
| **A platform / infra team** | on-call, SLOs, a shared services surface | `operational-health-review` → `technical-design-and-breakdown` → `deploy-plan-and-release` |
| **A cross-functional product squad** | PM + EM + TPM + engineers, a quarterly program | the full relay — [`../usage/FEATURE-RELAY.md`](../usage/FEATURE-RELAY.md) |

## Related

- [`START-HERE.md`](START-HERE.md) — pick by task
- [`../usage/WALKTHROUGH.md`](../usage/WALKTHROUGH.md) — one run in full
- [`../tests/README.md`](../tests/README.md) — what a fixture and a recorded run are
