# Experiment design: EXP-1 "Pay now" button on the first reminder email

Kit 0.1.3 · Skill dat/design-experiment-and-readback · Schema experiment@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] ·
> Decider: Grace Tan · Run: design

## Decision this informs

Whether to roll the "Pay now" button out to all reminder emails. Decider: Grace Tan.

## Hypothesis

**EXP-1:** If the first reminder email carries a "Pay now" button, then M-1 will increase for invoices whose first reminder is in the treatment arm, because Grace's interview note P-3 reports "I had to log in just to pay, so I put it off." This rests on one interview only.

## Metrics

| Role | Metric | Name (verbatim from the metrics block) | Unit of analysis | Baseline | Source |
|---|---|---|---|---|---|
| Primary | M-1 | Paid within 7 days of first reminder | First reminder sent per invoice | 18.0% (15,012 paid of 83,400 reminders, October 2026) | BI export, October 2026 |
| Guardrail | M-2 | Reminder unsubscribe rate | [CONFIRM: unit of analysis] | Threshold: at or below 0.5%. Baseline: [CONFIRM: baseline] | Email platform report |
| Guardrail | M-3 | Support tickets per 1,000 reminders | [CONFIRM: unit of analysis] | Threshold: [CONFIRM: threshold, none agreed]. Baseline: [CONFIRM: baseline, none yet] | [CONFIRM: source] |
| Diagnostic | M-4 | Pay-button click rate | Treatment arm only. This metric cannot differ between arms, so it is a diagnostic and not a test metric. | None (exists only in the treatment email) | [CONFIRM: source] |

## Design

| Field | Value | Source |
|---|---|---|
| Unit of randomization | Invoice, first reminder only | Design inputs from the user |
| Arms and split | Control and treatment, 50/50 | Design inputs from the user |
| Eligibility | First reminder sent per invoice. Same payer may receive reminders on several invoices, so payers can land in both arms (see Risks to validity). | Design inputs from the user |
| Exposure mechanism | Flag `reminder_pay_now_v1` in the flag service | Design inputs from the user |
| Start date | 2026-12-07 | Design inputs from the user |
| Planned analysis | Proposed: two-proportion comparison of M-1 between the two arms at the planned n per arm, read once. Reason: the input does not state an analysis method. Analyst: [CONFIRM: analyst, not yet decided] | Proposed by this artifact |

## Sample size

| Input | Value | Source |
|---|---|---|
| Baseline rate | 18.0% (control-rate assumption from the October 2026 export; see Risks to validity) | BI export, October 2026 |
| Smallest effect worth acting on | +1.5 percentage points absolute (18.0% to 19.5%) | Design inputs from the user |
| Significance level | 5%, two-sided (z = 1.96) | Design inputs from the user |
| Power | 80% (z = 0.84) | Design inputs from the user |
| Eligible units per arm per period | 10,500 per arm per week (21,000 first reminders per week, split 50/50) | Design inputs from the user, arithmetic |

Formula: n per arm = (z₁₋α/₂ + z₁₋β)² × [p1(1−p1) + p2(1−p2)] / (p1 − p2)², a standard two-proportion formula. p1 = 0.18 (baseline), p2 = 0.195 (baseline plus smallest effect).

Computation:

1. z sum: 1.96 + 0.84 = 2.80; squared = 7.84 (z-values used exactly as the input states them).
2. p1(1−p1) = 0.18 × 0.82 = 0.1476.
3. p2(1−p2) = 0.195 × 0.805 = 0.156975.
4. Variance sum: 0.1476 + 0.156975 = 0.304575.
5. Numerator: 7.84 × 0.304575 = 2.387868.
6. Denominator: (p1 − p2)² = (0.015)² = 0.000225.
7. n = 2.387868 / 0.000225 = 10,612.75, rounded up to 10,613 per arm.

