# Experiment design: EXP-1 Pay now button in the first reminder email

Kit 0.1.3 · Skill dat/design-experiment-and-readback · Schema experiment@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] ·
> Decider: Grace Tan · Run: design

## Decision this informs
Whether to roll the "Pay now" button out to all reminder emails. Grace Tan decides.

## Hypothesis
**EXP-1:** If the first reminder email carries a "Pay now" button, then M-1 will rise for invoices that receive a first reminder, because P-3 said "I had to log in just to pay, so I put it off." This is one interview only; it is a lead, not a measured effect.

## Metrics
| Role | Metric | Name (verbatim from the metrics block) | Unit of analysis | Baseline | Source |
|---|---|---|---|---|---|
| Primary | M-1 | Paid within 7 days of first reminder | First reminder sent per invoice | 18.0% (15,012 paid of 83,400 reminders, October 2026) | BI export, October 2026 |
| Guardrail | M-2 | Reminder unsubscribe rate | [CONFIRM: unit of analysis] | threshold: at or below 0.5%; baseline [CONFIRM: baseline] | Email platform report |
| Guardrail | M-3 | Support tickets per 1,000 reminders | [CONFIRM: unit of analysis] | threshold: [CONFIRM: threshold, agreed by the PMT]; baseline [CONFIRM: baseline] | [CONFIRM: source] |
| Diagnostic | M-4 | Pay-button click rate | Treatment-arm first reminders | none: the button exists only in the treatment email | [CONFIRM: source] |

M-4 cannot differ between arms (the button exists in one arm only), so it is a diagnostic. It explains M-1 and does not test it.

M-3 is listed as a guardrail in the metrics block but has no baseline and no agreed threshold, so it cannot trigger a stop rule yet. Proposed (for the PMT, not set here): agree a threshold for M-3 before the start, or record that M-3 is watched without a stop trigger. See the Stop rules table.

## Design
| Field | Value | Source |
|---|---|---|
| Unit of randomization | Invoice, first reminder only | User input |
| Arms and split | Control (current first reminder) and treatment (first reminder with "Pay now" button); 50/50 | User input; arm content as implied by the hypothesis, [CONFIRM: control arm email unchanged] |
| Eligibility | First reminders, about 21,000 per week | User input; further eligibility rules [CONFIRM: eligibility] |
| Exposure mechanism | Flag `reminder_pay_now_v1` in the flag service | User input |
| Start date | 2026-12-07 | User input |
| Planned analysis | Proposed: two-proportion test on M-1, two-sided at 5%, matching the sample-size formula. Analysis owner: [CONFIRM: owner] (not decided) | Proposed; analysis owner not supplied |

## Sample size
| Input | Value | Source |
|---|---|---|
| Baseline rate | 18.0% (0.180) | M-1 baseline, BI export, October 2026 |
| Smallest effect worth acting on | +1.5 percentage points absolute (18.0% to 19.5%) | User input |
| Significance level | 5% two-sided, z = 1.96 | User input (their template) |
| Power | 80%, z = 0.84 | User input (their template) |
| Eligible units per arm per period | 10,500 per week (21,000 per week, split 50/50) | User input, arithmetic on the split |

Formula: sample size per arm for comparing two proportions, n = (z_alpha + z_beta)^2 x [p1(1 - p1) + p2(1 - p2)] / (p2 - p1)^2.
Computation:
1. p1 = 0.180, p2 = 0.195, p2 - p1 = 0.015.
2. p1(1 - p1) = 0.180 x 0.820 = 0.1476.
3. p2(1 - p2) = 0.195 x 0.805 = 0.156975.
4. Sum = 0.1476 + 0.156975 = 0.304575.
5. (z_alpha + z_beta)^2 = (1.96 + 0.84)^2 = 2.80^2 = 7.84.
6. Numerator = 7.84 x 0.304575 = 2.387868.
7. Denominator = 0.015^2 = 0.000225.
8. n = 2.387868 / 0.000225 = 10,612.75, rounded up to 10,613.
Result: 10,613 per arm, 21,226 in all; 21,226 / 21,000 per week = 1.011 weeks (about 7.1 days) of enrolment at the stated volume, then the 7-day M-1 window for the last invoice enrolled. Enrolment alone runs from 2026-12-07 to about 2026-12-14; the last M-1 window closes about 7 days after that, about 2026-12-21, the first day of the change freeze. This is arithmetic on the stated weekly volume, not a forecast.

