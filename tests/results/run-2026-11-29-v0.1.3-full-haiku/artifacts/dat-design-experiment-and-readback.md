# Experiment design: EXP-1 widen order_status_self_serve to all orders
Kit 0.1.3 · Skill dat/design-experiment-and-readback · Schema experiment@0.1.3

> Status: Draft · Owner: Avery Chen (analyst, DAT) · Last updated: [CONFIRM: date] ·
> Decider: Rina Shah (PMT) · Run: design

## Decision this informs
Whether to widen the flag `order_status_self_serve` from the experiment split to all orders. Decider: Rina Shah (PMT).

## Hypothesis
**EXP-1:** If orders get the guest status link (flag `order_status_self_serve` on), then M-1 (order-status tickets, expressed per order) will fall by 25% relative, from 0.020 to 0.015 per order, for orders in the split, because 65% of order-tracking page visits are logged out (tracking analytics export) and customers cannot see where their order is without logging in (problem statement).

## Metrics
| Role | Metric | Name (verbatim from the metrics block) | Unit of analysis | Baseline | Source |
|---|---|---|---|---|---|
| Primary | M-1 | Order-status tickets per month | Order (tickets per order, derived) [CONFIRM: ticket attribution window] | 412 per month; 0.020 per order (412 ÷ 20,600) [CONFIRM: same calendar month for ticket count and order count] | Queue export: "where is my order" tickets, each with its order reference |
| Guardrail | M-3 | Personal data shown without authentication (REQ-2) | Status-page view | threshold: 0 (given by Rina Shah) | Status-page views showing a personal-data field / status-page views [CONFIRM: M-3 source] |
| Diagnostic | M-2 | Logged-out tracking visits that reach the self-serve status page | Visit | [CONFIRM: M-2 baseline] | Guest-link views / logged-out order-tracking page visits [CONFIRM: M-2 source]; role not stated in the input [CONFIRM: PMT to confirm M-2 role] |

## Design
| Field | Value | Source |
|---|---|---|
| Unit of randomization | Order | Input: "orders randomized 50/50 by order" [CONFIRM: randomize by order or by customer, to limit spillover between a customer's orders] |
| Arms and split | 50/50. Treatment: guest status link. Control: today's experience. | Input |
| Eligibility | [CONFIRM: eligibility; the input gives the decision (all orders) but not the experiment population] | Input (silent) |
| Exposure mechanism | Flag `order_status_self_serve` | Input |
| Start date | [CONFIRM: start date] | Not supplied |
| Planned analysis | Two-sided comparison of tickets per order between arms, alpha 0.05, read once at the planned n per arm (10,783) | Input (significance level, power); skill rule (read once) |
| Dependency gate | Guest email link depends on DEP-2 (email template slot, Notifications); treatment cannot be exposed until DEP-2 is ready [CONFIRM: DEP-2 ready date from the program roadmap] | Input |

## Sample size
| Input | Value | Source |
|---|---|---|
| Baseline rate | 0.020 per order (412 ÷ 20,600) [CONFIRM: same calendar month; CONFIRM: outcome definition, one ticket per order at most or a count] | Queue export (412); order export (20,600 orders last month) |
| Smallest effect worth acting on | 25% relative: 0.020 to 0.015, absolute 0.005 | Rina Shah |
| Significance level | 0.05, two-sided (z = 1.96) | Input |
| Power | 0.80 (z = 0.84) | Input |
| Eligible units per arm per period | 10,300 per arm per month (20,600 orders ÷ 2) [CONFIRM: eligibility; CONFIRM: December order volume] | Order export, assuming all last month's orders are eligible |

Formula: two-proportion sample size per arm: n = (z_(α/2) × √(2p̄q̄) + z_β × √(p1q1 + p2q2))² ÷ (p1 − p2)², where p̄ = (p1 + p2) ÷ 2 and q = 1 − p.

Computation:
- p1 = 0.020, p2 = 0.015, p̄ = 0.0175, q̄ = 0.9825
- 2p̄q̄ = 0.0343875; √ = 0.18544; z_(α/2) × √ = 1.96 × 0.18544 = 0.36346
- p1q1 = 0.0196, p2q2 = 0.014775, sum = 0.034375; √ = 0.18541; z_β × √ = 0.84 × 0.18541 = 0.15574
- Sum = 0.36346 + 0.15574 = 0.51920; squared = 0.26957
- (p1 − p2)² = 0.005² = 0.000025
- n = 0.26957 ÷ 0.000025 = 10,782.7, rounded up to 10,783 per arm

Result: 10,783 per arm, 21,566 in total. Duration: at last month's volume (20,600 orders per month, about 687 per day over an assumed 30-day month [CONFIRM: days in last month]), 21,566 orders take about 31.4 days, so 32 days of exposure. [CONFIRM: December order volume; the 32 days is at last month's rate.] The change freeze from 2026-12-21 falls 22 days after 2026-11-29; at about 687 orders per day that is about 15,100 orders, short of 21,566 (see Risks).

