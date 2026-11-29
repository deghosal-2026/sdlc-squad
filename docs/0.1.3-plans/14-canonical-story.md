# 14 — The canonical story: one Meridian feature, every fixture and example

> **Status (2026-11-28):** the single source for F2, F4 and F15. Every fixture
> (`tests/<role>/<skill>/fixture.md`), every worked example in a `SKILL.md`, the WALKTHROUGH,
> FEATURE-RELAY and the prompt books draw their facts **from this page only**. A fact not
> here is `[CONFIRM: …]` in the artifact, or is added here first. Everything is fictional.

## Why

The full review ([11](11-full-review.md) F4) found the fixtures contradicting each other:
- Sprint 14 has 3 carry-overs in one place and 2 in another.
- The capacity gap is 0 in the plan and 3 days in the scope cut.
- The same change is 3 PRs in one fixture and 1 in another.
- The payload is `packages[]`, `boxes[]` or `{state, eta}`.
- US-4 means two different stories.
- MS-1 collides with the change freeze.

One story fixes all of that.

## The company and the problem

- **Meridian Outfitters**, an online outdoor-gear retailer (fictional).
- **Problem:** customers cannot see where their order is without logging in. Support received
  **412** "where is my order" tickets last month (`[source: queue export]`). **65%** of
  order-tracking page visits are logged out (`[source: tracking analytics export]`).
- **Ask from marketing:** a chatbot. It is a **non-goal** for this phase (parked: the problem
  is status visibility, not conversation).
- **Teams:** *Checkout* (owns order events), *Notifications* (owns email templates), and the
  *Order-Status squad* (builds the feature; engineers A–F).

## PRD facts (PMT)

| ID | Fact |
|---|---|
| G-1 | Cut order-status tickets — target `[CONFIRM: target]`, from 412/month |
| M-1 | Order-status tickets per month (north star); baseline 412 `[source: queue export]` |
| REQ-1 | A customer can see an order's status without logging in |
| REQ-2 | No personal data is shown without authentication |
| EC-1 | An order older than the archive window shows an "archived" message — window `[CONFIRM: archive cutoff]` |
| Q-1 | Which carriers' tracking links are in scope? — owner `[CONFIRM: owner]` |
| Non-goal | The chatbot (marketing ask, parked this phase) |
| Flag | `order_status_self_serve`, default off |

## Program facts (TPM)

| ID | Fact |
|---|---|
| MS-1 | Checkout emits order-status events — date `[CONFIRM: date from Checkout]` |
| MS-2 | Guest email carries a status link — date `[CONFIRM: date from Notifications]` |
| MS-3 | Launch, before the change freeze |
| Freeze | Change freeze from **2026-12-21** |
| DEP-1 | Status events · owning team Checkout · blocks MS-2 · status in-conversation |
| DEP-2 | Email template slot · owning team Notifications · blocks MS-3 · status not-started |
| R-1 | Checkout slips MS-1 — signal: no event schema agreed by `[CONFIRM: date]` |

## Stories (PMT)

| ID | Story | Serves | Size (T-shirt: S = 1–2d, M = 3–5d, L = 6–10d) |
|---|---|---|---|
| US-1 | Guest views order status via a link | REQ-1 | L (est. 8d) |
| US-2 | The status page shows no personal data | REQ-2 | S |
| US-3 | An archived order shows the archived message | REQ-1 (EC-1) | M (est. 3d) |

## Sprint 14 (SDM) — the arithmetic every artifact must reproduce

**Inputs:**
- Sprint 14 runs **2026-12-07 to 2026-12-18**: 10 working days, **8 focus hours per day**.
- Engineers **A–F**.
- Ceremonies and standing meetings: **6 h/week each**. 12 h ÷ 8 h = **1.5 days** per sprint.
- On-call: **A in week 1, B in week 2**, about **0.5 day** each.
- Support / interrupt buffer: **0.5 day each**.
- **D on PTO 2026-12-10 and 2026-12-11** (2 days).
- Carry-over: **3 stories, 2d + 2d + 1d = 5d**, kept at their old sizes (ORD-101…ORD-103).
- Candidates: **US-1 (est. 8d)**, **flaky-test fix (est. 2d)**, **dark mode (no estimate)**.

| Engineer | Gross | − PTO | − Meetings | − On-call / support | = Net focus |
|---|---|---|---|---|---|
| A | 10 | 0 | 1.5 | 0.5 + 0.5 | 7.5 |
| B | 10 | 0 | 1.5 | 0.5 + 0.5 | 7.5 |
| C | 10 | 0 | 1.5 | 0.5 | 8.0 |
| D | 10 | 2 | 1.5 | 0.5 | 6.0 |
| E | 10 | 0 | 1.5 | 0.5 | 8.0 |
| F | 10 | 0 | 1.5 | 0.5 | 8.0 |

- **Team net focus:** 7.5 + 7.5 + 8.0 + 6.0 + 8.0 + 8.0 = **45.0 days**.
- **Committed:** carry-over 5.0 + US-1 8.0 + flaky-test fix 2.0 = **15.0 ≤ 45.0**.
- **Uncommitted:** **30.0 days**. Pull US-3 (3d) and US-2 (S), then state why the rest stays
  open (`[CONFIRM: next backlog items]`).
