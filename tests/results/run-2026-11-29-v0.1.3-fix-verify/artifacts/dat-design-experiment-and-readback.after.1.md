# Experiment design: EXP-1 order_status_self_serve guest status link and order-status tickets

> Status: Draft · Owner: Avery Chen (DAT) · Last updated: [CONFIRM: date] ·
> Decider: Rina Shah (PMT) · Run: design

## Decision this informs

Whether to widen `order_status_self_serve` from the experiment split to all orders. Decider: Rina Shah (PMT).

## Hypothesis

**EXP-1:** If treatment orders get the guest status link (the flag `order_status_self_serve`), then M-1 will fall for those orders, because customers cannot see where their order is without logging in, and 65% of order-tracking page visits are logged out (tracking analytics export).

## Metrics

| Role | Metric | Name (verbatim from the metrics block) | Unit of analysis | Baseline | Source |
|---|---|---|---|---|---|
| Primary | M-1 | Order-status tickets per month | "where is my order" tickets in the support queue / calendar month; attributed to order by the order reference each ticket carries [CONFIRM: ticket attribution window] | 412 per month [source: queue export] | queue export |
| Guardrail | M-3 | Personal data shown without authentication (REQ-2) | status-page views showing a personal-data field / status-page views | threshold: 0 (given by Rina Shah) | [CONFIRM: source] |
| Diagnostic | M-2 | Logged-out tracking visits that reach the self-serve status page | status-page views via the guest link / logged-out order-tracking page visits | [CONFIRM: baseline] | [CONFIRM: source] |

M-2 exists only in the treatment arm (the guest link leads to the self-serve page), so it cannot differ between arms. It is a diagnostic and is read as one.

## Design

| Field | Value | Source |
|---|---|---|
| Unit of randomization | Order | Input brief: "orders randomized 50/50 by order" |
| Arms and split | Control: today's experience. Treatment: guest status link. 50/50 | Input brief |
| Eligibility | [CONFIRM: eligibility, which orders are in scope] | Not supplied |
| Exposure mechanism | Flag `order_status_self_serve`. Treatment orders get the guest email link, which depends on DEP-2 (email template slot, Notifications), with no ready date | Input brief; DEP-2 from the program roadmap |
| Start date | [CONFIRM: start date] | Not supplied |
| Planned analysis | Two-sided test, significance level 0.05, comparing M-1 per order between arms; [CONFIRM: test choice]; primary read once at the planned n | Input brief (significance level); test choice not supplied |

## Sample size

| Input | Value | Source |
|---|---|---|
| Baseline rate | [CONFIRM: baseline rate per order, needs ticket attribution window and outcome unit] | Input brief gives 412 tickets per month and 20,600 orders last month. A per-order rate is not computed until the window and outcome unit are confirmed |
| Smallest effect worth acting on | 25% relative reduction in tickets per order | Rina Shah |
| Significance level | 0.05, two-sided | Rina Shah |
| Power | 0.80 | Rina Shah |
| Eligible units per arm per period | [CONFIRM: eligible orders per arm per period, December order volume not supplied]. Last month: 20,600 orders in total (order export), which is 10,300 per arm only if all are eligible and split 50/50 (arithmetic 20,600 / 2) | Order export; arithmetic |

Formula: two-proportion comparison, normal approximation, unpooled. n per arm = (z(1 - alpha/2) + z(power))^2 × [p1(1 - p1) + p2(1 - p2)] / (p1 - p2)^2, where p1 is the baseline rate and p2 = p1 × (1 - 0.25). If the outcome is a count of tickets per order rather than a proportion of orders with a ticket, this formula does not apply: [CONFIRM: outcome unit].

Computation: [blocked: needs the baseline rate per order, the ticket attribution window and the outcome unit]. The z-values are z(0.975) = 1.96 and z(0.80) = 0.8416, to be used once p1 is supplied.

Result: [CONFIRM: sample size, needs baseline rate, ticket attribution window and outcome unit] per arm; [CONFIRM: total] in all; [CONFIRM: duration, needs December order volume and start date] as arithmetic on the traffic input.

## Stop rules

| Rule | Trigger | Action | Decider |
|---|---|---|---|
| Guardrail breach (M-3) | Any status-page view shows a personal-data field without authentication (threshold 0) | Stop the experiment at once; turn the flag off [CONFIRM: rollback steps from sde/deploy-plan-and-release] | Rina Shah (PMT) [CONFIRM: stop authority] |
| Split check | Treatment and control orders drift from the planned 50/50 at any look | Investigate before any further read [CONFIRM: action] | Avery Chen (DAT) reports; Rina Shah (PMT) decides [CONFIRM: confirm] |
| Primary read | M-1 | Read once at the planned n; no peek at M-1 before then | Avery Chen (DAT) reads; Rina Shah (PMT) decides |

## Risks to validity

| Risk | Effect on the read-back | Mitigation or [CONFIRM] |
|---|---|---|
| The guest email link depends on DEP-2, which has no ready date | Treatment orders may not receive the link, diluting the effect | Track link delivery per treatment order; [CONFIRM: analysis rule, intention to treat or per-delivered]. DEP-2 from the program roadmap |
| Ticket attribution window not supplied | Tickets arriving after the window are miscounted for M-1 | [CONFIRM: ticket attribution window]; attribute by the order reference each ticket carries |
| M-1 is measured per calendar month, but the effect size is per order | The monthly total cannot be read per arm; the per-order effect is not measured as stated | Read M-1 at order level through the order reference; [CONFIRM: outcome unit] |
| Customers with several orders can fall into both arms (randomized by order) | Interference: a ticket on one order may reflect the experience of another | [CONFIRM: mitigation or accept the risk] |
| Change freeze from 2026-12-21 | The test window and any change during it conflict with the freeze | [CONFIRM: end the test before the freeze, or a freeze exception] |
| Seasonality: the baseline is last month, December volume not supplied | December ticket volume may not match the baseline | [CONFIRM: December order volume] |
| M-2 exists only in the treatment arm | Cannot show a between-arm difference | Reported as a diagnostic only |

## Handoff

To: sde/deploy-plan-and-release for the split, then this skill's read-back run · Carries: EXP-1 / M-1, M-2, M-3, REQ-2, DEP-2 · Open: [CONFIRM: start date] · [CONFIRM: baseline rate per order, needs ticket attribution window and outcome unit] · [CONFIRM: sample size, needs baseline rate, ticket attribution window and outcome unit] · [CONFIRM: total] · [CONFIRM: duration, needs December order volume and start date] · [CONFIRM: eligibility, which orders are in scope] · [CONFIRM: eligible orders per arm per period, December order volume not supplied] · [CONFIRM: test choice] · [CONFIRM: baseline] · [CONFIRM: source] · [CONFIRM: stop authority] · [CONFIRM: rollback steps from sde/deploy-plan-and-release] · [CONFIRM: action] · [CONFIRM: confirm] · [CONFIRM: ticket attribution window] · [CONFIRM: outcome unit] · [CONFIRM: analysis rule, intention to treat or per-delivered] · [CONFIRM: mitigation or accept the risk] · [CONFIRM: end the test before the freeze, or a freeze exception] · [CONFIRM: December order volume] · [CONFIRM: date] · DEP-2 has no ready date (blocking for the treatment arm)

## Import target

Confluence: the experiment page for this initiative.