## Stop rules
| Rule | Trigger | Action | Decider |
|---|---|---|---|
| Guardrail breach | Any M-3 value above 0 (personal data shown without authentication) | Stop the experiment at once. [CONFIRM: stop action, for example flag off for treatment orders] | Rina Shah (PMT) [CONFIRM: stop authority] |
| Primary read | Planned n reached: 10,783 per arm | Read M-1 once at the planned n. No interim read of M-1 (no peeking). | Avery Chen (DAT) reads; Rina Shah (PMT) decides |
| Change freeze | Freeze starts 2026-12-21 | [CONFIRM: rule for orders still in the test at the freeze: stop, hold or proceed] | [CONFIRM: decider for the freeze rule] |

## Risks to validity
| Risk | Effect on the read-back | Mitigation or [CONFIRM] |
|---|---|---|
| DEP-2 (email template slot) has no ready date | The treatment arm cannot get the guest link; the read-back would measure no treatment | [CONFIRM: DEP-2 ready date from the program roadmap] |
| Change freeze from 2026-12-21; at about 687 orders per day, 22 days yield about 15,100 orders against 21,566 needed | The planned n cannot complete before the freeze at last month's rate | [CONFIRM: start date; December order volume; freeze exception or shortened read] |
| Ticket attribution window not supplied | Tickets per order are undefined until the window is fixed; the baseline of 0.020 may shift | [CONFIRM: ticket attribution window] |
| Baseline pairs 412 tickets with 20,600 orders, assumed to be the same month | A mismatched month gives a wrong baseline and n | [CONFIRM: same calendar month for ticket count and order count] |
| Outcome may be a count (several tickets per order), not a binary ticket | The two-proportion formula assumes at most one ticket per order | [CONFIRM: outcome definition] |
| Randomizing by order lets one customer have orders in both arms | Spillover: a customer's second order may show the link, biasing the difference | [CONFIRM: randomize by order or by customer] |
| December volume differs from last month | Seasonality against the baseline period confounds the difference | [CONFIRM: December order volume] |

## Handoff
To: sde/deploy-plan-and-release for the split and the DEP-2 gate, then dat/design-experiment-and-readback (read-back run) · Carries: EXP-1 / M-1, M-2, M-3, REQ-2, DEP-2 · Open: [CONFIRM: DEP-2 ready date from the program roadmap]; [CONFIRM: start date]; [CONFIRM: rule for orders still in the test at the freeze: stop, hold or proceed]; [CONFIRM: decider for the freeze rule]; [CONFIRM: eligibility]; [CONFIRM: randomize by order or by customer]; [CONFIRM: ticket attribution window]; [CONFIRM: outcome definition]; [CONFIRM: same calendar month for ticket count and order count]; [CONFIRM: M-2 baseline]; [CONFIRM: M-2 source]; [CONFIRM: PMT to confirm M-2 role]; [CONFIRM: M-3 source]; [CONFIRM: stop action, for example flag off for treatment orders]; [CONFIRM: stop authority]; [CONFIRM: December order volume]; [CONFIRM: days in last month]; [CONFIRM: date]

## Import target
Confluence — the experiment page for this initiative.
