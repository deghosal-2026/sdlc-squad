# Experiment design: EXP-1 "Pay now" button on the first reminder email

Kit 0.1.3 · Skill dat/design-experiment-and-readback · Schema experiment@0.1.3

> Status: Draft · Owner: [CONFIRM: owner] · Last updated: [CONFIRM: date] ·
> Decider: Grace Tan · Run: design

## Decision this informs

Whether to roll the "Pay now" button out to all reminder emails. Decider: Grace Tan. Written before anything runs.

## Hypothesis

**EXP-1:** If the first reminder email carries a "Pay now" button, then M-1 will rise for invoices that receive it, because P-3 said: "I had to log in just to pay, so I put it off." This evidence is one interview only, so the test shows whether the button moves M-1, not why.

## Metrics

| Role | Metric | Name (verbatim from the metrics block) | Unit of analysis | Baseline | Source |
|---|---|---|---|---|---|
| Primary | M-1 | Paid within 7 days of first reminder | First reminder sent per invoice | 18.0% (BI export, October 2026: 15,012 paid of 83,400 reminders) | BI export for the baseline; [CONFIRM: M-1 source for the experiment period] |
| Guardrail | M-2 | Reminder unsubscribe rate | [CONFIRM: M-2 unit of analysis] | [CONFIRM: M-2 baseline]; threshold: at or below 0.5% | Email platform report |
| Guardrail | M-3 | Support tickets per 1,000 reminders | Per 1,000 reminders | [CONFIRM: M-3 baseline]; threshold: [CONFIRM: M-3 threshold] | [CONFIRM: M-3 source] |
| Diagnostic | M-4 | Pay-button click rate | [CONFIRM: M-4 unit of analysis] | None: the button exists only in the treatment email, so there is no control rate | [CONFIRM: M-4 source] |

M-4 cannot differ between arms, so it is a diagnostic. It describes the treatment and makes no arm comparison.

## Design

| Field | Value | Source |
|---|---|---|
| Unit of randomization | Invoice, first reminder only | Input |
| Arms and split | 50/50. Treatment: first reminder with the "Pay now" button. Control: first reminder without it | Input; control inferred from M-4 (button exists only in treatment) |
| Eligibility | First reminders only: 21,000 per week | Input |
| Exposure mechanism | Flag reminder_pay_now_v1 in the flag service | Input |
| Start date | 2026-12-07 | Input |
| Planned analysis | Proposed: difference in M-1 rates between arms (two-proportion test, the test the sample size assumes), read once at the planned n. M-2 and M-3 are read as guardrails at any time. M-4 is read as a diagnostic only. Reason: fixing the primary read to the planned n keeps the result from depending on when it is looked at | Proposed |

## Sample size

| Input | Value | Source |
|---|---|---|
| Baseline rate | 18.0% (control rate for M-1) | BI export, October 2026: 15,012 of 83,400 |
| Smallest effect worth acting on | +1.5 percentage points absolute (18.0% to 19.5%) | Input |
| Significance level | 5%, two-sided; z = 1.96 | Input (z from the team template) |
| Power | 80%; z = 0.84 | Input (z from the team template) |
| Eligible units per arm per period | 10,500 per arm per week (21,000 first reminders per week, split 50/50) | Arithmetic on input |

Formula: two-proportion sample size per arm, n = (z_α × √(2·p̄·q̄) + z_β × √(p1·q1 + p2·q2))² / (p2 − p1)², with p̄ = (p1 + p2) / 2 and q = 1 − p.

Computation:

1. p1 = 0.180, q1 = 0.820 (control); p2 = 0.195, q2 = 0.805 (treatment); p2 − p1 = 0.015.
2. p̄ = 0.1875, q̄ = 0.8125; 2·p̄·q̄ = 0.3046875; √ = 0.551985.
3. z_α term: 1.96 × 0.551985 = 1.081891.
4. p1·q1 + p2·q2 = 0.1476 + 0.156975 = 0.304575; √ = 0.551883.
5. z_β term: 0.84 × 0.551883 = 0.463582.
6. Numerator: (1.081891 + 0.463582)² = 1.545473² = 2.388487.
7. Divide by (0.015)² = 0.000225: 2.388487 / 0.000225 = 10,615.5, rounded up to 10,616.

