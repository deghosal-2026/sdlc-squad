# The feature relay, end to end — order-status self-serve

One fictional feature — Meridian Outfitters' **order-status self-serve** — crossing the four
core roles in six hops (the four planned roles' steps follow in
[The planned roles' steps](#the-planned-roles-steps)), so you can see how the artifacts connect and how each ID is **minted once
and referenced verbatim** downstream. Every fact comes from the kit's one canonical story
([`../docs/0.1.3-plans/14-canonical-story.md`](../docs/0.1.3-plans/14-canonical-story.md));
anything it does not fix is `[CONFIRM: …]`. Each hop is a **fresh session**, one role
([`../WHAT-THIS-IS.md`](../WHAT-THIS-IS.md)); the transitions are the rows of
[`RELAY.md`](RELAY.md).

The artifact blocks below are **excerpts** — the sections that carry IDs forward (`…` marks the sections left out). A real run
emits every section of the bound schema. Each artifact ends with its `## Import target`; the
`## Handoff` block sits **after** it, outside what you paste into the destination.

## The chain

| Hop | Transition | Role / skill | Artifact out | IDs minted | Consumed by |
|---|---|---|---|---|---|
| 1 | PMT (start) | `pmt/draft-prd` + `pmt/define-success-metrics` | the PRD (Confluence) | `REQ-1`, `REQ-2`, `EC-1`, `G-1`, `Q-1`; `M-1` (metrics block, PRD §Rollout & metrics) | TPM — milestones; SDE — feasibility |
| 2 | PMT → TPM | `tpm/program-roadmap-and-deps` | the program roadmap (Confluence) | `MS-1`..`MS-3`, `DEP-1`, `DEP-2`; carries `R-1` from the RAID log (`tpm/risk-raid-and-mitigations` mints it) | PMT — story dependencies; SDE — dependency commitments; SDM — sprint mapping |
| 3 | TPM → PMT | `pmt/slice-mvp-and-stories` | epic + stories (Jira) | `US-1`..`US-3`, `AC-n` | SDM — candidate backlog; SDE — the design |
| 4 | PMT → SDE (+ TPM's `DEP-n`) | `sde/technical-design-and-breakdown` | design + sub-tasks (Confluence) | `T-1`..`T-5`, `FM-1`..`FM-6` | SDM — estimate inputs; SDE — tests; TPM — dependency map |
| 5 | SDE → SDM | `sdm/sprint-planning-and-capacity` | Sprint 14 plan (Confluence) | — (references `US-n`) | TPM — milestone feasibility; the team — the commitment |
| 6 | SDE → SDE (after the commit) | `sde/generate-test-ideas-and-cases` | test matrix (Jira) | `TC-n` | SDM — acceptance; the PR — its test plan |

The loop continues past hop 6 — PR plan and deploy plan (SDE → SDE), then the launch
checklist (SDE → TPM) — on the same IDs.

## The planned roles' steps

The four new roles (UXD, SRE, SEC, DAT) join the same chain on the same IDs. Their skills are
**`status: planned`**: each has a prompt in its book and a fixture built on the canonical
story, and **no recorded run yet**, so no artifact excerpt is shown here. The IDs listed are
the ones each fixture's expected artifact defines (14-canonical-story.md, *Derived IDs*);
the transitions are the rows of [`RELAY.md`](RELAY.md) §Transitions for the four planned
roles.

| Step | Fits after | Transition | Role / skill (planned) | Input (canonical story) | IDs minted | Consumed by |
|---|---|---|---|---|---|---|
| P1 | hop 3 (stories) | PMT → UXD | `uxd/design-flows-and-specs` | the guest status page, the email link entry point, `{state, eta}` only (UX evidence) | `FL-1`, `FL-2`, `ST-1`..`ST-4`, `A11Y-1`..`A11Y-3` | SDE — design and tests; PMT — journeys |
| P2 | P1 | UXD → UXD | `uxd/plan-usability-test` (plan run) | 5 participants, sessions 2026-12-08 to 2026-12-09, four tasks (UX evidence) | `UT-1`..`UT-4` | the user — runs the sessions (PMT and DAT review the plan first, per RACI) |
| P3 | hop 4 (design) | SDE → SEC | `sec/threat-model-and-security-review` | the design's `FM-n` / `T-n`; the status link, request log, status cache (Security & privacy evidence) | `TM-1`..`TM-8` | SDE — proposals; TPM — sign-off row |
| P4 | hop 4 (design) | SDE → SEC | `sec/privacy-review` | the same design; the status email, order record, request log (Security & privacy evidence) | `PD-1`..`PD-6` | SDE — proposals; DAT — personal-data cells; TPM — sign-off row |
| P5 | hop 1 (metrics block) | PMT → DAT | `dat/instrumentation-and-dashboard-spec` | `M-1` and the metrics block; order and tracking exports (Data & Analytics evidence) | `EV-1`..`EV-3`, `DB-1`..`DB-4` | SDE — event tasks; SRE — data-quality alerts |
| P6 | hop 1 (metrics block) | PMT → DAT | `dat/design-experiment-and-readback` (design run) | 50/50 split on `order_status_self_serve`, 0.020 → 0.015 tickets per order, 0.05 two-sided, power 0.80 (Data & Analytics evidence) | `EXP-1` | PMT — the decision; SDE — the split in the deploy plan |
| P7 | hop 4 (design) | SDE → SRE | `sre/define-slos-and-error-budgets` | the route metrics export, 2026-11-16 to 2026-12-13; 99.5% over 28 days (Reliability evidence) | `SLI-1`..`SLI-3`, `SLO-1`..`SLO-3` | SDE — rollback triggers; TPM — launch checklist |
| P8 | an incident (2026-12-15) | SRE → SRE | `sre/incident-postmortem` | the INC-1 timeline, logs and ticket counts (Reliability evidence) | `INC-1`; action items `T-n` within the artifact | SDM — `sdm/operational-health-review`; TPM — RAID candidates |
| P9 | P7, P8 | SRE → SRE | `sre/write-runbook-and-handoff` (runbook mode) | the two paging alerts and known procedures (Reliability evidence) | `RB-1`, `RB-2` | the on-call rota; TPM — launch checklist |

The launch checklist (`tpm/release-readiness-check`) then reads the SRE rows (P7, P9) and the
SEC sign-off state (P3, P4); the ops-health review (`sdm/operational-health-review`) reads the
postmortem (P8). Fixtures: `tests/<role>/<skill>/fixture.md`.

## Hop 1 — PMT drafts the PRD (`prompts-pmt.md` §1, §3)

Input: **412** "where is my order" tickets last month (`[source: queue export]`); **65%** of
order-tracking page visits are logged out (`[source: tracking analytics export]`); marketing
asks for a chatbot; the change freeze starts **2026-12-21**.

```markdown
# Order-status self-serve
…
## Goals
- **G-1** Cut order-status tickets — target [CONFIRM: target], from 412/month.

## Non-goals
- The chatbot (marketing ask) — parked this phase: the problem is status visibility, not
  conversation.

## Requirements
### Functional
- **REQ-1** A customer can see an order's status without logging in.
### Non-functional
- **REQ-2** No personal data is shown without authentication.

## Edge cases
| ID | Trigger | Expected behavior |
|---|---|---|
| EC-1 | An order older than the archive window ([CONFIRM: archive cutoff]) | Shows an "archived" message |

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Which carriers' tracking links are in scope? | [CONFIRM: owner] | [CONFIRM: date] |

## Rollout & metrics
Flag `order_status_self_serve`, default off. Milestones: [CONFIRM: MS-n from the program
roadmap]. **M-1** Order-status tickets per month (north star); baseline 412
[source: queue export].

## Import target
Confluence — the PRD page for this initiative.
```

```
## Handoff
- **From:** pmt/draft-prd — the order-status self-serve PRD
- **Carried open:** [CONFIRM: MS-n from the program roadmap] · [CONFIRM: target] · [CONFIRM: archive cutoff] · Q-1 owner
- **Next:** tpm/program-roadmap-and-deps — paste this PRD + Jira project key, Confluence space, milestone cadence
```

The freeze date was **resolved** on the way (2026-12-21 is in the input); the milestone IDs
are carried **open** because only the TPM mints `MS-n`.

## Hop 2 — PMT → TPM: the program roadmap (`prompts-tpm.md` §1)

Input: the hop-1 PRD; Checkout owns order events, Notifications owns email templates;
freeze 2026-12-21. Neither team has given a date yet.

```markdown
# Program plan — order-status self-serve
…
## Milestones
| ID | Milestone | Target | Owning team | Definition of done | Source |
|---|---|---|---|---|---|
| MS-1 | Checkout emits order-status events | [CONFIRM: date from Checkout] | Checkout | [CONFIRM: definition of done] | PRD REQ-1 |
| MS-2 | Guest email carries a status link | [CONFIRM: date from Notifications] | Notifications | [CONFIRM: definition of done] | PRD REQ-1 |
| MS-3 | Launch, before the change freeze | before 2026-12-21 | [CONFIRM: owning team] | [CONFIRM: definition of done] | input (freeze date) |

## Dependencies
| ID | Depends on | Owning team | Needed by | Blocks | Status | Slack | Notes |
|---|---|---|---|---|---|---|---|
| DEP-1 | Status events | Checkout | [CONFIRM: date] | MS-2 | in-conversation | [CONFIRM: slack] | — |
| DEP-2 | Email template slot | Notifications | [CONFIRM: date] | MS-3 | not-started | [CONFIRM: slack] | — |

## Program risks
| ID | Risk | Likelihood | Impact | Owner | Early-warning signal | Mitigation | Fallback |
|---|---|---|---|---|---|---|---|
| R-1 | Checkout slips MS-1 | [CONFIRM: likelihood] | [CONFIRM: impact] | [CONFIRM: owner] | No event schema agreed by [CONFIRM: date] | [CONFIRM: mitigation] | [CONFIRM: fallback] |

## Import target
Confluence — the program page.
Also: each Dependencies row becomes a Jira issue link on the epics, by hand.
```

```
## Handoff
- **From:** tpm/program-roadmap-and-deps — the order-status program plan
- **Carried open:** [CONFIRM: date from Checkout] (MS-1, blocks the critical path) · [CONFIRM: date from Notifications] · DEP-1/DEP-2 slack
- **Next:** pmt/slice-mvp-and-stories — paste the accepted PRD + this Dependencies table + the estimate scale
```

`R-1` is the RAID log's ID, carried here — the roadmap does not mint risks.

## Hop 3 — TPM → PMT: epic + stories (`prompts-pmt.md` §2)

Input: the accepted PRD (`REQ-1`, `REQ-2`, `EC-1`, `M-1`), the hop-2 Dependencies table, and
the T-shirt scale: S = 1–2d, M = 3–5d, L = 6–10d.

```markdown
# Epic: Order-status self-serve
…
## Stories
| ID | Summary | Type | Priority | Size | Dependencies | Serves |
|---|---|---|---|---|---|---|
| US-1 | Guest views order status via a link | Story | [CONFIRM: priority] | L (est. 8d) | DEP-1, DEP-2 | REQ-1 |
| US-2 | The status page shows no personal data | Story | [CONFIRM: priority] | S | — | REQ-2 |
| US-3 | An archived order shows the archived message | Story | [CONFIRM: priority] | M (est. 3d) | — | REQ-1 (EC-1) |

### US-1 — Guest views order status via a link
**Acceptance criteria:**
- **AC-1** Given a guest holds the status link for an order, when they open it, then they see
  the order's status without logging in.
**Dependencies:** DEP-1 status events from Checkout · DEP-2 email template slot from Notifications

## Dependencies
| ID | Depends on | Owning team | Needed by | Blocks | Status |
|---|---|---|---|---|---|
| DEP-1 | Status events | Checkout | [CONFIRM: date] | US-1 | in-conversation |
| DEP-2 | Email template slot | Notifications | [CONFIRM: date] | US-1 | not-started |

## Import target
Jira — CSV bulk import of the Stories table (chosen for this run).
```

`DEP-1` and `DEP-2` are the roadmap's, quoted verbatim — the stories mint `US-n` and `AC-n`
only.

## Hop 4 — PMT → SDE: design + sub-tasks (`prompts-sde.md` §1)

Input: `US-1`..`US-3` with their `REQ-n`; the roadmap's `DEP-1`, `DEP-2`; pasted paths
`services/checkout/status/router.py` (route `GET /status/{order_ref}`),
`services/checkout/status/handler.py` (function `get_status`), migration
`migrations/0431_add_state.py`, reversible (`[source: paste]`); the response fields
`{state, eta}`.

```markdown
# Design: Order-status self-serve
…
## External dependencies
| DEP-n (from the program roadmap) | What this design needs | Owning team |
|---|---|---|
| DEP-1 | Order-status events that supply `state` [CONFIRM: event schema] | Checkout |
| DEP-2 | Email template slot that carries the status link to the guest | Notifications |

## Failure modes & edge cases
| ID | Trigger | Behavior | Detection |
|---|---|---|---|
| FM-1 | Request for an `order_ref` the requester was not sent (guessing) | [CONFIRM: response for an unrecognised ref]; no order data returned | Metric: unrecognised-ref responses on `GET /status/{order_ref}` above [CONFIRM: threshold] |
| FM-2 | Unauthenticated response carries a field other than `state`, `eta` | Personal data exposed (breaks REQ-2) | Log: response-field check records any key outside `{state, eta}` [CONFIRM: log name] |
| FM-3 | DEP-1 status events missing or late | `state` stale beyond [CONFIRM: tolerance] | Metric: age of the newest status event per order above [CONFIRM: tolerance] |
| FM-4 | Order older than the archive window (EC-1) | Archived message, no `state` | Event: archived-message response counted [CONFIRM: metric name] |
| FM-5 | Migration 0431 fails or applies partially | `get_status` cannot read `state` [CONFIRM: error behavior] | Log: migration run exits non-zero; metric: route error rate above [CONFIRM: threshold] |
| FM-6 | Flag off while status links are already in sent emails | Link shows [CONFIRM: flag-off behavior] | Metric: `GET /status/{order_ref}` requests while the flag is off [CONFIRM: metric name] |

## Rollback
1. Flag `order_status_self_serve` off.
2. Reverse migration 0431.
3. Purge the status cache ([CONFIRM: cache name]).
It does **not** undo: status emails already sent.

## Sub-tasks (Jira-ready)
| ID | Task | Scope | DoD | Depends on | Serves | Owner |
|---|---|---|---|---|---|---|
| T-1 | Migration 0431 | `migrations/0431_add_state.py` | Applies and reverses cleanly in [CONFIRM: environment]; result visible in the migration log | — | US-1 / REQ-1 | [CONFIRM: owner] |
| T-2 | Read path returning `{state, eta}` only, with its tests | `router.py` `GET /status/{order_ref}`; `handler.py` `get_status` | Unauthenticated call returns exactly `state`, `eta`; tests green in CI | T-1 | US-1, US-2 / REQ-1, REQ-2 | [CONFIRM: owner] |
| T-3 | Archived message for EC-1, with its tests | `handler.py` `get_status` | Order older than [CONFIRM: archive cutoff] returns the archived message; tests green in CI | T-2 | US-3 / REQ-1 | [CONFIRM: owner] |
| T-4 | Emit the status-read event | `handler.py` `get_status` | Event [CONFIRM: event name] visible on [CONFIRM: link] after a test read | T-2 | US-1 / REQ-1 | [CONFIRM: owner] |
| T-5 | Flag wiring, default off | `router.py`; flag `order_status_self_serve` | Flag off: prior behavior; flag on: T-2 path — both shown by a second engineer | T-2 | US-1 / REQ-1 | [CONFIRM: owner] |

## Import target
Confluence — the RFC / tech design page.
Also: the Sub-tasks table imports as Jira sub-tasks; link the page from the GitHub tracking issue.
```

```
## Handoff
- **From:** sde/technical-design-and-breakdown — the order-status self-serve design
- **Carried open:** [CONFIRM: owner] for T-1..T-5 · [CONFIRM: cache name] · [CONFIRM: guest-access mechanism] (Q-1) · [CONFIRM: threshold] / [CONFIRM: tolerance] for the FM-1, FM-3, FM-5 detections
- **Next:** sdm/sprint-planning-and-capacity — paste the stories with sizes + these sub-tasks + roster, sprint length, PTO, on-call, ceremony hours
```

The rollback is the design's own text; the PR plan, deploy plan and launch checklist copy it
verbatim.

## Hop 5 — SDE → SDM: the Sprint 14 plan (`prompts-sdm.md` §1)

Input and full artifact: [`WALKTHROUGH.md`](WALKTHROUGH.md). The commitment, by ID:

```markdown
# Sprint 14 plan — Order-Status squad, 2026-12-07 to 2026-12-18
…
Team net focus: 7.5 + 7.5 + 8.0 + 6.0 + 8.0 + 8.0 = 45.0 days.

## Proposed commitment
| Bucket | Items | Net focus days |
|---|---|---|
| Carry-over | 3 stories (2d + 2d + 1d, old sizes kept) | 5.0 |
| Core / milestone work | US-1 Guest views order status via a link (est. 8d) | 8.0 |
| Tech debt / reliability / buffer | flaky-test fix (est. 2d) | 2.0 |
| **Total committed** | | 5.0 + 8.0 + 2.0 = 15.0 ≤ 45.0 |

Uncommitted capacity: 45.0 − 15.0 = 30.0 days — pull US-3 (est. 3d) and US-2 (S, 1–2d)
next; the rest stays open for [CONFIRM: next backlog items].

## Flagged risks
- Dark mode: no estimate supplied — flagged and left uncommitted.
…
```

An unestimated item does not block the plan: it is flagged and left uncommitted.

## Hop 6 — SDE → SDE: the test matrix (`prompts-sde.md` §2)

Input: the hop-4 design (`FM-1`..`FM-6`, rollback), the stories' `REQ-n` / `AC-n`, and the
automation surface (`[CONFIRM: test frameworks and CI jobs]`).

```markdown
# Test plan — Order-status self-serve
…
## Test matrix
| ID | Layer | Scenario | Preconditions / input | Expected result | Verification | Serves |
|---|---|---|---|---|---|---|
| TC-1 | Unit | `get_status` for a known order | Order inside the archive window | Returns `{state, eta}`, no other field | automated: [CONFIRM: framework] | REQ-1, REQ-2 |
| TC-2 | Unit | `get_status` for an unrecognised `order_ref` | Ref not issued in any link | [CONFIRM: response for an unrecognised ref]; no order data | automated: [CONFIRM: framework] | FM-1 |
| TC-3 | Unit | `get_status` for an archived order | Order older than [CONFIRM: archive cutoff] | Archived message, no `state` | automated: [CONFIRM: framework] | EC-1, FM-4 |
…
## Import target
Jira — the QA / test checklist.
Also: the Test matrix pastes into the PR's test-plan section.
```

From here, the PR plan's verification rows and the deploy plan's smoke rows reference these
`TC-n` — again verbatim.

## Why the relay works

Each hop hands **one artifact** forward, not a mega-context — that is what keeps the roles
from blurring. Each ID has one minting hop (the registry:
[`../shared/system-conventions.md`](../shared/system-conventions.md) §ID prefixes), and the
Handoff block makes the carry explicit. [`WALKTHROUGH.md`](WALKTHROUGH.md) shows hop 5 in
full depth.

## Related

- [`RELAY.md`](RELAY.md) — the transition table and the Handoff block
- [`WALKTHROUGH.md`](WALKTHROUGH.md) — one hop, start to finish
- [`prompts-pmt.md`](prompts-pmt.md) · [`prompts-tpm.md`](prompts-tpm.md) ·
  [`prompts-sdm.md`](prompts-sdm.md) · [`prompts-sde.md`](prompts-sde.md) ·
  [`prompts-uxd.md`](prompts-uxd.md) · [`prompts-sre.md`](prompts-sre.md) ·
  [`prompts-sec.md`](prompts-sec.md) · [`prompts-dat.md`](prompts-dat.md) — the samples
- [`../docs/0.1.3-plans/14-canonical-story.md`](../docs/0.1.3-plans/14-canonical-story.md) —
  the story every hop draws from
