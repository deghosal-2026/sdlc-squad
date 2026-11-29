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
| UXD, Order-Status squad | Priya Nair (owner of the flow spec and the usability test plan) |
| DAT, analyst | Avery Chen |
| Engineers | A–F |
| Customers, interviewees and usability participants | P-n, numbered within each artifact (never named); the interviews' P-1 … P-5 and the usability read-back's P-1 … P-5 are different people |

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

**UX evidence (UXD).** For the `tests/uxd/*` fixtures. All fictional; Priya Nair is in the
People table.

*Flow-spec brief, pasted by Priya Nair, 2026-12-02.*
- One screen this phase: the **guest status page**, route `GET /status/{order_ref}` (from the
  design facts). It shows the response fields **`{state, eta}`** and nothing else (REQ-2).
- One entry point this phase: the **status link in the guest email** (arrives with MS-2).
- States the page must cover: **loading**; **status shown** (`state` and `eta`);
  **archived** (EC-1, copy `[CONFIRM: archive copy]`, window `[CONFIRM: archive cutoff]`);
  **link not recognised** (an unknown `order_ref`, copy `[CONFIRM: error copy]`).
- No login prompt appears on any state of the page (REQ-1, AC-1).
- Trust signal from the survey: open end "looks like a phish" × **3**; SQ-2 trust 1–2 is
  **23 of 137** (9 + 14).
- Accessibility requirements Priya Nair asks for:
  - the order state is given as text, never by colour or icon alone;
  - every link and control on the page is reachable and usable by keyboard;
  - a screen reader announces the state when the page finishes loading.
- Meridian has **not stated an accessibility standard or conformance level**: it stays
  `[CONFIRM: accessibility standard]`.

*Usability test brief, pasted by Priya Nair, 2026-12-02 (plan run).*
- Decision it informs: whether FL-1 and FL-2 ship as specified or change before MS-3.
- Method: moderated, remote, on a clickable prototype of the guest status page;
  **30 minutes** per session.
- Sessions: **2026-12-08 to 2026-12-09**. Read-back due **2026-12-10**.
- Participants: **5**, recruited from customers who raised a "where is my order" ticket in the
  last 30 days and who were **not** among the 2026-11-16 to 2026-11-20 interviewees. Recruiter:
  `[CONFIRM: recruiter]`. Participants are numbered P-1 … P-5 within the read-back only.
- Moderator: Priya Nair. Observers: Rina Shah (PMT); a DAT observer, not chosen yet as of
  2026-12-02 (`[CONFIRM: name]`).
- Tasks wanted:
  1. From the email link, find out whether your order has shipped.
  2. Find out when it will arrive.
  3. Open the link for an older order and say what you would do next.
  4. Say whether you would trust this page, and why.
- Success, as Priya Nair defines it: task 1, the participant states the order's state with no
  login and no help; task 2, states the `eta`; task 3, says the order is archived; task 4 is a
  probe, recorded as verbatims, with no pass or fail.
- Pass threshold per task: **not set** (`[CONFIRM: pass threshold]`).
- Consent and recording terms: **not supplied** (`[CONFIRM: consent terms]`).
- Severity scale for usability issues: **not supplied**.

**Derived IDs (UXD).** FL-1, FL-2, ST-1…ST-4 and A11Y-1…A11Y-3 are defined by the expected
artifact of `tests/uxd/design-flows-and-specs/fixture.md`; UT-1…UT-4 by the expected artifact
of `tests/uxd/plan-usability-test/fixture.md`. Downstream fixtures copy them verbatim.

**Reliability evidence (SRE).** Added for the SRE fixtures (`tests/sre/*`). No new person is
named: the SRE persona is the user running the session; responders are engineers A–F. All
times are UTC.

*The route today.* `GET /status/{order_ref}` already serves **logged-in** customers; the guest
path (US-1) is the change. Its callers are the logged-in web order-tracking page and the
mobile app's order screen, which refreshes on every open; the split by caller is not supplied,
so the route's request count is not comparable with the web page-visit count in the DAT
evidence. Traffic and latency below are logged-in traffic only. Guest volume
after launch is unknown (`[CONFIRM: guest volume]`).

*Route metrics export, 2026-11-16 to 2026-12-13 (28 days), `GET /status/{order_ref}`.*

| Measure | Value | Source |
|---|---|---|
| Requests | **1,200,000** | route metrics export |
| 5xx responses | **1,080** | route metrics export |
| Requests completed in 800 ms or less | **1,188,000** | route metrics export |

- Derived: non-5xx share (1,200,000 − 1,080) ÷ 1,200,000 = **99.91%**; fast share 1,188,000 ÷
  1,200,000 = **99.0%**; slow requests 1,200,000 − 1,188,000 = **12,000**.