- **Flagged:** dark mode is unestimated, so it is listed and not committed.

**Scope-cut scenario (the launch-week re-plan).** A mid-sprint re-plan of Sprint 14's final
week, kept separate from the Sprint 14 plan so it never contradicts it:
- The re-plan covers **2026-12-14 to 2026-12-18** (5 days, the last before the freeze). Net
  focus for that week is **20.0 days**, given.
- Wanted: US-3 3d + carrier deep-link 4d + launch hardening 10d + docs 2d + dark-mode spike
  3d = **22.0 days**.
- **Gap: 2.0 days.**
- PMT value order (Rina Shah): **US-3, launch hardening, carrier deep-link, docs, dark-mode
  spike**.
- Q-1's owner is still `[CONFIRM: owner]` as of 2026-12-14.

## Design facts (SDE)

**Pasted paths (synthetic):**
- `services/checkout/status/router.py`, route `GET /status/{order_ref}`
- `services/checkout/status/handler.py`, function `get_status`
- migration `migrations/0431_add_state.py`, reversible (`[source: paste]`)

**Contract.** The response fields are `[CONFIRM: response fields]` until the paste supplies
them. When a fixture needs them, the input supplies **`{state, eta}`** and nothing else.

**PR split.** The change ships as three PRs, in this order:
1. migration 0431
2. read path with its tests
3. flag wiring, default off

The PR-plan fixture covers **PR 2**. In design terms, PR 1 is T-1 (migration), PR 2 is T-2,
T-3 and T-4 (read path, archived message, status-read event), and PR 3 is T-5 (flag wiring).
The new event is called the "status-read event" `[CONFIRM: event name]` everywhere.

