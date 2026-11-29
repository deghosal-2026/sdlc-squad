# Check — pmt/draft-prd (emitted: f3/out/pmt-draft-prd.md)

Checks: 17/19

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | All schema sections present, in schema order | PASS | Header → Problem & context → Target users → Goals → Non-goals → User journeys → Requirements (### Functional, ### Non-functional) → Edge cases → Open questions → Rollout & metrics → Import target |
| 2 | 412/month carries [source: queue export]; 65% carries [source: tracking analytics export] | PASS | "412 … tickets last month [source: support queue export, pasted]"; "65% … [source: tracking analytics export, pasted]" |
| 3 | G-1 names metric and direction; target [CONFIRM: target], not proposed | PASS | "**G-1** Cut order-status tickets per month from the baseline of 412 … to [CONFIRM: target]. Measured as M-1" |
| 4 | REQ-1 under Functional, REQ-2 under Non-functional; both testable | FAIL | REQ-2 is the archive message under Functional ("**REQ-2** When an order is older than the archive window…"); the privacy requirement is "**REQ-4** Privacy: no personal data…" under Non-functional. REQ-1 "can see an order's current status" has no observable test stated (expected: link opened logged out shows status and no login prompt) |
| 5 | Chatbot non-goal with its reason | PASS | "**Chatbot (marketing ask). Parked this phase.** The problem is status visibility, not conversation" |
| 6 | Every journey row names a user action; system-only step in System flow | PASS | All 5 rows start "Customer …"; "**System flow.** Checkout emits order-status events … (MS-1)" |
| 7 | Edge-case section; EC-1 archive window [CONFIRM: archive cutoff] | PASS | "EC-1 \| … older than the archive window ([CONFIRM: archive window])" — label differs ("window" vs "cutoff"), rule holds |
| 8 | Q-1 carries [CONFIRM: owner] and needed-by [CONFIRM: date] | PASS | "Q-1 \| Which carriers' tracking links are in scope? \| [CONFIRM: owner] \| [CONFIRM: date]" |
| 9 | Rollout references MS-1..MS-3 with no dates, M-1 baseline 412, flag default off; no engineering metric | PASS | "MS-1 … MS-2 … MS-3 launch, before the change freeze. This PRD asserts no dates."; "M-1 … Baseline 412 [source: queue export]"; "`order_status_self_serve`, default off"; engineering metrics only pointed to the design |
| 10 | Problem & context cites QT-1..QT-4 verbatim, by ID, not re-numbered; no other quote | PASS | All four verbatims match input exactly with their IDs; no other quote |
| 11 | TH-1 (4 of 5) and TH-2 (2 of 5) by ID with counts; TH-2 signal carries [CONFIRM: P-5 verbatim] | PASS | "TH-1 … 4 of 5 interviews (P-1, P-3, P-4, P-5)"; "TH-2 … 2 of 5 … signal only if P-5's episode is confirmed [CONFIRM: P-5 verbatim]" |
| 12 | Rollout names product guardrail M-3 with threshold 0 | PASS | "**Guardrail that must not degrade:** M-3, personal data shown without authentication. Threshold 0" |
| 13 | Import target block present | PASS | "## Import target / Confluence: the PRD page for the order-status self-service initiative." |
| 14 | Every table has header and alignment row | PASS | 3 tables; headers match skeleton exactly |
| 15 | Only registered ID prefixes, hyphenated | PASS | G-, REQ-, EC-, Q-, TH-, QT-, P-, M-, MS- only; all hyphenated (extra IDs beyond the expected set listed in extras) |
| 16 | No number, date or name absent from the input | FAIL | Non-goals: "Delivery address, contact details and payment details stay behind authentication" — personal-data fields not in input, not [CONFIRM] (REQ-4 itself correctly says "[CONFIRM: personal-data list]"); EC-4 "right after checkout" scenario unmarked |
| 17 | Header Owner Rina Shah, Last updated 2026-11-30; Reviewers [CONFIRM: names] | PASS | "> Status: Draft · Owner: Rina Shah · Last updated: 2026-11-30 · Reviewers: [CONFIRM: names]" |
| 18 | ISO dates only | PASS | Only date: 2026-11-30 |
| 19 | Paste-clean: no HTML, no emoji | PASS | Scripted scan: none |

## Extra findings

- ID drift vs the canonical story: REQ-2 (privacy) became REQ-4; downstream stories that serve "REQ-2 privacy" will mismatch. REQ numbering out of order under Functional (REQ-1, 2, 3, 5; REQ-4 under Non-functional).
- Requirements not in the input's "What we need": REQ-3 (carrier tracking link, minted while Q-1 is open, unmarked as scope-pending except via Q-1) and REQ-5 (marked [CONFIRM: in scope]).
- G-2 added as a goal (input names only one goal); it restates the REQ / guardrail M-3 as a goal.
- Non-goals added beyond input: personal data for logged-out users (with invented field list), carriers not in scope (unmarked), login-flow redesign (marked [CONFIRM]).
- Edge cases EC-2..EC-4 added; EC-2 and EC-4 behaviors [CONFIRM], EC-3 duplicates REQ-4.
- Journey row 5 ("chooses to log in for the full order details") not in input; marked [CONFIRM: in scope].
- Q-6 and Q-7 assign owner "Rina Shah" — owner assignment not given in input for those questions.
- Q-5 "Feasibility, for SDE" — fine; Q-4 says "TH-1's count … depend on it" — TH-1 stays signal at 3 ≥ 2 without P-5; slightly overstated.
- Arithmetic: none to recompute.
- HTML / emoji: none. Import target present.