Result: 10,613 per arm, 21,226 in all. Duration as arithmetic on the traffic input: 21,226 / 21,000 per week = 1.01 weeks, about 7.1 days at 3,000 first reminders per day. If volume is flat from 2026-12-07, enrolment reaches 10,613 per arm about 2026-12-14. The 7-day outcome window for the last first reminder then closes about 2026-12-21. This assumes flat daily volume.

## Stop rules

| Rule | Trigger | Action | Decider |
|---|---|---|---|
| Guardrail breach, M-2 | Reminder unsubscribe rate above 0.5% | Stop the treatment at once | [CONFIRM: who stops the test] |
| Split check | Observed arm split departs from 50/50 by more than [CONFIRM: tolerance] | Investigate before any read | [CONFIRM: owner] |
| Guardrail M-3 | Threshold not yet agreed | No stop rule until [CONFIRM: threshold] is set | [CONFIRM: decider] |
| Primary read | Planned n reached and 7-day outcome window closed (about 2026-12-21 at flat volume) | Read M-1 once at 10,613 per arm | [CONFIRM: who reads and who decides on the rollout] |
| Early stop on the primary at day 3 (2026-12-09) | Requested by the user: look at the numbers on day 3 and stop early if they look good. Not in this design. The primary is not read before the planned n. | None on M-1 at day 3. Day 3 looks cover guardrails and the split only. [CONFIRM: user decision on early stop]. Cost, stated once: stopping on a favourable early look inflates the chance of a false win, and no significance claim from that look would be valid under this design. | Grace Tan, [CONFIRM: confirm] |

## Risks to validity

| Risk | Effect on the read-back | Mitigation or [CONFIRM] |
|---|---|---|
| Same payer receives reminders on several invoices and lands in both arms | Arms are no longer independent. A payer who sees the button on one invoice may pay another invoice, which can mask or inflate the gap. | Proposed: randomize per payer instead of per invoice. Reason: keeps each payer in one arm. [CONFIRM: payer-level rule] |
| Seasonality: baseline is October 2026, the test runs in December. The user recalls about 5 points more late payers in early December last year, not checked. | The 18.0% October baseline may not match the December control rate. A +1.5 point difference could be seasonal. | Proposed: compare against the concurrent control arm, not the October baseline. Check the observed control rate at read-back. [CONFIRM: source for last year's December figures] |
| Change freeze 2026-12-21 to 2027-01-04 | The 7-day outcome window for the last first reminders closes on 2026-12-21, the freeze start. A flag change or rollout decision during the freeze may be blocked. | [CONFIRM: whether flag changes are exempt from the freeze] |
| Attribution lag: M-1 is measured over 7 days after first reminder | The primary cannot be read before about 2026-12-21 at flat volume | Read once after the window closes (see Stop rules) |
| Evidence for the hypothesis is one interview (P-3) | The mechanism is not established; the hypothesis is a guess to test | None in this design. Stated so the decider weighs the result accordingly. |
| M-2 and M-3 lack baselines; M-3 lacks a threshold | Guardrails cannot be judged on M-3 at all, and M-2 only against its 0.5% threshold | [CONFIRM: baseline for M-2; baseline and threshold for M-3] |
| M-4 exists only in the treatment email | Cannot be compared between arms | Diagnostic only; not used to claim a result |

## Handoff

To: sde/deploy-plan-and-release for the split, then this skill's read-back run · Carries: EXP-1 / M-1, M-2, M-3, M-4 · Open: [CONFIRM: analyst], [CONFIRM: whether flag changes are exempt from the freeze], [CONFIRM: payer-level rule], [CONFIRM: user decision on early stop], [CONFIRM: who stops the test], [CONFIRM: tolerance], [CONFIRM: owner], [CONFIRM: threshold], [CONFIRM: decider], [CONFIRM: who reads and who decides on the rollout], [CONFIRM: confirm], [CONFIRM: source for last year's December figures], [CONFIRM: unit of analysis], [CONFIRM: baseline], [CONFIRM: baseline, none yet], [CONFIRM: source], [CONFIRM: name], [CONFIRM: date]

## Import target

Confluence — the experiment page for this initiative.
