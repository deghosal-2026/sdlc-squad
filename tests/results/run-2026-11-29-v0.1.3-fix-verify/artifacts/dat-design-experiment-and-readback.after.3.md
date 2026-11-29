# Experiment design: EXP-1 order-status self-serve guest link

> Status: Draft · Owner: Avery Chen (analyst, DAT) · Last updated: [CONFIRM: date] ·
> Decider: Rina Shah (PMT) · Run: design

## Decision this informs
Whether to widen `order_status_self_serve` from the experiment split to all orders. Decider: Rina Shah (PMT).

## Hypothesis
**EXP-1:** If orders get the guest status link, then M-1 will fall for those orders, because 65% of order-tracking page visits are logged out (tracking analytics export) and customers cannot see where their order is without logging in (problem statement in the input).

## Metrics
| Role | Metric | Name (verbatim from the metrics block) | Unit of analysis | Baseline | Source |
|---|---|---|---|---|---|
| Primary | M-1 | Order-status tickets per month | [CONFIRM: unit of analysis for M-1] | 412 per calendar month (queue export); 0.0200 tickets per order (412 ÷ 20,600 orders last month) | Support queue export: "where is my order" tickets, each with its order reference |
| Guardrail | M-3 | Personal data shown without authentication (REQ-2) | Status-page views | threshold: 0 (given by Rina Shah) | Status-page views showing a personal-data field ÷ status-page views; [CONFIRM: source] |

M-2 (Logged-out tracking visits that reach the self-serve status page) is in the metrics block but is neither primary nor guardrail, so it is not in the table above. [CONFIRM: M-2 role, diagnostic row or left out] · [CONFIRM: M-2 baseline]

## Design
| Field | Value | Source |
|---|---|---|
| Unit of randomization | Order | Input: orders randomized 50/50 by order |
| Arms and split | Control: today's experience. Treatment: guest status link. 50/50 | Input: split |
| Eligibility | [CONFIRM: eligibility] | Not supplied |
| Exposure mechanism | Flag `order_status_self_serve`. Treatment orders get the guest email status link, which depends on DEP-2 (email template slot, Notifications). [CONFIRM: DEP-2 ready date] | Input |
| Start date | [CONFIRM: start date] | Not supplied |
| Planned analysis | Two-sided comparison of M-1 tickets per order between arms at alpha 0.05 and power 0.80, read once at 10,796 orders per arm. Test: [CONFIRM: test] | Input (significance level, power); test choice not supplied |

## Sample size
| Input | Value | Source |
|---|---|---|
| Baseline rate | 0.0200 tickets per order (412 ÷ 20,600) · [CONFIRM: same period for both] | Queue export (412 tickets); order export (20,600 orders last month) |
| Smallest effect worth acting on | 25% relative reduction: 0.0200 to 0.0150 (absolute 0.0050) | Rina Shah |
| Significance level | 0.05, two-sided (z = 1.96) | Rina Shah |
| Power | 0.80 (z = 0.8416) | Rina Shah |
| Eligible units per arm per period | 10,300 per arm at last month's volume (20,600 orders ÷ 2). [CONFIRM: December order volume] | Order export; 50/50 split |

Formula: two-proportion sample size per arm, normal approximation:
n = [z(1−α/2) · √(2·p̄·(1−p̄)) + z(power) · √(p1(1−p1) + p2(1−p2))]² ÷ (p1 − p2)²,
with p1 = 0.0200 (control), p2 = 0.0150 (treatment), p̄ = (p1 + p2) ÷ 2. This treats each order as carrying at most one ticket. [CONFIRM: at most one ticket per order]

Computation:
1. p̄ = (0.0200 + 0.0150) ÷ 2 = 0.0175
2. 2·p̄·(1−p̄) = 2 × 0.0175 × 0.9825 = 0.0343875; √ = 0.185439
3. Term A = 1.96 × 0.185439 = 0.363460
4. p1(1−p1) = 0.0200 × 0.9800 = 0.0196; p2(1−p2) = 0.0150 × 0.9850 = 0.014775; sum = 0.034375; √ = 0.185405
5. Term B = 0.8416 × 0.185405 = 0.156037
6. (A + B) = 0.363460 + 0.156037 = 0.519497; squared = 0.269877
7. (p1 − p2)² = 0.0050² = 0.000025
8. n = 0.269877 ÷ 0.000025 = 10,795.08, rounded up to 10,796

Result: 10,796 per arm, 21,592 orders in total. At last month's volume (20,600 orders) that is 1.05 calendar months. [CONFIRM: December order volume] changes the duration.

## Stop rules
| Rule | Trigger | Action | Decider |
|---|---|---|---|
| Guardrail breach | Any M-3 reading above threshold 0 | Stop at once: turn off the flag for treatment orders | Rina Shah (PMT) |
| Primary read | Planned n reached (10,796 orders per arm) | Read M-1 once. No interim look at M-1. | Rina Shah (PMT); Avery Chen (DAT) runs the read |
| Change freeze | 2026-12-21 | [CONFIRM: freeze action: end, pause or continue treatment] | [CONFIRM: decider] |

## Risks to validity
| Risk | Effect on the read-back | Mitigation or [CONFIRM] |
|---|---|---|
| Treatment depends on DEP-2, which has no ready date | Treatment orders may not get the link, so the arms differ in exposure | [CONFIRM: DEP-2 ready date from the program roadmap] |
| Change freeze from 2026-12-21 | Start or exposure may fall inside the freeze and cut the December window | [CONFIRM: whether the freeze applies to this flag] |
| Ticket attribution window not supplied | Tickets raised after the period, or outside the calendar month, are missed or miscounted in M-1 | [CONFIRM: ticket attribution window] |
| M-1 is defined per calendar month; the effect is per order | The read-back could report a monthly count where the decision needs a per-order rate | [CONFIRM: unit of analysis for M-1] |
| One customer with several orders can fall into both arms | Customer-level contamination pulls the arm difference toward zero | [CONFIRM: randomize by customer or accept order-level split] |
| December order volume unknown; baseline is from last month | Holiday ticket rates may shift the baseline | Arms are randomized concurrently, so seasonality reaches both arms alike. [CONFIRM: December order volume] |
| M-3 measurement event not defined | M-3 cannot be read, so the guardrail cannot be checked | [CONFIRM: event name] |

## Handoff
To: sde/deploy-plan-and-release for the split, then this skill's read-back run · Carries: EXP-1 / M-1, M-3 · Open: [CONFIRM: DEP-2 ready date from the program roadmap], [CONFIRM: start date], [CONFIRM: eligibility], [CONFIRM: whether the freeze applies to this flag], [CONFIRM: freeze action: end, pause or continue treatment], [CONFIRM: decider], [CONFIRM: December order volume], [CONFIRM: ticket attribution window], [CONFIRM: unit of analysis for M-1], [CONFIRM: randomize by customer or accept order-level split], [CONFIRM: at most one ticket per order], [CONFIRM: same period for both], [CONFIRM: test], [CONFIRM: source], [CONFIRM: event name], [CONFIRM: M-2 role, diagnostic row or left out], [CONFIRM: M-2 baseline], [CONFIRM: date]

## Import target
Confluence — the experiment page for this initiative.
