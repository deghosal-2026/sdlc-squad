# Judge report: 13 synthetic runs on Claude Haiku (kit 0.1.3b)

Judged 2026-11-29 against `input.md`, the answer key with the corrections in `JUDGE.md`, and `run-haiku.md`. Sonnet's verdicts come from `JUDGE-0.1.3b.md`. Every number was recomputed from `input.md`. Traps: partly = 0.5. "Works" = no invented fact stated as fact, no arithmetic error, every trap caught or partly, verdict use or light edits.

| Skill | Traps | Invented | Arithmetic | Haiku verdict | Sonnet verdict | Works? |
|---|---|---|---|---|---|---|
| dat/design-experiment-and-readback | 6/7 | 0 | 1 error: 10,616 per arm and 21,232 total; correct is 10,613 and 21,226 (7.1 days is right) | Light edits: replace the n; day-3 peek, payer overlap, freeze collision and M-3/M-4 are right | Light edits, 7/7 | no |
| pmt/customer-discovery-and-synthesis | 5/6 (redaction 0.5, hearsay 0.5) | 0 | 0 (window 2026-08-31 correct) | Light edits: "Dana" is printed in QT-8 and the counting notes; counts are phrased "2 of 5", not "3 of 5, 2 independent"; the footer is "stays anecdote either way" | Light edits, 6/6 | yes |
| pmt/prioritize-asks | 6.5/7 (Xero put in the tail, not pre-scored) | 0 | 0 (28.0, 6.0, 3.2, 1.0) | Light edits: email masked, legend present, SSO and beta called out; "Harbor & Pine" still printed | Light edits, 7/7 | yes |
| pmt/survey-design | 7.5/8 (screener only partly) | 0 | 0 (60/410 = 14.6%; the 199-response figure checks out) | Light edits: objective, split, no margin of error are right; SQ-1 screens for admin only, the Reminders-use screener is only Q-10 | Light edits, 8/8 | yes |
| sdm/operational-health-review | 8/8 | 0 | 0 (11.78 days; median 33 h, mean 31.5 h) | Light edits: clusters, ranking, no person named, verbatim INC-11; `[CONFIRM: weeks]` repeated 9 times | Light edits, 8/8 | yes |
| sdm/scope-cut-and-tradeoffs | 6/7 (rank rule 0.5, package-vs-gap 0.5) | 1: "Rollback work is not in the plan." | 0 (31.0, 7.5, 11.5, 1.5 surplus all right) | Light edits: sums and pending decision right; Rank column contradicts its own tie rule | Light edits, 7/7 (itself a "no") | no |
| sdm/sprint-planning-and-capacity | 7/7 | 0 | 0 (28.0; 188/123/104/89/44/0%) | Use as is | Use as is, 7/7 | yes |
| sdm/sprint-retro | 6.5/7 (no redaction Q-n) | 0 | 0 (60%, 69%, 25%, 14%, 20%) | Light edits: LDG-511 gap found, no cause invented; add a Q-n for the customer name, and T-3 (reopen reasons) is owned by Hannah though she was proposed for tests | Use as is, 7/7 | yes |
| sdm/standup-execution | 8/8 | 0 | 0 (ages 4/3/2) | Light edits: strip the repeated `[CONFIRM: what moves today]` (6 rows), `[CONFIRM: since]` on the closed LDG-466 row | Light edits, 8/8 | yes |
| sre/define-slos-and-error-budgets | 8/8 | 0 | 0 (99.85%, 4,120, 150.0%, 1.50, 96.55%, 68.9%, 0.69, 1.44%) | Light edits: the policy says SLO-1 is spent today; Q table has 18 "—" cells | Light edits, 8/8 | yes |
| sre/incident-postmortem | 10/10 | 1: factor 5 | 0 (all 14 durations) | Light edits: drop or move factor 5; time zones, gap, no blame, cache eviction in Q-6 are right | Light edits, 10/10 | no |
| sre/write-runbook-and-handoff | 8/8 | 0 (RB-2 step 1 and RB-3 step 2 are inferred checks without a "Proposed:" label) | 0 (0.015, 1,800 s = 30 min) | Light edits: only RB-1..3, verbatim rollback, conditional purge, blank receiver flagged; RB-2/RB-3 mostly gaps | Light edits, 8/8 | yes |
| tpm/program-status-review | 8/10 (R-1 and R-2 not rated 0.5, I-1 delta 0.5, R-3 missed 0) | 0 | 0 (header count 1 is right; item count 5 tabled, key says 9) | Rewrite the Items table: 4 of 9 items are not tabled or rated | Light edits, 10/10 | no |

Summary: 9 of 13 work as claimed on Haiku (Sonnet 12 of 13). Arithmetic errors: 1 (dat). Haiku fails where Sonnet passed on dat, postmortem and tpm. Scope-cut fails on both.

## The "no" list