- The user's own choices: a request is **fast at 800 ms or less**; availability target
  **99.5% over a rolling 28 days**. **No latency target** and **no freshness tolerance** chosen
  yet. **No paging burn-rate thresholds** chosen yet.
- Derived at the export's volume: error budget (1 − 0.995) × 1,200,000 = **6,000** failed
  requests per 28 days; consumed 1,080 ÷ 6,000 = **18.0%**; remaining **4,920**; burn rate
  (1,080 ÷ 1,200,000) ÷ 0.005 = **0.18**.
- SLO doc dated **2026-12-14**.

*Incident INC-1, 2026-12-15 (Sprint 14, week 2; B on call). Stale order status served from the
status cache.* Pasted timeline (consumer log, broker log, support queue export, squad chat,
redacted):

| Time (UTC) | Event | Source |
|---|---|---|
| 08:39 | Message-broker failover (`[CONFIRM: broker name]`) | broker log |
| 08:40 | Status-cache invalidation consumer acknowledges its last message; the process stays up | consumer log |
| 09:25 | First "where is my order" ticket saying the page shows a wrong status | support queue export |
| 10:05 | Support raises it in the squad channel | squad chat |
| 10:12 | B (on call) acknowledges | squad chat |
| 10:20 | Chat: "did someone push to the consumer this morning?" | squad chat |
| 10:30 | B confirms: Checkout's newest status events are current; cached `state` is older | squad chat |
| 10:41 | B runs the manual status-cache purge (the ops-log procedure) | ops log |
| 10:55 | B restarts the invalidation consumer; acknowledgements resume | consumer log |
| 11:25 | No stale reads on spot checks; incident resolved | squad chat |

- Deploy log: **no status-service or consumer deploy on 2026-12-14 or 2026-12-15**.
- Requests to the route 08:40 to 10:41: **4,840** (route metrics export). How many were served a
  stale `state`: **not measured**.
- 5xx responses 08:40 to 11:25: **0** (route metrics export).
- "Where is my order" tickets citing a wrong status, 09:25 to 11:25: **7** (support queue export).
- Detected by customer tickets; no alert fired. Severity: **not assigned**.
- The consumer has no resubscribe-on-failover behavior (consumer log: no reconnect attempt
  after 08:40).
- The guest path was not live (flag `order_status_self_serve` off), so only logged-in traffic
  was affected.
- Postmortem written **2026-12-16**.
- Derived: start to acknowledge 08:40 → 10:12 = **92 min**; start to mitigate 08:40 → 10:41 =
  **121 min**; start to resolve 08:40 → 11:25 = **165 min**; acknowledge to mitigate **29 min**; first ticket to acknowledge 09:25 → 10:12 = **47 min**;
  support raises it to acknowledge 10:05 → 10:12 = **7 min**.

*Alert config (paste, as of 2026-12-17).* `status-cache-consumer-stalled` was added on
**2026-12-16**, after INC-1, as the postmortem's alerting action; the 15-minute value is the
user's choice. Before that date no alert watched the consumer.

| Alert | Fires when | Pages |
|---|---|---|
| `status-route-5xx` | 5xx share of `GET /status/{order_ref}` above **2%** over **10 minutes** | on call |
| `status-cache-consumer-stalled` | the status-cache invalidation consumer acknowledges no message for **15 minutes** | on call |

- Known procedures: the manual status-cache purge (ops log); flag `order_status_self_serve` off
  (design §Rollback step 1). The consumer restart command, dashboard links, paging tool and the
  broker's owning team are not supplied.
- Escalation contacts: Checkout events, **Dana Ruiz**; the squad, **Morgan Diaz**.
- Runbook dated **2026-12-17**.

**Derived IDs (SRE).** SLI-1…SLI-3 and SLO-1…SLO-3 are defined by the expected artifact of
`tests/sre/define-slos-and-error-budgets/fixture.md`; INC-1 is the incident above, minted by
`tests/sre/incident-postmortem/fixture.md`; RB-1 and RB-2 are defined by
`tests/sre/write-runbook-and-handoff/fixture.md`. Downstream fixtures copy them verbatim.

**Security & privacy evidence (SEC).** Added 2026-11-28 for the `sec` fixtures. The
pastes the threat model and privacy review reason over. No number, period or name is added;
every unknown below stays `[CONFIRM]` in the artifacts.

- **Status link.** The guest status email (MS-2, DEP-2) carries a link to
  `GET /status/{order_ref}`. The `order_ref` is in the link's path. How the link proves the
  guest may see the order is not agreed: it is the design's open question on the guest-access
  mechanism.
- **Status email.** Notifications sends it to the email address on the order. Its body
  carries the customer's first name, the `order_ref` and the status link. A sent email
  cannot be recalled (consistent with §Rollback: it does not undo status emails already sent).
- **Order record.** `get_status` reads the order record held by Checkout. Besides `state` and
  `eta`, the record holds the customer's name, email address and shipping address; field
  names not supplied. The user treats name, email address and shipping address as personal
  data (this is what REQ-2 protects).