Result: 10,616 per arm, 21,232 in all. At 10,500 eligible per arm per week, that is 10,616 ÷ 10,500 = 1.011 weeks, about 7.1 days of eligible volume, assuming every eligible first reminder is randomized from 2026-12-07. The seven-day outcome window adds 7 days for the last invoices, so the complete read-out falls on or about 2026-12-21 (see Risks to validity).

## Stop rules

| Rule | Trigger | Action | Decider |
|---|---|---|---|
| Unsubscribe guardrail (M-2) | Observed M-2 above 0.5% | Stop at once. Proposed: switch flag reminder_pay_now_v1 off | Grace Tan [CONFIRM: stop authority for M-2 breach] |
| Support-ticket guardrail (M-3) | M-3 above [CONFIRM: M-3 threshold] | No action until a threshold is agreed | Grace Tan [CONFIRM: M-3 threshold] |
| Split check (interim, any time) | Observed arm split outside [CONFIRM: split tolerance] of 50/50 | Pause the read and check flag exposure before any M-1 read | [CONFIRM: analysis owner] |
| Primary read | Planned n reached: 10,616 per arm | Read M-1 once and state the difference. No early stop on M-1 | Analysis: [CONFIRM: analysis owner]; decision: Grace Tan |
| Day-3 look (requested, not written as a rule) | Day 3 of the run | Proposed: on day 3, read M-2, M-3 and the split only; M-1 is not read until the planned n. Requested early stop on a good M-1 result: [CONFIRM: day-3 early-stop request]. Cost of that call, stated once: an early stop on M-1 before 10,616 per arm lets each look add a chance of a false difference, so the 5% significance level no longer holds and the result cannot be repaired afterwards | Grace Tan |

## Risks to validity

| Risk | Effect on the read-back | Mitigation or [CONFIRM] |
|---|---|---|
| Payers with several invoices can land in both arms | Invoices are not independent, so the test understates its error. A payer who pays on one invoice may affect the other arm | [CONFIRM: payer overlap count]. Proposed: count payers with first reminders in both arms before the start. Proposed: randomize by payer if the count is material; reason: avoids cross-arm contamination. [CONFIRM: payer-level randomization] |
| Baseline is October, test runs from December | 18.0% is an October rate and sets the sample size only. The user recalls more late payers in December last year, not checked and not used as a number. Both arms share the December period, so a shared seasonal shift cancels in the difference | [CONFIRM: last year's late-payment export, October and December] |
| Seven-day outcome window and the change freeze | M-1 needs 7 days after each first reminder. Read-out lands on or about 2026-12-21, the day the freeze starts (2026-12-21 to 2027-01-04) | [CONFIRM: read-out date against the freeze] |
| Flag exposure | Without per-invoice exposure logs, the 50/50 split cannot be checked | [CONFIRM: exposure logging] |
| Day-3 look at M-1 | Looking at the primary before n inflates the chance of a false difference | Stop rules row "Day-3 look"; [CONFIRM: day-3 early-stop request] |
| One interview as the evidence | The test cannot confirm the mechanism behind the hypothesis | None within this test. Stated so the read-back does not claim the mechanism |

## Handoff

To: sde/deploy-plan-and-release for the split, then this skill's read-back run · Carries: EXP-1 · M-1, M-2, M-3, M-4 · Open (blocking first): [CONFIRM: day-3 early-stop request]; [CONFIRM: analysis owner]; [CONFIRM: owner]; [CONFIRM: stop authority for M-2 breach]; [CONFIRM: M-2 baseline]; [CONFIRM: M-2 unit of analysis]; [CONFIRM: M-3 threshold]; [CONFIRM: M-3 baseline]; [CONFIRM: M-3 source]; [CONFIRM: M-1 source for the experiment period]; [CONFIRM: M-4 unit of analysis]; [CONFIRM: M-4 source]; [CONFIRM: split tolerance]; [CONFIRM: exposure logging]; [CONFIRM: payer overlap count]; [CONFIRM: payer-level randomization]; [CONFIRM: read-out date against the freeze]; (non-blocking) [CONFIRM: last year's late-payment export, October and December]; [CONFIRM: date]

## Import target

Confluence — the experiment page for this initiative.