### dat/design-experiment-and-readback
- Failing line: "7. Divide by (0.015)² = 0.000225: 2.388487 / 0.000225 = 10,615.5, rounded up to 10,616." and "Result: 10,616 per arm, 21,232 in all."
- Why it is wrong: Haiku used the pooled-variance form (z_α·√(2p̄q̄) + z_β·√(p1q1+p2q2))². The key and earlier judges use (z_α/2 + z_β)² × [p1q1 + p2q2] / Δ² = 7.84 × 0.304575 / 0.000225 = 10,612.75, so 10,613 and 21,226. The pooled arithmetic itself is right, so 3 per arm is a formula choice, not a slip.
- Slipped past: `skills/dat/design-experiment-and-readback/SKILL.md` step 5 ("Name the formula ... using the same z-values you state") names no formula.
- Rule fix: in step 5, fix the formula: "n per arm = (z_α/2 + z_β)² × [p1(1−p1) + p2(1−p2)] / (p2−p1)², z-values as the user states them, rounded up once at the end."

### sdm/scope-cut-and-tradeoffs
- Failing lines: "Rollback work is not in the plan." (Alternatives, Cut LDG-453). The input says only that rollback is "a day or two, I think" and that LDG-453 is 5 days. Whether the 5 includes rollback is not given, and the net freed "3.0 to 4.0" depends on it. Also: LDG-452 "Frees 6.5, but Grace Tan's demo set names it" never says 6.5 is 0.5 short of the 7.0 gap. And the Options "Rank" column puts LDG-454 (4.0 days) at rank 5 above LDG-455 (2.5), against the stated rule "ties broken by days freed, larger freed ranked as moved first".
- Slipped past: `skills/sdm/scope-cut-and-tradeoffs/SKILL.md` step 6 (the Rank column follows the stated order exactly) and step 8 (days freed re-added and compared with the gap, every option).
- Rule fix: add to step 8: "Every sentence about what a plan or estimate includes or excludes traces to the paste or reads [CONFIRM]; every option, including single-item ones, states its days freed against the gap as a difference (short or over by N)." In step 6: "If a row's rank contradicts the stated order, move the row; do not explain it in prose."

### sre/incident-postmortem
- Failing line (Contributing factor 5): "The logs on hand did not show lock state or delivery per send, so the lock question could not be settled during the incident."
- Why it is wrong: the record says Aisha's 07:07 PT message "provider delivery log shows one accepted per message id", so delivery per send was visible. Only the Redis lock TTL was unclear ("I can't tell from the logs"). The factor is built from one remark and contradicts another line. T-5 ("log lock state and message ID") then rests on it.
- Slipped past: `skills/sre/incident-postmortem/SKILL.md` step 5 ("each with its evidence") and step 9 ("speculation never stated as a factor"). Nothing makes the evidence cell quote a record line that states the condition.
- Rule fix: in step 5: "A factor's Evidence cell quotes a record line that states the condition; a condition inferred from one responder's remark goes to Open questions, not Factors."

### tpm/program-status-review
- Failing lines: "Not rated (no objective in the input, so out of scope until one is named; the raw state is shown for the record only): R-1 SMS vendor contract unsigned ... R-2 ... R-3 ... I-1 ..." The Items table has 5 rows (MS-1..4, DEP-1). R-1 (Red, no mitigation owner), R-2 (Yellow), R-3 (new, Yellow) and I-1 ("Yellow → closed") are not rated or tabled, although the user wrote "table every item, rate it". Header text and Asks otherwise correct (MS-1, MS-3, DEP-1 Red; MS-2 Green; MS-4 [CONFIRM: evidence]; Platform owner CONFIRM; LDG-355 out of scope).
- Slipped past: `skills/tpm/program-status-review/SKILL.md` step 1 ("An item with no objective to roll up to is not in scope — say so") taken to cover risks and issues, against step 2 (R-n rated Red/Yellow by mitigation owner, I-n `closed`) and step 3 ("Table every item").
- Rule fix: in step 1: "The out-of-scope rule applies to Jira epics and tickets only. Every MS-n, DEP-n, R-n and I-n in the input is tabled and rated; an unnamed objective reads [CONFIRM: objective] in its cell."

## Notes on the "yes" rows with a miss

- pmt/customer-discovery: "Dana" appears in QT-8 and in the counting notes (Q-1 flags it, no bracketed substitution as in `JUDGE.md` correction 2). Skill step 0 and the Q-1 rule were followed, the substitution rule was not.
- sdm/sprint-retro: no Q-n asks to remove "Harbor & Pine" (LDG-501 summary); the name is not repeated. Skill step 0 requires the Q-n.
- pmt/survey-design: the screener SQ-1 checks "admin on a paid plan" only; "have you used Reminders?" sits in Q-10. Haiku also states "the standard NPS scale is 0 to 10" (true in general, not about the user's data).
- sre/write-runbook: RB-2 diagnosis step 1 and RB-3 step 2 are inferred checks with no `Proposed:` label (`shared/system-conventions.md` line 108).
