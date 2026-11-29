Before you paste anything into a chat, remove customer names, emails, account IDs and order numbers from exports. The material below is synthetic and has none.

This is the design run. You gave me the decision, the decider, the metrics block, the split, the effect size, the significance level and the power, so I have not asked the clarifying questions. Three inputs are still missing (start date, ticket attribution window, December order volume), and I have marked each one `[CONFIRM]` where it is used.

---

# Experiment design: EXP-1 guest status link and order-status tickets

> Status: Draft · Owner: Avery Chen · Last updated: 2026-11-28 ·
> Decider: Rina Shah · Run: design

## Decision this informs
Whether to widen `order_status_self_serve` from the experiment split to all orders. Rina Shah (PMT) decides.

## Hypothesis
**EXP-1:** If orders get the guest status link (flag `order_status_self_serve` on), then M-1 Order-status tickets per month will fall for treatment orders, measured as tickets per order. The reason: customers cannot see where their order is without logging in, and 65% of order-tracking page visits are logged out (tracking analytics export).

## Metrics
| Role | Metric | Name (verbatim from the metrics block) | Unit of analysis | Baseline | Source |
|---|---|---|---|---|---|
| Primary | M-1 | Order-status tickets per month | Order: "where is my order" tickets attributed to the order by its order reference, divided by orders in the arm | 412 tickets per calendar month. As a rate: 412 / 20,600 orders = 0.020 tickets per order. Same month for both figures: [CONFIRM: is the 412 from the same month as the 20,600 orders?] | Queue export (tickets); order export (orders) |
| Guardrail | M-3 | Personal data shown without authentication (REQ-2) | Status-page view: views showing a personal-data field / status-page views | threshold: 0 | Rina Shah |
| Diagnostic | M-2 | Logged-out tracking visits that reach the self-serve status page | Logged-out order-tracking page visit: status-page views via the guest link / logged-out visits | [CONFIRM: baseline] | Metrics block. Baseline not supplied |

Notes on the metrics:
- M-2 is a diagnostic, not a comparison metric. Only treatment orders get the guest link, so the control arm has no guest-link views and M-2 cannot differ between arms. It shows whether treatment orders were exposed.
- M-3 can only be non-zero in the treatment arm, because control orders get no guest status page. It is judged against its absolute threshold of 0, not as a difference between arms.
- Proposal for the PMT (Rina Shah), not minted here: M-1 is defined as tickets per calendar month, but this experiment compares tickets per order between arms, which is also how the smallest effect is stated. Consider adding a per-order form of M-1 (tickets attributed by order reference / orders) to the metrics block, so the read-back and the block use the same denominator.

## Design
| Field | Value | Source |
|---|---|---|
| Unit of randomization | Order | User: "orders randomized 50/50 by order" |
| Arms and split | Control 50%: today's experience. Treatment 50%: the guest status link | User |
| Eligibility | [CONFIRM: eligibility, e.g. all orders placed after the start date, or only orders with a guest email] | Not supplied |
| Exposure mechanism | Flag `order_status_self_serve`. Treatment orders get the guest status link. The guest email link depends on DEP-2 (email template slot, Notifications), which has no ready date | User |
| Start date | [CONFIRM: start date] | Not supplied |
| Planned analysis | Compare tickets per order between arms with a two-sided two-proportion z-test at significance level 0.05. Read once, when both arms reach the planned sample size and the last enrolled order's attribution window has closed. Ticket attribution window: [CONFIRM: attribution window]. Before that, look only at M-3 and the split | This design. Significance level from Rina Shah |

## Sample size
| Input | Value | Source |
|---|---|---|
| Baseline rate | p1 = 412 / 20,600 = 0.020 tickets per order | Queue export, order export |
| Smallest effect worth acting on | 25% relative reduction: p2 = 0.020 x 0.75 = 0.015. Absolute difference 0.005 | Rina Shah |
| Significance level | 0.05, two-sided (z = 1.95996) | Rina Shah |
| Power | 0.80 (z = 0.84162) | Rina Shah |
| Eligible units per arm per period | 20,600 orders per month x 0.5 = 10,300 orders per arm per month, using last month's volume. December volume: [CONFIRM: December order volume] | Order export |

Formula: two-proportion sample size per arm, two-sided, equal arms:
n = [ z(alpha/2) x sqrt(2 x pbar x (1 - pbar)) + z(beta) x sqrt(p1(1 - p1) + p2(1 - p2)) ]^2 / (p1 - p2)^2

