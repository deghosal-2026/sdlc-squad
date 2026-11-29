# Fixture — dat/design-experiment-and-readback

Synthetic end to end (fictional Meridian Outfitters). Facts from
`docs/0.1.3-plans/14-canonical-story.md` only; every gap is a `[CONFIRM]`. This fixture
covers the **design run** only; the read-back run has no fixture yet (no results exist in
the canonical story).

## Input

> Run: design. Meridian Outfitters is a fictional online outdoor-gear retailer.
>
> Decision: whether to widen `order_status_self_serve` from the experiment split to all
> orders. Decider: Rina Shah (PMT). Analyst: Avery Chen (DAT).
>
> Metrics block (owner Rina Shah):
> - M-1 Order-status tickets per month: "where is my order" tickets in the support queue /
>   calendar month; baseline 412 [source: queue export].
> - M-2 Logged-out tracking visits that reach the self-serve status page: status-page views
>   via the guest link / logged-out order-tracking page visits; baseline [CONFIRM].
> - M-3 Personal data shown without authentication (REQ-2): status-page views showing a
>   personal-data field / status-page views; threshold 0 (given by Rina Shah).
>
> Problem: customers cannot see where their order is without logging in.
> Evidence: 65% of order-tracking page visits are logged out (tracking analytics export).
> Orders last month: 20,600 (order export). Every "where is my order" ticket in the queue
> export carries its order reference.
>
> Split: orders randomized 50/50 by order on the flag `order_status_self_serve`. Treatment
> orders get the guest status link; control orders get today's experience.
> The guest email link depends on DEP-2 (email template slot, Notifications), which has
> no ready date.
>
> Smallest effect worth acting on: a 25% relative reduction in tickets per order (Rina
> Shah). Significance level 0.05 two-sided; power 0.80 (Rina Shah).
>
> Change freeze from 2026-12-21. Not supplied: start date, ticket attribution window,
> December order volume.

## Expected artifact

# Experiment design: EXP-1 guest status link and order-status tickets

Kit 0.1.3 · Skill dat/design-experiment-and-readback · Schema experiment@0.1.3

> Status: Draft · Owner: Avery Chen · Last updated: [CONFIRM: ISO date] ·
> Decider: Rina Shah · Run: design

## Decision this informs
Whether to widen `order_status_self_serve` from the experiment split to all orders. Rina
Shah decides.

## Hypothesis
**EXP-1:** If orders get the guest status link (`order_status_self_serve` on), then M-1
will fall for those orders, because customers cannot see where their order is without
logging in today and 65% of order-tracking page visits are logged out (tracking analytics
export).

## Metrics

| Role | Metric | Name (verbatim from the metrics block) | Unit of analysis | Baseline | Source |
|---|---|---|---|---|---|
| Primary | M-1 | Order-status tickets per month | share of orders with a "where is my order" ticket, per arm (each ticket traced to its order by the order reference) | 412 ÷ 20,600 = 0.020, counting the 412 tickets as 412 distinct orders [CONFIRM: distinct orders among the 412 tickets] | Queue export; order export |
| Guardrail | M-3 | Personal data shown without authentication (REQ-2) | status-page views showing a personal-data field / status-page views, treatment arm | threshold: 0 (given by Rina Shah) | [CONFIRM: source] |
| Diagnostic | M-2 | Logged-out tracking visits that reach the self-serve status page | treatment arm only: control has no guest link, so M-2 is not compared between arms | [CONFIRM: baseline] | Metrics block |

## Design

| Field | Value | Source |
|---|---|---|
| Unit of randomization | Order | Input |
| Arms and split | Control: today's experience · Treatment: guest status link · 50/50 | Input |
| Eligibility | [CONFIRM: which orders are eligible] | — |
| Exposure mechanism | Flag `order_status_self_serve`, by order; the guest link reaches customers through the email slot of DEP-2 | Input |
| Start date | [CONFIRM: start date] | — |
| Planned analysis | Two-proportion z-test, two-sided, on the share of orders with a ticket, read once at the planned sample size | Test chosen by this design; significance level and power from Rina Shah |

## Sample size

| Input | Value | Source |
|---|---|---|
| Baseline rate | p1 = 412 ÷ 20,600 = 0.020 (412 tickets as 412 distinct orders: [CONFIRM: distinct orders among the 412 tickets]) | Queue export; order export |
| Smallest effect worth acting on | 25% relative reduction in tickets per order: p2 = 0.020 × 0.75 = 0.015 | Rina Shah |
| Significance level | 0.05, two-sided (z = 1.96) | Rina Shah |
| Power | 0.80 (z = 0.8416) | Rina Shah |
| Eligible units per arm per period | 20,600 ÷ 2 = 10,300 orders per arm per month, at last month's volume | Order export; 50/50 split |

Formula: two-proportion sample size per arm,
n = (1.96 × √(2 × p̄ × (1 − p̄)) + 0.8416 × √(p1 × (1 − p1) + p2 × (1 − p2)))² ÷ (p1 − p2)²,
with p̄ = (p1 + p2) ÷ 2.

Computation:
- p̄ = (0.020 + 0.015) ÷ 2 = 0.0175
- 2 × 0.0175 × 0.9825 = 0.0343875; √0.0343875 = 0.185439; × 1.96 = 0.363460
- 0.020 × 0.980 + 0.015 × 0.985 = 0.0196 + 0.014775 = 0.034375; √0.034375 = 0.185405;
  × 0.8416 = 0.156037
- (0.363460 + 0.156037)² = 0.519497² = 0.269877
- (0.020 − 0.015)² = 0.000025
- n = 0.269877 ÷ 0.000025 = 10,795.07, rounded up to 10,796

