# The relay — moving an artifact from one role to the next

One role per session ([`../WHAT-THIS-IS.md`](../WHAT-THIS-IS.md)). The relay is how work
crosses roles. It is a loop, not a straight line:

**PMT → TPM → SDE (design, sizes) → SDM (commit) → SDE (tests, PR, deploy) → TPM (launch)**

Four more roles join the loop at fixed points; their skills are `status: planned` (prompts and
fixtures written, no recorded run yet):

- **UXD** after the PRD: the flow spec feeds the SDE's design and tests.
- **SEC** and **SRE** after the design: the threat model, privacy review, SLOs and runbook
  feed the deploy plan and the TPM's launch checklist.
- **DAT** after the metrics block: the instrumentation spec and experiment design feed the
  SDE's event tasks and the PMT's decision.
- **SRE** after an incident: the postmortem feeds the SDM's ops-health review.

This is the user-facing recipe — **what to paste into the next session**, derived from the
role files' `Consumes` / `Produces` / `Depends on` tables ([`../roles/`](../roles/)).

## How a hand-off works

1. Finish the current role's artifact. It ends with its `## Import target` block, as always.
2. Resolve the `[CONFIRM]`s the next role needs — or carry them **explicitly** as open
   (never silently drop them).
3. Start a **fresh session**. Paste the next skill's full load — `sdlc-squad prompt`, its
   bundle, or the four files plus its bound schema — then the artifact.
4. Paste the carried facts the next role's `Depends on` table lists.

**IDs are minted once and referenced verbatim downstream.** `REQ-n`, `MS-n`, `DEP-n`, `US-n`,
`T-n`, `FM-n`, `TC-n` and the rest each have one minting artifact; every later hop quotes
them unchanged and never re-numbers them. An ID the next role needs but was not given comes
back as `[CONFIRM: DEP-n from the program roadmap]` (or the matching kind). The registry:
[`../shared/system-conventions.md`](../shared/system-conventions.md) §ID prefixes.

## The transitions

| From → To | What to paste into the next session | Carry these glossary facts | Resolve first (or carry as open) |
|---|---|---|---|
| **PMT → PMT** | PRD → `slice-mvp-and-stories` (the accepted PRD with its `REQ-n`, `M-n`); also synthesis → PRD, metrics block → PRD §Rollout | estimate scale + legend | Which requirements are in this phase |
| **PMT → TPM** | The accepted PRD; the success-metrics block; the ranked ask list | Jira project key, Confluence space, milestone cadence | Non-goals, the success metric, any fixed date |
| **PMT → SDE** | The PRD requirement excerpt or story (`REQ-n` / `US-n`) | estimate scale, services the design touches | Which requirements are in scope this phase |
| **PMT → SDM** | The epic + stories (`US-n`); the ranked ask list | roster, sprint length, PTO, on-call, ceremony hours | Story sizes (an unsized story is flagged and left uncommitted) |
| **TPM → PMT** | The RAID log (requirement risks and assumptions); the roadmap's Dependencies table for story slicing | — | Which `DEP-n` each story waits on |
| **TPM → SDM** | The roadmap + dependency tables; the RAID log; the go/no-go checklist; the program status report | roster, sprint length, on-call/support load | Milestone dates with an owning team; the launch sprint |
| **TPM → SDE** | Dependency commitments touching other teams' contracts (`DEP-n`); the go/no-go checklist | services, estimate scale | Which deps land before the build; the checklist's blocking gates |
| **SDE → SDE** | Design → tests → PR → deploy: the design (`FM-n`, rollback) to the test matrix; `T-n` + rollback + `TC-n` to the PR plan; rollback + `TC-n` + checklist to the deploy plan | automation surface, environment constraints | Rollback text copied verbatim; the flag name and default |
| **SDE → SDM** | Sub-tasks (`T-n`) with sizes + DoD; the test matrix (acceptance checks) | roster, sprint length | Task sizes (they feed the commitment) |
| **SDE → TPM** | The technical design; the PR plan + rollback notes; the deploy plan | SLAs/SLOs, escalation path | Rollback owner; the deploy/release split |
| **SDM → TPM** | The sprint commitment + capacity; scope-cut options; standup escalations as RAID candidates (the TPM mints the `R-n`) | — | Over-allocation flags; milestone feasibility |
| **SDM → PMT** | Scope-cut options with costs | — | Which option the PMT wants (the PMT decides) |
| **SDM → SDE** | The committed scope — **team practice (not in the role files)** | services, estimate scale | Which committed item goes to design first |

