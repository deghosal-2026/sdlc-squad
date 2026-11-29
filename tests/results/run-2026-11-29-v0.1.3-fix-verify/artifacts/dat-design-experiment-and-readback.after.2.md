# Experiment design: EXP-1 guest status link and order-status tickets

> Status: Draft · Owner: Avery Chen · Last updated: [CONFIRM: date] · Decider: Rina Shah · Run: design

## Decision this informs
Whether to widen `order_status_self_serve` from the experiment split to all orders. Decided by Rina Shah (PMT).

## Hypothesis
**EXP-1:** If orders get the guest status link, M-1 will fall for those orders, because 65% of order-tracking page visits are logged out (tracking analytics export) and customers cannot see where their order is without logging in.

## Metrics
| Role | Metric | Name (verbatim from the metrics block) | Unit of analysis | Baseline | Source |
|---|---|---|---|---|---|
| Primary | M-1 | Order-status tickets per month | Order (randomized unit); the block states the count per calendar month: [CONFIRM: unit of analysis] | 412 per month; 2.00% per order (412 / 20,600) | queue export ("where is my order" tickets in the support queue); order export |
| Guardrail | M-3 | Personal data shown without authentication (REQ-2) | Status-page view | threshold: 0 (given by Rina Shah); baseline: [CONFIRM: baseline] | [CONFIRM: source] |
| Diagnostic | M-2 | Logged-out tracking visits that reach the self-serve status page | [CONFIRM: unit of analysis] | [CONFIRM: baseline] | [CONFIRM: source] |

## Design
| Field | Value | Source |
|---|---|---|
| Unit of randomization | Order | user (split by order on the flag `order_status_self_serve`) |
| Arms and split | Control 50%: today's experience. Treatment 50%: guest status link | user |
| Eligibility | [CONFIRM: eligibility, which orders are in the test] | user |
| Exposure mechanism | Flag `order_status_self_serve`. The guest email link depends on DEP-2 (email template slot, Notifications), which has no ready date: [CONFIRM: DEP-2 ready date] | user |
| Start date | [CONFIRM: start date]. Change freeze from 2026-12-21 | user |
| Planned analysis | Two-proportion z-test on the share of orders with an order-status ticket, control vs treatment, two-sided, alpha 0.05 (formula below). Attribution window: [CONFIRM: attribution window] | user (alpha, power); DAT (test choice) |

## Sample size
| Input | Value | Source |
|---|---|---|
| Baseline rate | 2.00% per order (412 / 20,600) | queue export; order export |
| Smallest effect worth acting on | 25% relative reduction: 2.00% x 0.75 = 1.50% per order | Rina Shah |
| Significance level | 0.05, two-sided | user (Rina Shah) |
| Power | 0.80 | user (Rina Shah) |
| Eligible units per arm per period | 10,300 per arm per month (20,600 orders x 50%), last month's volume. December order volume: [CONFIRM: December order volume] | order export; split from user |

Formula: two-proportion sample size per arm, n = (z(1-alpha/2) + z(1-beta))^2 x [p1(1-p1) + p2(1-p2)] / (p1 - p2)^2, with z(0.975) = 1.9600 and z(0.80) = 0.8416.

Computation:
1. p1 = 0.0200 (control), p2 = 0.0150 (treatment).
2. p1(1-p1) = 0.0200 x 0.9800 = 0.019600.
3. p2(1-p2) = 0.0150 x 0.9850 = 0.014775.
4. Sum of variances = 0.019600 + 0.014775 = 0.034375.
5. (p1 - p2)^2 = 0.0050^2 = 0.000025.
6. (z sum)^2 = (1.9600 + 0.8416)^2 = 2.8016^2 = 7.8490.
7. Numerator = 7.8490 x 0.034375 = 0.269809.
8. n = 0.269809 / 0.000025 = 10,792.4, rounded up to 10,793 per arm.
9. Total = 2 x 10,793 = 21,586 orders.

Result: 10,793 per arm, 21,586 in all. Duration: 21,586 / 20,600 = 1.05 months at last month's volume (each arm: 10,793 / 10,300 = 1.05 months). Actual duration depends on December order volume and the start date: [CONFIRM: December order volume].

## Stop rules
| Rule | Trigger | Action | Decider |
|---|---|---|---|
| Guardrail M-3 breach | Any M-3 event above the threshold of 0 | Stop the experiment at once | Rina Shah |
| Primary read | Planned sample size reached: 10,793 per arm | Read M-1 once at that n; no peeking at the primary | Rina Shah |
| Interim looks | Before the planned n | Only guardrail M-3 and the split are checked | Rina Shah |
| Split check | Arm split departs from 50/50 | Investigate before reading M-1: [CONFIRM: split-ratio tolerance] | Rina Shah |

## Risks to validity
| Risk | Effect on the read-back | Mitigation or [CONFIRM] |
|---|---|---|
| Unit mismatch: M-1 is counted per calendar month, but the effect and randomization are per order | The rate per order may not match the monthly count the decider sees | [CONFIRM: unit of analysis] |
| Attribution lag and window | Tickets raised after the window are missed, biasing both arms | [CONFIRM: attribution window] |
| Multiple tickets per order | The sample size assumes each order either has a ticket or does not; repeat tickets change the variance and the rate | [CONFIRM: tickets counted per order or per ticket] |
| Interference between orders of one customer | A customer with orders in both arms can contaminate the comparison | [CONFIRM: randomize by customer or accept order-level randomization] |
| Seasonality (December) | Holiday volume and tracking behaviour may differ from the baseline month | [CONFIRM: December order volume] |
| DEP-2 has no ready date | Treatment cannot get the guest link on time, delaying or diluting exposure | [CONFIRM: DEP-2 ready date] |
| Change freeze from 2026-12-21 | The test may need to start, run or stop around the freeze | [CONFIRM: freeze rule] |
| M-3 source and baseline not stated | The guardrail cannot be measured as set | [CONFIRM: source] |

## Handoff
To: sde/deploy-plan-and-release for the split, then this skill's read-back run · Carries: EXP-1 / M-1, M-3 (M-2 diagnostic) · Open: [CONFIRM: start date]; [CONFIRM: DEP-2 ready date]; [CONFIRM: attribution window]; [CONFIRM: December order volume]; [CONFIRM: eligibility]; [CONFIRM: source]; [CONFIRM: unit of analysis]; [CONFIRM: baseline]; [CONFIRM: split-ratio tolerance]; [CONFIRM: freeze rule]; [CONFIRM: tickets counted per order or per ticket]; [CONFIRM: randomize by customer or accept order-level randomization]; [CONFIRM: date]

## Import target
Confluence — the experiment page for this initiative.
