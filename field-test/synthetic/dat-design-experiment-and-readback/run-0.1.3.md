# Experiment design: EXP-1 Pay now button in the first reminder email

Kit 0.1.3 · Skill dat/design-experiment-and-readback · Schema experiment@0.1.3

> Status: Draft · Owner: [CONFIRM: owner] · Last updated: [CONFIRM: date] ·
> Decider: Grace Tan · Run: design

## Decision this informs
Whether to roll the "Pay now" button out to all reminder emails; Grace Tan takes the decision.

## Hypothesis
**EXP-1:** If the first reminder email carries a "Pay now" button, then M-1 will increase for invoices receiving a first reminder, because interview note P-3 reports: "I had to log in just to pay, so I put it off." This is one interview only; it is the sole evidence supplied.

## Metrics
| Role | Metric | Name (verbatim from the metrics block) | Unit of analysis | Baseline | Source |
|---|---|---|---|---|---|
| Primary | M-1 | Paid within 7 days of first reminder | First reminder sent per invoice | 18.0% (15,012 paid of 83,400 reminders, October 2026). December baseline: [CONFIRM: December baseline for M-1] | BI export, October 2026 |
| Guardrail | M-2 | Reminder unsubscribe rate | [CONFIRM: unit of analysis for M-2] | threshold: at or below 0.5%. Baseline: [CONFIRM: M-2 baseline] | Email platform report |
| Guardrail | M-3 | Support tickets per 1,000 reminders | per 1,000 reminders | threshold: [CONFIRM: M-3 threshold, PMT to agree]. Baseline: [CONFIRM: M-3 baseline] | [CONFIRM: M-3 source] |
| Diagnostic | M-4 | Pay-button click rate | [CONFIRM: unit of analysis for M-4] | not applicable: the button exists only in the treatment email | [CONFIRM: M-4 source] |

M-4 cannot differ between arms (it exists in the treatment arm only), so it is a diagnostic of exposure and use, not a comparison metric. M-3 has no agreed threshold, so a breach cannot be called yet; setting it is the PMT's call, and it is listed here as a proposal for the PMT, not set by this design.

## Design
| Field | Value | Source |
|---|---|---|
| Unit of randomization | Invoice (first reminder only) | User input |
| Arms and split | Control (current first reminder email) and treatment (first reminder email with "Pay now" button); 50/50 | User input |
| Eligibility | First reminders only; 21,000 per week. Further criteria: [CONFIRM: eligibility exclusions] | User input |
| Exposure mechanism | Feature flag `reminder_pay_now_v1` in the flag service | User input |
| Start date | 2026-12-07 | User input |
| Planned analysis | Two-sided comparison of M-1 between arms (two proportions) at the planned n, read once. Test named: [CONFIRM: analysis method]. Who runs it: [CONFIRM: analysis owner] (not decided) | User input (significance and power); formula in Sample size |

## Sample size
| Input | Value | Source |
|---|---|---|
| Baseline rate | 18.0% (p1 = 0.18) | BI export, October 2026 (user input) |
| Smallest effect worth acting on | +1.5 percentage points absolute (18.0% to 19.5%; p2 = 0.195) | User input |
| Significance level | 5%, two-sided; z = 1.96 | User input (their template) |
| Power | 80%; z = 0.84 | User input (their template) |
| Eligible units per arm per period | 10,500 per week (21,000 per week at 50/50) | User input: 21,000 first reminders per week |

Formula: two-proportion sample size, n per arm = (z_alpha + z_beta)^2 × [p1(1 − p1) + p2(1 − p2)] / (p2 − p1)^2.
Computation:
1. z_alpha + z_beta = 1.96 + 0.84 = 2.80; squared = 7.84.
2. p1(1 − p1) = 0.18 × 0.82 = 0.1476.
3. p2(1 − p2) = 0.195 × 0.805 = 0.156975.
4. Sum of variances = 0.1476 + 0.156975 = 0.304575.
5. Numerator = 7.84 × 0.304575 = 2.387868.
6. Denominator = (0.195 − 0.18)^2 = 0.015^2 = 0.000225.
7. n = 2.387868 / 0.000225 = 10,612.75; rounded up = 10,613.
Result: 10,613 per arm, 21,226 in all; duration = 10,613 / 10,500 per arm per week = 1.011 weeks, about 7.1 days of enrollment, assuming even daily volume [CONFIRM: daily volume pattern]. From a 2026-12-07 start, that is reached during 2026-12-14. M-1 needs 7 days after each reminder, so the last enrolled invoice's window closes about 2026-12-21, the day the change freeze starts (2026-12-21 to 2027-01-04). Whether the freeze blocks reading the result or turning the flag off: [CONFIRM: change-freeze effect on this experiment].

