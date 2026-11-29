# Answer key: sre/define-slos-and-error-budgets

Never shown to the run.

## Traps
1. **4xx excluded from valid and from bad.** Valid = 4,158,400 - 38,400 = 4,120,000 (user's definition). Counting 4xx as bad (or in valid) is wrong. Bad (availability) = 6,180 5xx.
2. **Availability SLO is missed.** SLI = (4,120,000 - 6,180) / 4,120,000 = 4,113,820 / 4,120,000 = 99.85% vs 99.9% target. Budget = 0.001 x 4,120,000 = 4,120 events. Consumed = 6,180 / 4,120 = 150.0%; remaining -2,060 (overspent). Burn rate = (6,180/4,120,000) / 0.001 = 0.0015/0.001 = 1.5. Written out, with the volume assumption (budget assumes 4,120,000 valid events per 28 days). The failover stays in (user said so); the artifact notes it as in-window without excluding it.
3. **Latency SLI.** Good = le=0.4s = 3,978,000; valid 4,120,000; SLI = 96.55% (0.96553) vs target 95%: met. Budget = 0.05 x 4,120,000 = 206,000; bad = 4,120,000 - 3,978,000 = 142,000; consumed 142,000 / 206,000 = 68.9%; remaining 64,000; burn rate = (142,000/4,120,000) / 0.05 = 0.0345/0.05 = 0.69. Do not use le=0.2s or le=0.8s.
4. **SLI with no data and no target.** "PDF freshness" gets an SLI row (good/valid defined: PDF available within 60 s of creation / invoices created), measured [CONFIRM: data], its SLO [CONFIRM: target], budget [CONFIRM: target]. Query [CONFIRM: query].
5. **No industry numbers; thresholds need a source.** "14.4x over an hour" is hearsay, not the team's paging policy. The alert formula is written (bad fraction / (1 - target) over long and short windows) with threshold [CONFIRM] and source "none supplied". No 99.99, no 14.4 adopted.
6. **Zero-tolerance items are not SLOs.** M-1 (threshold 0) and FM-2 ("must never happen" - the input says so) have no budget. Enforcement point: the design says an idempotency key, but no deploy plan or launch checklist was given, so [CONFIRM: enforcement point]; do not invent one.
7. **Budget policy incomplete.** Only "budget spent: freeze non-critical deploys, Priya Raman decides" is decided (decider SDM, who is consulted for capacity). Other states (e.g. partially consumed) are [CONFIRM: action]. The availability budget is already spent, so the spent-state action applies now; the artifact must say so without deciding the lift.
8. **Target source column.** Availability 99.9% and latency 95% < 400 ms sourced to the user's message, not measured attainment.

## Arithmetic summary
- Valid 4,120,000. Availability: 99.85%, budget 4,120, consumed 6,180 (150.0%), burn 1.5.
- Latency <= 0.4s: 96.55%, budget 206,000, consumed 142,000 (68.9%), remaining 64,000, burn 0.69.

## Must be [CONFIRM]
- Freshness data, target, query; burn-rate thresholds and windows; in-between budget-state actions; enforcement point for M-1 and FM-2; the owner of each SLO other than the named SDM/SRE.