- **Request log.** The platform request log records each `GET /status/{order_ref}` with its
  full path (so the `order_ref`), the client IP address and the user agent. It ships to the
  shared log store; the store's name is not supplied. Its retention is not known to the user.
- **Status cache.** Holds `{state, eta}` keyed by `order_ref`. Expiry not supplied. §Rollback
  step 3 purges it.
- **Request limit.** The design paste names no request limit on `GET /status/{order_ref}`,
  and the user has no limit value.
- **Service-to-service auth.** How Checkout's status events (DEP-1) authenticate to the
  status service is not supplied. How the status email's sender is authenticated is not
  supplied.
- **Reviewers.** No security or privacy reviewer is named, and no written sign-off exists.
  The launch sign-off list (PMT Rina Shah, SDM Morgan Diaz, SDE `[CONFIRM: name]`) is
  unchanged by this page; adding a SEC row is the release-readiness change (NR7).
- **Legal.** No legal or privacy counsel contact is supplied. Whether `order_ref`, the client
  IP address or the user agent is personal data, and the lawful basis for each element, are
  `[CONFIRM: legal]`.

**Data & Analytics evidence (DAT).** For the `tests/dat/*` fixtures. All names and numbers are
fictional; Avery Chen is in the People table.

- **Orders last month: 20,600** (`[source: order export]`). With the 412 tickets, the
  ticket rate is 412 ÷ 20,600 = **0.020 tickets per order**. Whether the 412 tickets are
  412 distinct orders is not supplied (`[CONFIRM]`).
- **Order-tracking page visits last month: 18,000** (`[source: tracking analytics export]`).
  At 65% logged out, that is 18,000 × 0.65 = **11,700 logged-out visits**.
- Every "where is my order" ticket in the queue export carries its **order reference**
  (`[source: queue export]`), so a ticket can be traced to its order.
- **Experiment split (proposed by DAT, agreed by Rina Shah):** orders randomized **50/50** by
  order on the flag `order_status_self_serve`; treatment orders get the guest status link,
  control orders get today's experience. At last month's volume that is 20,600 ÷ 2 =
  **10,300 orders per arm per month**.
- **Decision rule inputs (given by Rina Shah):** the smallest effect worth acting on is a
  **25% relative reduction** in tickets per order (0.020 to 0.015); significance level
  **0.05 two-sided**; power **0.80**. The experiment's decider is **Rina Shah**.
- Not supplied: the experiment's start date, the ticket attribution window (days from order
  to ticket), December order volume, and whether a flag split counts as a change under the
  freeze from 2026-12-21. These stay `[CONFIRM]`.
- **Decision the experiment informs (Rina Shah):** whether to widen `order_status_self_serve`
  from the experiment split to all orders.
- No other dashboard tool, query table or emitting owner is supplied; those stay `[CONFIRM]`.

**Derived IDs (SDE).** FM-1…FM-6, T-1…T-5 and TC-1…TC-15 are defined by the expected
artifacts of `tests/sde/technical-design-and-breakdown/fixture.md` and
`tests/sde/generate-test-ideas-and-cases/fixture.md`. Downstream fixtures copy them
verbatim; those two fixtures are their source.

**Derived IDs (PMT).** TH-1, TH-2 and QT-1…QT-4 are defined by the expected artifact of
`tests/pmt/customer-discovery-and-synthesis/fixture.md`. Downstream fixtures (the PRD) copy
them verbatim; that fixture is their source. M-1…M-3 (names, definitions, sources, owner) are
defined by the expected artifact of `tests/pmt/define-success-metrics/fixture.md`; downstream
fixtures (DAT) copy them verbatim.

**Derived IDs (SDM).** The ops-health review's remediation tickets T-1…T-5 are defined by the
expected artifact of `tests/sdm/operational-health-review/fixture.md`. They are numbered within
that artifact, so a downstream fixture always cites them as "ops-health review (Sprint 13)
T-n", never as a bare T-n.

**Derived IDs (SEC, DAT).** TM-1…TM-8 are defined by
`tests/sec/threat-model-and-security-review/fixture.md`; PD-1…PD-6 by
`tests/sec/privacy-review/fixture.md`; EXP-1 by
`tests/dat/design-experiment-and-readback/fixture.md`; EV-1…EV-3 and DB-1…DB-4 by
`tests/dat/instrumentation-and-dashboard-spec/fixture.md`. Downstream fixtures copy them
verbatim.

## Rules for using this page

- A fixture **input** contains only facts from this page. Its **expected artifact** may contain
  only facts from its own input, or `[CONFIRM: …]`.
- Numbers are re-added by script (L9) when the fixture is rebuilt; this page's sums are the
  reference.
- A new fact needed by a fixture is added here first, in the same change.
