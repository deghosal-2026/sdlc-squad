# Experiment design: EXP-1 order_status_self_serve

> Status: Draft · Owner: Avery Chen · Last updated: [CONFIRM: date] · Decider: Rina Shah (PMT) · Run: design

## Decision this informs
Whether to widen `order_status_self_serve` from the experiment split to all orders. Rina Shah (PMT) takes the decision.

## Hypothesis
**EXP-1:** If treatment orders get the guest status link, then M-1 will fall for orders in the split, because 65% of order-tracking page visits are logged out (tracking analytics export) and customers cannot see where their order is without logging in.

## Metrics
| Role | Metric | Name (verbatim from the metrics block) | Unit of analysis | Baseline | Source |
|---|---|---|---|---|---|
| Primary | M-1 | Order-status tickets per month | Order (each ticket carries its order reference; window: [CONFIRM: ticket attribution window]) | 412 tickets per month; 412 / 20,600 orders = 0.0200 tickets per order | Queue export ("where is my order" tickets); order export (20,600 orders last month) |
| Guardrail | M-3 | Personal data shown without authentication (REQ-2) | Status-page view | threshold: 0 (given by Rina Shah) | [CONFIRM: source] |
| Secondary | M-2 | Logged-out tracking visits that reach the self-serve status page | Visit | [CONFIRM: baseline] | [CONFIRM: source] |

## Design
| Field | Value | Source |
|---|---|---|
| Unit of randomization | Order | Input: orders randomized by order |
| Arms and split | Control: today's experience. Treatment: guest status link. 50/50 on the flag `order_status_self_serve` | Input |
| Eligibility | [CONFIRM: eligibility] | Not supplied |
| Exposure mechanism | Flag `order_status_self_serve`. The treatment's guest email link depends on DEP-2 (email template slot, Notifications), which has no ready date: [CONFIRM: DEP-2 ready date] | Input |
| Start date | [CONFIRM: start date] | Not supplied |
| Planned analysis | M-1 read once at the planned sample size. M-2 read once at the planned sample size. M-3 monitored continuously against its threshold | This design |

## Sample size
| Input | Value | Source |
|---|---|---|
| Baseline rate | 0.0200 tickets per order (412 / 20,600) | Metrics block (412); order export (20,600) |
| Smallest effect worth acting on | 25% relative reduction: 0.0150 per order, absolute 0.0050 | Rina Shah (PMT) |
| Significance level | 0.05, two-sided | Rina Shah (PMT) |
| Power | 0.80 | Rina Shah (PMT) |
| Eligible units per arm per period | 10,300 per arm per month if all 20,600 orders last month are eligible | Order export; [CONFIRM: eligibility] |

Formula: two-proportion comparison, n per arm = (z(1−α/2) × √(2p̄(1−p̄)) + z(1−β) × √(p0(1−p0) + p1(1−p1)))² / (p1 − p0)², where p̄ = (p0 + p1) / 2, z(0.975) = 1.959964 and z(0.80) = 0.841621. The formula assumes each order yields at most one ticket: [CONFIRM: tickets per order distribution]. If an order can yield more than one ticket, a count-based formula replaces it.

Computation:
1. p0 = 412 / 20,600 = 0.0200
2. p1 = 0.0200 × (1 − 0.25) = 0.0150; p1 − p0 = −0.0050; (p1 − p0)² = 0.000025
3. p̄ = (0.0200 + 0.0150) / 2 = 0.0175
4. 2p̄(1 − p̄) = 0.0343875; square root = 0.185439
5. p0(1 − p0) + p1(1 − p1) = 0.0196 + 0.014775 = 0.034375; square root = 0.185405
6. Numerator: 1.959964 × 0.185439 + 0.841621 × 0.185405 = 0.36345 + 0.15604 = 0.51949; squared = 0.26987
7. n per arm = 0.26987 / 0.000025 = 10,794.8, rounded up to 10,795
8. Total = 2 × 10,795 = 21,590
9. Duration: 20,600 orders ÷ 30 days = 686.7 per day; 343.3 per arm per day (assumes a 30-day month). 10,795 ÷ 343.3 = 31.4, so 32 days. The December order volume changes this: [CONFIRM: December order volume]

Result: 10,795 per arm, 21,590 in all, about 32 days at last month's volume: [CONFIRM: December order volume].

## Stop rules
| Rule | Trigger | Action | Decider |
|---|---|---|---|
| Guardrail breach | M-3 above 0: any personal-data field shown without authentication (REQ-2) | Stop the experiment at once | Rina Shah (PMT) |
| Primary read | Planned sample size reached: 10,795 per arm | Read M-1 once; no read of M-1 before the planned n | Rina Shah (PMT) |

## Risks to validity
| Risk | Effect on the read-back | Mitigation or [CONFIRM] |
|---|---|---|
| Treatment depends on DEP-2 (email template slot, Notifications), which has no ready date | Treatment orders may not receive the guest link; the read-back would compare control with a partial treatment | [CONFIRM: DEP-2 ready date] |
| Ticket attribution window not supplied | Tickets raised after an order's window, or about other orders, may land in the wrong arm or be missed | [CONFIRM: ticket attribution window] |
| Change freeze from 2026-12-21. At 32 days, any start after 2026-11-19 runs into the freeze | The run's final weeks fall inside the freeze, which may block the flag or its end | [CONFIRM: change freeze coverage] |
| December order volume and season not supplied; the baseline is last month | Holiday-season ticket rate and volume may differ from the baseline period | [CONFIRM: December order volume] |
| A customer may place orders in both arms | A ticket on a control order may reflect the guest link seen on another order, diluting the difference | [CONFIRM: unit of randomization for customers with orders in both arms] |
| M-2 baseline and source unknown; M-2 can differ between arms only if the self-serve page is reachable from control | M-2 may be uninformative | [CONFIRM: baseline]; [CONFIRM: source] |

## Handoff
To: sde/deploy-plan-and-release for the split, then this skill's read-back run · Carries: EXP-1 / M-1, M-2, M-3 · Open: [CONFIRM: start date], [CONFIRM: DEP-2 ready date], [CONFIRM: ticket attribution window], [CONFIRM: eligibility], [CONFIRM: source], [CONFIRM: change freeze coverage], [CONFIRM: December order volume], [CONFIRM: tickets per order distribution], [CONFIRM: unit of randomization for customers with orders in both arms], [CONFIRM: baseline], [CONFIRM: date]

## Import target
Confluence — the experiment page for this initiative.
