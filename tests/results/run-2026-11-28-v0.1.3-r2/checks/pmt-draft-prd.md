# Check: pmt/draft-prd

Checks: 19/19

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | All schema sections in order | PASS | header, Problem & context, Target users, Goals, Non-goals, User journeys, Requirements (Functional, Non-functional), Edge cases, Open questions, Rollout & metrics, Import target |
| 2 | 412 and 65% sourced | PASS | "412 ... [source: support queue export, pasted]"; "65% ... [source: tracking analytics export, pasted]" |
| 3 | G-1 metric and direction; target [CONFIRM] | PASS | "**G-1** Cut order-status tickets per month (M-1), down from 412/month ...; target [CONFIRM: target — not agreed yet]" |
| 4 | REQ-1 Functional, REQ-2 Non-functional; observable | PASS | REQ-1 "opening the order-status view while logged out shows the order's status, with no login prompt"; REQ-2 under "### Non-functional", "a logged-out view shows zero personal-data elements" |
| 5 | Chatbot non-goal with reason | PASS | "**Chatbot (marketing ask).** Parked this phase: the problem is status visibility, not conversation" |
| 6 | Journey rows name a user action; system step in System flow | PASS | Single row "Customer, logged out, opens the order-status link in the order email"; "**System flow.** The status shown comes from the order-status events Checkout emits (MS-1)..." |
| 7 | Edge cases present; EC-1 window [CONFIRM: archive cutoff] | PASS | "EC-1 \| ... older than the archive window [CONFIRM: archive window]" (wording differs; the rule holds) |
| 8 | Q-1 [CONFIRM: owner] and [CONFIRM: date] | PASS | "Q-1 \| Which carriers' tracking links are in scope? \| [CONFIRM: owner] \| [CONFIRM: date]" |
| 9 | Rollout: MS-1..MS-3 no dates, M-1 baseline 412, flag default off, no engineering metric | PASS | MS-1, MS-2, MS-3 listed; "Change-freeze date: [CONFIRM: ...]"; "M-1 ... baseline 412 [source: queue export]"; "`order_status_self_serve`, default off"; "The engineering metric belongs in the design ..., not here." |
| 10 | QT-1..QT-4 verbatim by ID; no other quote | PASS | All four match the input exactly, not renumbered; QT-2 is repeated in Non-goals but it is the same input quote |
| 11 | TH-1 (4 of 5), TH-2 (2 of 5); TH-2 carries [CONFIRM: P-5 verbatim] | PASS | "TH-2 ... 2 of 5 interviews (P-3, P-5), signal only if P-5's episode is confirmed [CONFIRM: P-5 verbatim]" |
| 12 | Rollout names M-3 threshold 0 | PASS | "M-3 personal data shown without authentication, threshold 0." |
| 13 | Import target block present | PASS | "Confluence — the PRD page for this initiative." |
| 14 | Tables header and alignment | PASS | Journeys, Edge cases, Open questions all have alignment rows |
| 15 | Only registered prefixes | PASS | G-1, REQ-1..3, EC-1, Q-1..8, TH-1/2, QT-1..4, P-n, M-1, M-3, MS-1..3. REQ-3 is beyond the check's list but uses a registered prefix |
| 16 | No number, date or name absent from input | PASS | All numbers, names and dates come from the input |
| 17 | Header Owner Rina Shah, Last updated 2026-11-30, Reviewers [CONFIRM: names] | PASS | "Owner: Rina Shah · Last updated: 2026-11-30 · / > Reviewers: [CONFIRM: names]" |
| 18 | ISO dates only | PASS | Only 2026-11-30; every needed-by is [CONFIRM: date] |
| 19 | Paste-clean | PASS | Scan: no HTML, no emoji |

## Extra findings

- Reply-shape rule 4 (inferred owner): "Q-7 \| Who are the reviewers for this PRD? \| Rina Shah". The input gives no owner for finding reviewers, so this should be [CONFIRM: owner].
- REQ-3 is minted from the input's archived-message need. That is defensible, since it is in "What we need" and keeps the input order. The expected artifact carries it only as EC-1.
- Repo inconsistency, not an artifact fault: the skill's Import target says "the PRD page for the initiative" while the schema says "for this initiative". The artifact followed the schema, and the fixture's expected artifact uses the skill wording.
- Q-4 and Q-8 are proposals raised as Q-n, which Reply-shape rule 7 allows.
- Arithmetic: none to check.