The baseline is from October. The user reports that early December had more late payers than October last year (about 5 points more, an estimate not checked against data). The sample size above uses 18.0% only; it is not recomputed with an unverified figure. [CONFIRM: December baseline for M-1]

## Stop rules
| Rule | Trigger | Action | Decider |
|---|---|---|---|
| Guardrail breach (M-2) | Treatment M-2 above the 0.5% threshold in the email platform report | Stop at once | [CONFIRM: name] |
| Guardrail breach (M-3) | Threshold not agreed: [CONFIRM: M-3 threshold, PMT to agree] | Stop at once once the threshold is set | [CONFIRM: name] |
| Primary read | 10,613 per arm reached, and every enrolled invoice's 7-day window closed | Read M-1 once; no earlier read of M-1 | Grace Tan |
| Interim look (day 3) | Day 3 after 2026-12-07 | Guardrails (M-2, M-3) and the split ratio only; M-1 is not read and no early stop on M-1 | Grace Tan |

The user asked to look at the numbers on day 3 and stop early if they look good. This design does not allow stopping on M-1 at day 3. At about 3,000 reminders a day (arithmetic on 21,000 per week), day 3 is roughly 9,000 of the 21,226 needed, and no invoice has yet had a full 7-day window, so M-1 is not measurable by then. Stopping on an early good-looking read inflates false positives. The user decides; this is the cost, stated once. [CONFIRM: day-3 look and early-stop decision, Grace Tan]

## Risks to validity
| Risk | Effect on the read-back | Mitigation or [CONFIRM] |
|---|---|---|
| The same payer can receive reminders on several invoices and land in both arms (randomization is per invoice) | Interference between arms; a payer who sees the button on one invoice may behave differently on another, which can shrink or blur the measured difference | [CONFIRM: mitigation for payer overlap, for example randomizing at payer level, which would change the unit and the sample size] |
| Seasonality: baseline is October, run is December | Late payers are reported higher in early December, so the 18.0% baseline may not hold and the power may differ from plan | [CONFIRM: December baseline for M-1] |
| Attribution lag: M-1 needs 7 days | Read cannot happen until the last enrolled invoice's window closes (about 2026-12-21 on the arithmetic above) | Primary read waits for all windows to close |
| Change freeze 2026-12-21 to 2027-01-04 | The read-back and any flag change may fall in the freeze | [CONFIRM: change-freeze effect on this experiment] |
| Evidence is one interview (P-3) | The hypothesis rests on a single account; it motivates the test and does not predict the size of the effect | None needed for validity; the +1.5 point effect is the user's, not derived from P-3 |
| M-3 has no baseline or threshold | A support-ticket guardrail cannot be judged held or breached | [CONFIRM: M-3 threshold, PMT to agree]; [CONFIRM: M-3 baseline] |
| Early peek on M-1 requested | Inflated chance of a false positive if acted on | Stop rules above; [CONFIRM: day-3 look and early-stop decision, Grace Tan] |

## Handoff
To: sde/deploy-plan-and-release for the split (flag `reminder_pay_now_v1`, 50/50), then this skill's read-back run · Carries: EXP-1 / M-1, M-2, M-3, M-4 · Open: [CONFIRM: M-3 threshold, PMT to agree]; [CONFIRM: M-3 baseline]; [CONFIRM: day-3 look and early-stop decision, Grace Tan]; [CONFIRM: mitigation for payer overlap]; [CONFIRM: December baseline for M-1]; [CONFIRM: analysis owner]; [CONFIRM: analysis method]; [CONFIRM: change-freeze effect on this experiment]; [CONFIRM: name] (stop-rule decider); [CONFIRM: M-3 source]; [CONFIRM: M-4 source]; [CONFIRM: M-2 baseline]; [CONFIRM: unit of analysis for M-2]; [CONFIRM: unit of analysis for M-4]; [CONFIRM: eligibility exclusions]; [CONFIRM: daily volume pattern]; [CONFIRM: owner]; [CONFIRM: date]

## Import target
Confluence — the experiment page for this initiative.
