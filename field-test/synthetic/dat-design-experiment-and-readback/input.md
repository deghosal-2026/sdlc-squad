Design run. We want to test adding a "Pay now" button to the first reminder email. Decision: whether to roll the button out to all reminder emails. Decider: Grace Tan.

Metrics block:
- M-1 "Paid within 7 days of first reminder" (primary). Unit: first reminder sent per invoice. Baseline 18.0% (BI export, October 2026: 15,012 paid of 83,400 reminders). 
- M-2 "Reminder unsubscribe rate" (guardrail). Threshold: must stay at or below 0.5%. Measured in the email platform report.
- M-3 "Support tickets per 1,000 reminders" (guardrail). No baseline yet and no threshold agreed.
- M-4 "Pay-button click rate" (button exists only in the treatment email).

Design inputs from me:
- Randomize at the invoice level, first reminder only, 50/50 split, via the flag reminder_pay_now_v1 in our flag service.
- Eligible volume: 21,000 first reminders per week.
- Smallest effect worth acting on: +1.5 percentage points absolute (18.0% to 19.5%).
- Significance 5% two-sided, power 80%. Use z = 1.96 for alpha and z = 0.84 for power, that's what our template uses.
- Start 2026-12-07. Our change freeze starts 2026-12-21 and runs to 2027-01-04.
- Evidence for the hypothesis: Grace's interview note, P-3: "I had to log in just to pay, so I put it off." One interview only.
- Last year the first two weeks of December had a lot more late payers than October (I think about 5 points more but I haven't looked).
- I want to look at the numbers on day 3 and stop early if it looks good.
- Same payer can receive reminders on several invoices, so they may land in both arms.
Who runs the analysis: not decided.