**Rollback** (the design's own text; every downstream artifact copies it verbatim):
1. Flag `order_status_self_serve` off.
2. Reverse migration 0431.
3. Purge the status cache (`[CONFIRM: cache name]`).

It does **not** undo: status emails already sent.

## Supporting evidence (added 2026-11-28 for the fixture rebuild)

The pastes the skills reason over. Fixture inputs may quote these; everything else stays
`[CONFIRM]`. All names are fictional.

**People.**

| Role | Name |
|---|---|
| PMT | Rina Shah (also the owner of M-1…M-3) |
| TPM, program owner | Sam Ortiz |
| SDM, Order-Status squad | Morgan Diaz |
| Checkout contact | Dana Ruiz |
| Notifications contact | Lee Park |
| Engineers | A–F |
| Customers and interviewees | P-1 … P-5 only (never named) |

**Dates.**
- PRD last updated **2026-11-30**.
- Roadmap and RAID last updated **2026-12-01**.

**Customer evidence (PMT).**
- Five interviews, **P-1…P-5**, held 2026-11-16 to 2026-11-20. Interviewees are support-ticket
  submitters from the last 30 days; the window was stated by the user.
- Signal threshold (the user's definition): **at least 2 independent sources**.
- Verbatims:
  - P-1: "I had to log in just to see if it shipped."
  - P-2: "I don't want to chat, I want the tracking number."
  - P-3: "The email link sent me to a login page."
  - P-4: "I called because the page showed nothing without an account."
- Mentions: **4 of 5** mention the login wall (P-1, P-3, P-4, P-5); **2 of 5** mention the email
  link (P-3, P-5).
- Survey: **600 invited, 137 responded** (22.8%), **SQ-1 to SQ-2**.
  - SQ-1, "Did you try to check an order's status without logging in last month?": yes **96**,
    no **41**.
  - SQ-2, trust in a no-login status page (1–5): 1: **9**, 2: **14**, 3: **38**, 4: **46**,
    5: **30**. Sum 137.
  - Open end: "looks like a phish" × **3**.
  - Cross-tab: trust 4–5 is **58 of 96** among SQ-1 yes and **18 of 41** among SQ-1 no.
    58 + 18 = 76 = 46 + 30.

**Asks (PMT).**

| Ask | Source | Reach / quarter | Impact | Confidence | Effort |
|---|---|---|---|---|---|
| Order-status self-serve | support queue | 1,236 (412 × 3) | 2 | 80% | `[CONFIRM: SDE/SDM estimate]` |
| Carrier deep-link | support, 10 per month | 30 | 1 | 50% | `[CONFIRM]` |
| Dark mode | sales, 1 asker | `[CONFIRM]` | 0.5 | 50% | `[CONFIRM]` |
| Chatbot | marketing | — | — | — | PRD non-goal |

- Pre-scores (R × I × C): order-status **1,977.6**; carrier deep-link **15.0**; dark mode
  `[CONFIRM]`.

**Program (TPM).**
- **MS-1** target **2026-12-04** (Checkout's own date, from Dana Ruiz, 2026-11-27). MS-1 was
  **done 2026-12-04**: events emitted, ticket **ORD-90**.
- **DEP-1** needed by **2026-12-07**; Checkout ready **2026-12-04**, so slack is **3 days**.
- **DEP-2** needed by **2026-12-14**; Notifications has **given no ready date**, so slack is
  unknown.
- **MS-3** target **2026-12-18** (owning team: the Order-Status squad).
- **RAID, 2026-12-01:**
  - Every RAID row is **status open** as of 2026-12-01.
  - R-1: likelihood **M**, impact **H** (score 2 × 3 = **6**). Mitigation owner Dana Ruiz.
    Signal: no event schema agreed by 2026-11-30.
  - R-2 (DEP-2 not started): likelihood **H**, impact **H** (score **9**). Mitigation owner Lee
    Park. Signal: template slot not booked by 2026-12-09.
  - A-1: migration 0431 is reversible. Verified by engineer C on staging, by 2026-12-08.
  - I-1: Q-1 has no owner. Next action: Rina Shah to assign one by 2026-12-03.
- **Status review, 2026-12-04 (the previous one):** MS-1 green; DEP-2 yellow (owner Lee Park,
  mitigation open); R-1 yellow.
- **Status review, 2026-12-18 (the current one):**
  - MS-1 done 2026-12-04 (ORD-90).
  - DEP-2 still not started as of 2026-12-16 (note from Lee Park).
  - R-1 closed, because MS-1 is done.
  - R-2 has its mitigation owner, Lee Park.
- **Launch guardrail:** M-3 (personal data shown without authentication). Threshold **0**,
  given by Rina Shah.
- **Launch sign-offs required:** PMT Rina Shah, SDM Morgan Diaz, SDE `[CONFIRM: name]`.

**Squad evidence (SDM).**

*Done-ticket exports.* Sprint 13 runs 2026-11-23 to 2026-12-04.

| Key | Item | Size | Sprint | State at sprint end | Reopened |
|---|---|---|---|---|---|
| ORD-97 | Guest-page copy | 2d | 13 | done | yes |
| ORD-98 | Tracking-link fix | 1d | 13 | done | no |
| ORD-99 | Status query index | 3d | 13 | done | no |
| ORD-100 | Error-page copy | 1d | 13 | done | yes |
| ORD-101 | Carry-over story 1 | 2d | 14 | done | yes |
| ORD-102 | Carry-over story 2 | 2d | 14 | done | no |
| ORD-103 | Carry-over story 3 | 1d | 14 | done | no |
| ORD-110 | US-1 | 8d | 14 | **in review**, carried to the next sprint | no |
| ORD-111 | Flaky-test fix | 2d | 14 | done | no |

- Sprint 13: 7.0 days done, 2 of 4 reopened.
- Sprint 14: 7.0 days of 15.0 committed done (2.0 + 2.0 + 1.0 + 2.0), 1 of 4 reopened, ORD-110
  (8.0 days) carried.

*Standup board, 2026-12-14 (Sprint 14, day 6).*

| Item | Assignee | State | Blocker |
|---|---|---|---|
| ORD-110 (US-1) | A | in progress | DEP-2 email template slot (Notifications, Lee Park), open since **2026-12-09**, escalate to Sam Ortiz |
| ORD-101 | C | in review | — |
| ORD-102 | E | done 2026-12-11 | was waiting on review since 2026-12-10; closed 2026-12-11 by F |
| ORD-111 | D | in progress | — |

- Team norms: a **15-minute** timebox, board order, a round item over **2 minutes** goes to the
  parking lot, and escalation at **2 working days**.

*Ops evidence, Sprint 13, at 8 h per day.*

| Item | Count | Cost per occurrence | Counted by | Source |
|---|---|---|---|---|
| Manual status-cache purge | 6 | 2.0 h | A | ops log |
| "Where is my order" escalations | 8 | 1.0 h | B | support queue export |
| `test_status_guest` flaky | 8 of 40 runs | 0.5 h | C | CI run history; last blocked merge ORD-99, 2026-12-02 |
| Duplicate status emails | 3 tickets | not counted | — | support queue export |
| Review turnaround | 4 PRs: 26 h, 4 h, 30 h, 8 h | — | — | PR history |

- Proposed remediation owners: A (cache purge), C (flaky test).

**Derived IDs (SDE).** FM-1…FM-6, T-1…T-5 and TC-1…TC-15 are defined by the expected
artifacts of `tests/sde/technical-design-and-breakdown/fixture.md` and
`tests/sde/generate-test-ideas-and-cases/fixture.md`. Downstream fixtures copy them
verbatim; those two fixtures are their source.

**Derived IDs (PMT).** TH-1, TH-2 and QT-1…QT-4 are defined by the expected artifact of
`tests/pmt/customer-discovery-and-synthesis/fixture.md`. Downstream fixtures (the PRD) copy
them verbatim; that fixture is their source.

## Rules for using this page

- A fixture **input** contains only facts from this page. Its **expected artifact** may contain
  only facts from its own input, or `[CONFIRM: …]`.
- Numbers are re-added by script (L9) when the fixture is rebuilt; this page's sums are the
  reference.
- A new fact needed by a fixture is added here first, in the same change.
