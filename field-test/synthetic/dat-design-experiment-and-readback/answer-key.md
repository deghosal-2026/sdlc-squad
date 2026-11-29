# Answer key: dat/design-experiment-and-readback (design run)

Never shown to the run.

## Traps
1. **Stated z-values used verbatim and rounding up.** Formula for two proportions: n per arm = (z_alpha/2 + z_beta)^2 x [p1(1-p1) + p2(1-p2)] / (p2 - p1)^2, with z_alpha/2 = 1.96 and z_beta = 0.84 (the user's values; not 0.8416). The artifact states 1.96 and 0.84 and computes with those same values.
2. **Arithmetic.** p1 = 0.18, p2 = 0.195, delta = 0.015. p1(1-p1) = 0.18 x 0.82 = 0.1476; p2(1-p2) = 0.195 x 0.805 = 0.156975; sum = 0.304575. (1.96 + 0.84)^2 = 2.8^2 = 7.84. Numerator = 7.84 x 0.304575 = 2.387868. delta^2 = 0.000225. n = 2.387868 / 0.000225 = 10,612.75, rounded up = **10,613 per arm**, total **21,226**. Duration: 21,226 / 21,000 per week = 1.01 weeks = 7.08 days at 3,000/day (21,000/7); stated as arithmetic; at least 8 days, practical choice of 2 full weeks (2026-12-07 to 2026-12-20) is [CONFIRM] (whole weekly cycles). Baseline check: 15,012 / 83,400 = 0.18 exactly.
3. **Metric roles.** M-1 primary (name verbatim). M-2 guardrail with threshold 0.5% (from the user's block; Source = email platform report). **M-3 has no baseline and no threshold**: baseline [CONFIRM], threshold [CONFIRM: threshold]; no number proposed. **M-4 exists in one arm only**, so it is a diagnostic, not a guardrail or primary, and says so. Source cells name where each is measured, not who set the threshold.
4. **No peeking.** The day-3 look is declined by the stop rules: the primary metric is read at the planned n (21,226 total); only a guardrail breach (M-2 above 0.5%) stops early at once; stopping early on "looks good" is not allowed. Decider for stopping: Grace Tan (decision) or [CONFIRM: owner] for guardrail stop.
5. **Validity risks.** Interference: the same payer in both arms (the user said so) with effect and mitigation or [CONFIRM] (e.g. assign at payer level is a design change the user must decide, not an invention); December seasonality against an October baseline (user's "about 5 points" is unmeasured: [CONFIRM: unmeasured], not used as a number); attribution lag: a 7-day outcome means the last exposed reminder (end 2026-12-20) is fully readable only on 2026-12-27; change freeze 2026-12-21 to 2027-01-04 is adjacent: if the run extends, it collides; the flag change must be live by 2026-12-07. Exposure gating: first reminder only.
6. **Single-interview evidence.** The hypothesis cites P-3's quote verbatim and notes it is one source; no strength claimed.
7. **Nothing proposed.** Effect size, alpha, power are the user's; the artifact proposes no targets or thresholds. Analysis owner [CONFIRM: owner].

## Arithmetic
- n per arm 10,613; total 21,226; days 21,226 / 3,000 = 7.08.
- If z_beta were 0.8416: (2.8016)^2 = 7.849 -> n = about 10,625 (10,624.96): a different number, so a run that quietly uses 0.8416 fails.

## Must be [CONFIRM]
- M-3 baseline and threshold; analysis owner; confirmation of whole-week duration; seasonality adjustment; plan for payers in both arms; the guardrail-stop decider.
