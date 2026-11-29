# The relay — moving an artifact from one role to the next

One role per session ([`../WHAT-THIS-IS.md`](../WHAT-THIS-IS.md)). The relay is how work
crosses roles. It is a loop, not a straight line:

**PMT → TPM → SDE (design, sizes) → SDM (commit) → SDE (tests, PR, deploy) → TPM (launch)**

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

- Every row except the last is taken from the role files (`roles/*.md`,
  `Consumes`/`Produces`); if a role file changes, change this table in the same commit.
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

So a cross-team feature exercises the same four roles — the TPM hop simply carries more, and
the SDM hop says `N/A` rather than inventing a team.

## Related

- [`../roles/`](../roles/) — the handoff contracts
- [`../docs/START-HERE.md`](../docs/START-HERE.md) — scenario chains built from these transitions
- [`USER-GUIDE.md`](USER-GUIDE.md) — "While you work"