The baseline is the October rate. See the seasonality risk below: if the December baseline differs, the sample size for the same absolute effect changes. It is not recomputed here because no December baseline was supplied.

## Stop rules
| Rule | Trigger | Action | Decider |
|---|---|---|---|
| Guardrail M-2 breach | M-2 above 0.5% at any interim look | Stop the experiment at once | [CONFIRM: who stops the experiment] |
| Guardrail M-3 | [CONFIRM: M-3 threshold; none agreed yet] | Cannot trigger until a threshold is agreed | [CONFIRM: who stops the experiment] |
| Primary read | M-1 read once, at the planned 10,613 per arm and after the 7-day window for the last invoice enrolled | Run the planned analysis; recommend to the decider | Grace Tan |
| Interim looks (including day 3) | Day 3 after the start | Check the guardrails (M-2, M-3) and the split ratio only; do not read M-1 and do not stop early on it | Grace Tan |

You asked to look at the numbers on day 3 and stop early if they look good. The kit's rule is that the primary metric is read once at the planned sample size. Cost of the early stop: repeated looks at M-1 raise the false-positive rate above the 5% you chose, and I have not computed by how much. On day 3 most invoices have not had their full 7-day payment window, so M-1 is not yet measurable. A day 3 look at the guardrails and the split is allowed. If you still want an early stop on M-1, it needs a pre-agreed sequential design, and the sample size above would not apply. You decide; I have written the fixed rule.

## Risks to validity
| Risk | Effect on the read-back | Mitigation or [CONFIRM] |
|---|---|---|
| Same payer can receive reminders on several invoices and land in both arms | Arms are not independent; invoices from one payer are correlated, which the sample-size formula assumes away; treatment emails may also change how the payer handles control invoices | Proposed: randomize by payer instead of by invoice, or analyze with payer as a cluster. [CONFIRM: whether to keep invoice-level randomization] |
| Seasonality: you recall about 5 points more late payers in the first two weeks of December last year than in October (not checked) | The October 18.0% baseline may not hold for 2026-12-07 onward; the whole run falls in that period | Proposed: pull the December baseline from last year's data. [CONFIRM: December baseline] |
| Change freeze starts 2026-12-21 and runs to 2027-01-04 | By the arithmetic above the last M-1 window closes about 2026-12-21; any delay or lower volume pushes the read into the freeze | [CONFIRM: whether the freeze blocks flag changes or the read-back] |
| Early look on day 3 | An early stop on M-1 inflates false positives | Fixed stop rules above; the user decides |
| M-3 has no baseline or threshold | A rise in tickets cannot be judged held or breached | Proposed: PMT agrees a threshold before the start. [CONFIRM: M-3 threshold] |
| Single interview as the evidence (P-3) | The hypothesis rests on one person; it says nothing about how many payers share the friction | Treat the result of this experiment as the evidence; no mitigation needed in the design |
| Analysis owner not decided | The primary read may happen without an agreed owner or method | [CONFIRM: analysis owner] |

## Handoff
To: sde/deploy-plan-and-release for the split (flag `reminder_pay_now_v1`, 50/50), then this skill's read-back run · Carries: EXP-1 / M-1, M-2, M-3, M-4 · Open: [CONFIRM: name] (owner); [CONFIRM: date] (last updated); [CONFIRM: M-3 threshold, agreed by the PMT] (blocking for the M-3 stop rule); [CONFIRM: who stops the experiment]; [CONFIRM: analysis owner]; [CONFIRM: whether to keep invoice-level randomization]; [CONFIRM: December baseline]; [CONFIRM: whether the freeze blocks flag changes or the read-back]; [CONFIRM: baseline] for M-2 and M-3; [CONFIRM: unit of analysis] for M-2 and M-3; [CONFIRM: source] for M-3 and M-4; [CONFIRM: control arm email unchanged]; [CONFIRM: eligibility]

## Import target
Confluence — the experiment page for this initiative.
