# Experiment design: EXP-1 guest status link and order-status tickets

> Status: Draft · Owner: [CONFIRM: owner (input names Avery Chen as analyst)] · Last updated: [CONFIRM: date] ·
> Decider: Rina Shah (PMT) · Run: design

## Decision this informs
Whether to widen `order_status_self_serve` from the experiment split to all orders; Rina Shah (PMT) takes the decision.

## Hypothesis
**EXP-1:** If orders get the guest status link (flag `order_status_self_serve`), then M-1 (order-status tickets, read per order) will fall for treatment orders, because customers cannot see where their order is without logging in and 65% of order-tracking page visits are logged out (tracking analytics export).

## Metrics
| Role | Metric | Name (verbatim from the metrics block) | Unit of analysis | Baseline | Source |
|---|---|---|---|---|---|
| Primary | M-1 | Order-status tickets per month | Order (tickets joined to orders by the order reference every ticket carries) | 412 tickets per calendar month; 412 / 20,600 orders = 0.02 tickets per order [CONFIRM: that the 412 and the 20,600 cover the same month] | Queue export (tickets); order export (orders) |
| Guardrail | M-3 | Personal data shown without authentication (REQ-2) | Status-page view | threshold: 0 (given by Rina Shah) | [CONFIRM: source] |
| Diagnostic | M-2 | Logged-out tracking visits that reach the self-serve status page | Logged-out order-tracking page visit | [CONFIRM: baseline] | [CONFIRM: source] |

M-2 counts status-page views via the guest link, which exists in the treatment arm only, so it cannot differ between arms as a comparison: it is a diagnostic of exposure, not a decision metric.

## Design
| Field | Value | Source |
|---|---|---|
| Unit of randomization | Order | Input (split) |
| Arms and split | 50/50 by order. Control: today's experience. Treatment: the guest status link | Input (split) |
| Eligibility | [CONFIRM: eligibility — all orders, or only orders placed by logged-out or guest customers] | [CONFIRM: source] |
| Exposure mechanism | Flag `order_status_self_serve`; the guest email link depends on DEP-2 (email template slot, Notifications), which has no ready date | Input (split, DEP-2) |
| Start date | [CONFIRM: start date] | Not supplied |
| Planned analysis | Two-proportion z-test, two-sided, on tickets per order (control vs treatment), read once at the planned sample size after the ticket attribution window [CONFIRM: attribution window] has closed for the last enrolled order | This design; significance level and power from Rina Shah |

## Sample size
| Input | Value | Source |
|---|---|---|
| Baseline rate | 0.02 tickets per order (412 / 20,600) | M-1 baseline (queue export); orders last month (order export) |
| Smallest effect worth acting on | 25% relative reduction in tickets per order: 0.02 to 0.015 | Rina Shah |
| Significance level | 0.05, two-sided | Rina Shah |
| Power | 0.80 | Rina Shah |
| Eligible units per arm per period | 10,300 orders per arm per month (20,600 / 2) [CONFIRM: December order volume; eligibility] | Order export (last month) |

Formula: two-proportion z-test sample size per arm, n = [z(1-a/2) x sqrt(2 x p_bar x (1 - p_bar)) + z(1-b) x sqrt(p1 x (1 - p1) + p2 x (1 - p2))]^2 / (p1 - p2)^2. It treats tickets per order as a proportion, which holds only if an order carries at most one ticket [CONFIRM: share of orders with more than one "where is my order" ticket].

Computation:
1. p1 = 412 / 20,600 = 0.02; p2 = 0.02 x (1 - 0.25) = 0.015; p1 - p2 = 0.005; (p1 - p2)^2 = 0.000025.
2. p_bar = (0.02 + 0.015) / 2 = 0.0175; 2 x 0.0175 x 0.9825 = 0.0343875; sqrt = 0.185439.
3. z(1-a/2) for a = 0.05 two-sided = 1.959964; 1.959964 x 0.185439 = 0.363454.
4. p1 x (1 - p1) = 0.0196; p2 x (1 - p2) = 0.014775; sum = 0.034375; sqrt = 0.185405.
5. z(1-b) for power 0.80 = 0.841621; 0.841621 x 0.185405 = 0.156041.
6. 0.363454 + 0.156041 = 0.519495; squared = 0.269875.
7. 0.269875 / 0.000025 = 10,795.0; rounded up to 10,796.

Result: 10,796 orders per arm, 21,592 in all; duration of enrolment = 10,796 / 10,300 orders per arm per month = 1.048 months at last month's order volume, plus the ticket attribution window [CONFIRM: attribution window] before the read. December volume is not supplied [CONFIRM: December order volume], so the duration holds only if volume matches last month's 20,600.

## Stop rules
| Rule | Trigger | Action | Decider |
|---|---|---|---|
| Guardrail breach | M-3 above its threshold of 0: any status-page view showing a personal-data field | Stop at once: turn `order_status_self_serve` off for all orders [CONFIRM: owner who flips the flag] | [CONFIRM: decider] |
| Split check (interim look allowed) | Observed split departs from 50/50 by more than [CONFIRM: tolerance] | Pause and investigate the assignment before any read of M-1 | [CONFIRM: decider] |
| Primary read | 10,796 orders per arm enrolled and the attribution window closed for the last enrolled order | Read M-1 once; no earlier read of M-1 on a peek | Rina Shah |
| Exposure gate | DEP-2 not ready at the start date | Do not start; the guest email link cannot reach treatment orders | [CONFIRM: decider] |

## Risks to validity
| Risk | Effect on the read-back | Mitigation or [CONFIRM] |
|---|---|---|
| Interference between units: one customer can hold orders in both arms | A treatment link can change how the customer handles a control order, shrinking the measured difference | [CONFIRM: whether to randomize by customer instead, or exclude customers with orders in both arms] |
| Attribution lag: tickets arrive after the order | Reading before the window closes undercounts tickets, more for the latest orders | Read only after the window closes for the last enrolled order; window [CONFIRM: attribution window] |
| Seasonality against the baseline period | December volume and ticket rate may differ from the month behind 412 and 20,600, changing both the duration and the baseline the effect was sized on | [CONFIRM: December order volume; the month behind the M-1 baseline] |
| Dependency gates exposure: DEP-2 (email template slot, Notifications) has no ready date | Without it treatment orders do not get the guest email link; a run started without it measures no exposure | Start only once DEP-2 is ready; ready date [CONFIRM: DEP-2 ready date] |
| Change-freeze conflict from 2026-12-21 | Enrolment of 1.048 months plus the attribution window can overlap the freeze; a guardrail stop or flag change may be blocked during it | [CONFIRM: whether the freeze blocks flag changes; start date that lets enrolment end before 2026-12-21 or a freeze exception] |
| More than one ticket per order | The two-proportion formula understates the variance, so the sample size is too small | [CONFIRM: share of orders with more than one ticket]; if material, recompute with a count-data method |

## Import target
Confluence — the experiment page for this initiative.