Computation:
1. pbar = (0.020 + 0.015) / 2 = 0.0175. 1 - pbar = 0.9825.
2. 2 x 0.0175 x 0.9825 = 0.0343875. sqrt = 0.185439.
3. 1.95996 x 0.185439 = 0.363454.
4. p1(1 - p1) = 0.020 x 0.980 = 0.019600. p2(1 - p2) = 0.015 x 0.985 = 0.014775. Sum = 0.034375. sqrt = 0.185405.
5. 0.84162 x 0.185405 = 0.156041.
6. 0.363454 + 0.156041 = 0.519495. Squared = 0.269875.
7. (p1 - p2)^2 = 0.005^2 = 0.000025.
8. n = 0.269875 / 0.000025 = 10,795.0. Round up to 10,795 orders per arm.

This treats tickets per order as a proportion, which assumes at most one "where is my order" ticket per order. If an order can carry more than one ticket, the variance is larger and n has to be re-run on the count distribution. [CONFIRM: can one order carry more than one ticket in the queue export?]

Result: 10,795 orders per arm, 21,590 in all. Enrollment time is 10,795 / 10,300 orders per arm per month = 1.05 months of orders at last month's volume, plus the ticket attribution window ([CONFIRM: attribution window]) before the read. In calendar dates: [CONFIRM: start date, December order volume, attribution window].

## Stop rules
| Rule | Trigger | Action | Decider |
|---|---|---|---|
| Guardrail M-3 breach | Any status-page view showing a personal-data field without authentication (M-3 above 0) | Stop at once: turn `order_status_self_serve` off for the treatment arm and record the breach. No restart without a fix and a new decision | Rina Shah |
| Split check (interim look allowed) | Observed split away from 50/50 beyond [CONFIRM: sample-ratio tolerance and check cadence] | Pause the analysis, find the assignment fault, and fix it before the read | Avery Chen raises it; Rina Shah decides whether to restart |
| Primary read | Both arms reach 10,795 orders and the attribution window for the last enrolled order has closed | Read M-1 (tickets per order) once and run the read-back. No early call on M-1 | Rina Shah, on the read-back |
| Exposure gate (DEP-2) | DEP-2 not ready by the start date, so treatment orders would not get the guest email link | Do not start, or start only once the exposure path without the email is confirmed: [CONFIRM: exposure path without DEP-2] | Rina Shah |
| Change freeze | Enrollment or the attribution window runs into the freeze from 2026-12-21 | [CONFIRM: whether flag changes, including the M-3 stop, are allowed during the freeze]. If not, do not start a run that overlaps it | Rina Shah, with [CONFIRM: freeze owner] |

## Risks to validity
| Risk | Effect on the read-back | Mitigation or [CONFIRM] |
|---|---|---|
| DEP-2 (email template slot, Notifications) has no ready date | If the guest email link is not live, treatment orders are not exposed, the effect is diluted and n is spent without a test of the change | Start only after DEP-2 is ready, and use M-2 in the read-back to confirm exposure. [CONFIRM: DEP-2 ready date] |
| Change freeze from 2026-12-21 | Enrollment alone takes 1.05 months of orders. A start less than about a month plus the attribution window before 2026-12-21 overlaps the freeze, so a stop or a fix may be blocked | [CONFIRM: start date and freeze rules for flag changes]. Otherwise plan the run for after the freeze |
| Seasonality against the baseline period | The baseline (412 tickets, 20,600 orders) is from last month. December volume and ticket behavior may differ, which changes the duration and the control rate. Both arms run together, so the comparison holds, but the n was computed on the old baseline | Re-run the sample size on December volume and the control rate once known. [CONFIRM: December order volume] |
| Attribution lag | Tickets about an order can arrive after it is placed. Reading before the window closes undercounts both arms and can bias the rates | Fix the window before the start. [CONFIRM: attribution window] |
| Interference between units | Randomizing by order means one customer can have orders in both arms. A customer who learns the guest link from a treatment order may self-serve on a control order, which shrinks the measured difference | [CONFIRM: share of customers with more than one order in the run period], or randomize by customer instead (a change to the split, the decider's call) |
| More than one ticket per order | The sample size assumes a proportion. Repeat tickets add variance and the test loses power | [CONFIRM: can one order carry more than one ticket in the queue export?] |
| Ticket attribution | Arm assignment relies on the order reference on each ticket. The queue export carries one on every "where is my order" ticket (user), so attribution is complete as long as that holds for the run period | Check in the read-back that no ticket in the period lacks an order reference |

## Import target
Confluence — the experiment page for this initiative.

---

Still open before this can move from Draft: start date, ticket attribution window, December order volume, eligibility, the M-2 baseline, DEP-2's ready date, the freeze rules for flag changes, the sample-ratio tolerance, and whether an order can carry more than one ticket. Once the design is accepted, SDE's deploy plan carries the 50/50 split on `order_status_self_serve`. I have not started the read-back run. It needs the results per arm after the experiment ends.