Result: 10,796 orders per arm, 21,592 in all. At 10,300 orders per arm per month,
10,796 ÷ 10,300 = 1.048 months of orders, plus the ticket attribution window
[CONFIRM: attribution window]. The duration rests on last month's volume; December volume is
[CONFIRM: December order volume].

## Stop rules

| Rule | Trigger | Action | Decider |
|---|---|---|---|
| Guardrail breach | M-3 rises above its threshold of 0 | Stop at once: turn `order_status_self_serve` off | Rina Shah |
| Planned read | Both arms reach 10,796 orders and the attribution window [CONFIRM: attribution window] has passed | Read M-1 per arm once; run the read-back | Rina Shah |
| No peeking | Any interim look at M-1 before the planned read | No decision on M-1; interim looks are for the guardrail and the split ratio only | Rina Shah |
| Split ratio off | Arm sizes differ from 50/50 by more than [CONFIRM: threshold] | Pause the read and check the flag assignment | [CONFIRM: owner] |

## Risks to validity

| Risk | Effect on the read-back | Mitigation or [CONFIRM] |
|---|---|---|
| Exposure depends on DEP-2 (email template slot, Notifications), which has no ready date | Treatment orders may not get the link, so the arms do not differ | Start only once DEP-2 is ready: [CONFIRM: DEP-2 ready date] |
| Change freeze from 2026-12-21 | A flag split started or changed in the freeze may not be allowed | [CONFIRM: whether a flag split counts as a change under the freeze] |
| Some orders raise more than one ticket | p1 overstates the share of orders with a ticket, and n changes | Recompute n from distinct orders: [CONFIRM: distinct orders among the 412 tickets] |
| One customer with several orders can land in both arms | Customers see both experiences; the difference shrinks | [CONFIRM: whether to randomize by customer instead] |
| Tickets arrive days after the order | Reading too early undercounts tickets in both arms | Wait out the attribution window: [CONFIRM: attribution window] |
| Baseline is last month; the run falls in December | Ticket rate and order volume may differ from the 0.020 and 20,600 used here | [CONFIRM: December order volume]; the comparison is between arms in the same period |
| M-3 source not yet defined | The guardrail cannot be checked | Source from the instrumentation spec: [CONFIRM: EV-n from dat/instrumentation-and-dashboard-spec] |

## Handoff
To: sde/deploy-plan-and-release for the split, then this skill's read-back run · Carries: EXP-1 · M-1, M-2, M-3 (referenced) · Open: [CONFIRM: ISO date] · [CONFIRM: distinct orders among the 412 tickets] · [CONFIRM: source] · [CONFIRM: baseline] · [CONFIRM: which orders are eligible] · [CONFIRM: start date] · [CONFIRM: attribution window] · [CONFIRM: December order volume] · [CONFIRM: threshold] · [CONFIRM: owner] · [CONFIRM] · [CONFIRM: DEP-2 ready date] · [CONFIRM: whether a flag split counts as a change under the freeze] · [CONFIRM: whether to randomize by customer instead] · [CONFIRM: EV-n from dat/instrumentation-and-dashboard-spec]

## Import target
Confluence — the experiment page for this initiative.

## Checks

- [ ] Second line is the stamp: `Kit 0.1.3 · Skill dat/design-experiment-and-readback · Schema experiment@0.1.3`
- [ ] Fixture states it covers the design run only
- [ ] Decision and decider (Rina Shah) stated before any metric
- [ ] One hypothesis, EXP-1, citing input evidence (65% logged out)
- [ ] M-1, M-2, M-3 referenced verbatim from the input metrics block; none re-numbered, no new
      M-n minted
- [ ] M-2 marked a diagnostic (treatment only), not compared between arms
- [ ] M-3 threshold 0, as given by Rina Shah; its source stays `[CONFIRM: source]`
- [ ] Baseline 0.020 counts the 412 tickets as 412 distinct orders and says so with
      `[CONFIRM: distinct orders among the 412 tickets]`
- [ ] Sample size names its formula and lists every input with its source; no input proposed
      by the skill
- [ ] Arithmetic re-run by script from the artifact's own stated inputs: p1 = 412 ÷ 20,600 =
      0.020, p2 = 0.015, p̄ = 0.0175; n per arm is the formula's value **rounded up**, using the
      z-values the artifact states (z = 1.96 / 0.8416 gives 10,795.07 → 10,796; exact z gives
      10,794.95 → 10,795; either passes); total = 2 × n; duration = n ÷ 10,300 months
- [ ] Duration given as arithmetic on the traffic input, not as a date; start date, attribution
      window and December volume stay `[CONFIRM]`
- [ ] Stop rules fixed before the start: guardrail stop at once, primary read once at the
      planned n, no peeking
- [ ] DEP-2 exposure dependency and the 2026-12-21 freeze named as risks
- [ ] No significance claimed (design run: nothing has run)
- [ ] Import target block present
- [ ] `## Handoff` sits immediately before the Import target: To names the next skill, Carries lists IDs from the artifact verbatim, Open lists every distinct `[CONFIRM]` item in the artifact verbatim, once each
- [ ] Every table has a header and alignment row
- [ ] Only registered ID prefixes, hyphenated (EXP-1, M-1..M-3, REQ-2, DEP-2)
- [ ] No number, date or name absent from the input (derived numbers shown as arithmetic on
      input numbers)
- [ ] ISO dates only (2026-12-21; the rest `[CONFIRM]`)
- [ ] Paste-clean: no HTML, no emoji