### Transitions for the four planned roles

Taken from the `Consumes` / `Produces` / `Depends on` tables of
[`../roles/uxd.md`](../roles/uxd.md), [`../roles/sre.md`](../roles/sre.md),
[`../roles/sec.md`](../roles/sec.md) and [`../roles/dat.md`](../roles/dat.md). Every skill
named here is `status: planned`.

| From → To | What to paste into the next session | Carry these glossary facts | Resolve first (or carry as open) |
|---|---|---|---|
| **PMT → UXD** | PRD → `uxd/design-flows-and-specs` (the accepted PRD with its `REQ-n`, `EC-n`, journeys, non-goals; the stories' `US-n` / `AC-n` when they exist); the feedback synthesis and survey read-back as trust evidence | screens and entry points in scope, accessibility standard and level, design system and copy | Which screens are in scope this phase; the accessibility standard (else `[CONFIRM: accessibility standard]`) |
| **SDE → UXD** | The technical design's contract and response fields | — | Fields each screen may show (else `[CONFIRM: response fields]`) |
| **TPM → UXD** | The program roadmap's milestones (`MS-n`) → `uxd/design-flows-and-specs`: each entry point tied to the `MS-n` it ships in | — | Which `MS-n` each entry point ships in (else `[CONFIRM: MS-n from the program roadmap]`) |
| **UXD → UXD** | Flow spec → `uxd/plan-usability-test` (`FL-n`, `ST-n`); the read-back's `UI-n` → the next flow spec revision | participant pool, consent terms | The decision the test informs; session notes, for a read-back run |
| **UXD → SDE** | The flow spec (`FL-n`, `ST-n`, `A11Y-n`) → the design and the test matrix | — | Copy still `[CONFIRM: copy]` |
| **UXD → PMT** | The flow spec (journeys and stories); the usability read-back (`UI-n`) → requirement changes | — | Which `UI-n` become requirement changes (the PMT decides) |
| **PMT → SEC** | The PRD's privacy requirements (`REQ-n`) and any exposure guardrail (`M-n`) | — | Missing requirement or guardrail (else `[CONFIRM: REQ-n]`, `[CONFIRM: M-n]`) |
| **SDE → SEC** | Design → `sec/threat-model-and-security-review` and `sec/privacy-review` (§Affected modules, §Data model & contract, `FM-n`, §Security & privacy, `T-n`) | auth mechanisms in force, log / cache / event sinks with retention, legal contact, who signs | Threats map to the design's `T-n` / `FM-n` (blocking); the auth mechanism per entry point |
| **SEC → SDE** | The threat model (`TM-n`) and privacy review (`PD-n`) with their proposals for the design → §Security & privacy and data-touched rows | — | Who owns each proposal (else `[CONFIRM: owner]`) |
| **SEC → DAT** | The privacy review's `PD-n` list → `dat/instrumentation-and-dashboard-spec` | — | Personal-data cells (else `[CONFIRM: PD-n from the privacy review]`) |
| **SEC → TPM** | The sign-off state of the threat model and privacy review → the launch checklist's sign-off rows | — | A written sign-off (the state stays not signed without one) |
| **SEC → SRE** | The threat model (`TM-n`, its Detection column) → `sre/write-runbook-and-handoff`: security alerts in the runbook reference the `TM-n` | — | Which `TM-n` has an alert in the alert config (else `[CONFIRM: alert config]`) |
| **PMT → SRE** | The success metrics' guardrails (`M-n`) — they become rollback triggers, not SLOs | — | Guardrail thresholds |
| **SDE → SRE** | Design → `sre/define-slos-and-error-budgets` and `sre/write-runbook-and-handoff` (§Observability, §Rollback, `FM-n`); the deploy plan (rollout ladder, rollback triggers) | metrics export, the team's targets and paging policy, on-call rota and escalation contacts, severity scale, alert config | Targets and thresholds are the team's or `[CONFIRM]`; a metrics export (blocking for a budget) |
| **SRE → SRE** | SLO document → runbook (`SLO-n`, burn-rate alerts); incident → `sre/incident-postmortem` (logs, chat, ticket exports); a missing runbook entry from the postmortem → `sre/write-runbook-and-handoff`; the handoff references `INC-n` | severity scale, on-call rota | Incident logs (blocking for a postmortem); alert config (blocking for a runbook) |
| **SRE → SDE** | The SLO document (`SLI-n`, `SLO-n` burn-rate alerts) → design §Observability and the deploy plan's rollback triggers; the runbook → the deploy plan | — | Burn-rate thresholds (else `[CONFIRM]`) |
| **SRE → TPM** | The SLO document and runbook → the launch checklist; postmortem factors → RAID candidates (the TPM mints the `R-n`) | — | Which SLO and runbook rows gate the launch |
| **SRE → SDM** | The postmortem's `T-n` action items → `sdm/operational-health-review` and the debt buffer in `sdm/sprint-planning-and-capacity`; the budget policy's capacity actions | roster, on-call load | Action-item owners (else `[CONFIRM: owner]`) |
| **TPM → SRE / SEC** | The go/no-go checklist — the SLO, runbook and sign-off rows it gates | — | Which rows are blocking |
| **TPM → SRE** | The RAID log's open risks touching the service (`R-n`) → `sre/write-runbook-and-handoff` (handoff mode) | — | Which `R-n` touch the service (else `[CONFIRM: R-n from the RAID log]`) |
| **PMT → DAT** | Metrics block → `dat/instrumentation-and-dashboard-spec` and `dat/design-experiment-and-readback` (`M-n`, definitions, baselines, thresholds) | analytics exports and sources, dashboard tool and tables, owners, significance level and power | The metric (blocking — DAT never picks it); baseline and traffic for a design run; results per arm for a read-back run |
| **SDE → DAT** | The design's event tasks (`T-n`) and response fields | — | Events not yet emitted (`No — needs emitting`) |
| **SRE → DAT** | The SLO document's `SLI-n` — engineering metrics are named and handed off, not re-specified | — | — |
| **DAT → PMT** | The experiment read-back (`EXP-n`) → the decision; the instrumentation spec → the metrics block | — | The decider (the PMT decides) |
| **DAT → SDE** | The instrumentation spec's events → event tasks; the experiment's split → the deploy plan | — | Emitting owners (else `[CONFIRM: owner]`) |
| **DAT → SRE** | The instrumentation spec's data-quality checks → data-quality alerts | — | Thresholds (else `[CONFIRM: threshold]`) |

- Every row except **SDM → SDE** is taken from the role files (`roles/*.md`,
  `Consumes`/`Produces`); if a role file changes, change these tables in the same commit.
- **The scope-cut loop (PMT ↔ SDM):** the PMT's value order goes in, the SDM's cut options
  come out, the PMT's decision goes back.
- A downstream role that needs something the upstream artifact did not capture: carry it
  explicitly, in the Handoff block below.

## The Handoff block

To make a hand-off mechanical, write a short block **after** the artifact — outside what you
paste into the destination. The artifact still ends with its `## Import target`; the Handoff
block is for you and the next session, not for Confluence, Jira or GitHub.

```
## Handoff
- **From:** <role>/<skill> — <artifact name>
- **Carried open:** [CONFIRM: …] · [CONFIRM: …]   (blocking ones first)
- **Next:** <role>/<skill> — paste this artifact + <the glossary facts its Depends-on lists>
```

- **From** names the artifact and where it came from.
- **Carried open** lists the `[CONFIRM]`s the next role needs — resolved, or explicitly open;
  never silently dropped (step 2 above).
- **Next** names the recommended next role and skill and what to paste (the row above).

You write the block by hand. See it in a full chain in [`FEATURE-RELAY.md`](FEATURE-RELAY.md).

## Cross-team features (a mode, not a different relay)

The relay above assumes **one squad**. A feature that spans multiple teams uses the same relay
in a **cross-team mode**:

- The **TPM** owns the cross-team plan: the program roadmap
  (`../shared/output-schemas/program-roadmap.md`) — the **`MS-n`** and **`DEP-n`** IDs.
- The **PMT PRD references** the roadmap's milestones; it does not assert release dates.
- The **SDM sprint plan is scoped to one squad**, or marked **`N/A — cross-team feature`** when
  no single squad owns the work. **Never fabricate a roster** to fill a capacity table.
- Downstream artifacts (`jira-epic-and-stories`, `technical-design-doc`) **reference** the
  roadmap's `DEP-n`; they do not mint their own.

So a cross-team feature exercises the same relay — the TPM hop simply carries more, and
the SDM hop says `N/A` rather than inventing a team.

## Related

- [`../roles/`](../roles/) — the handoff contracts
- [`../docs/START-HERE.md`](../docs/START-HERE.md) — scenario chains built from these transitions
- [`USER-GUIDE.md`](USER-GUIDE.md) — "While you work"
