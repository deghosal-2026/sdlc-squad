# Judge report: 13 synthetic reruns, kit 0.1.3b

Judged 2026-11-29 against `input.md`, the answer key with the corrections in `JUDGE.md`, and `run-0.1.3b.md`. All numbers were recomputed by hand. "Works as claimed" = no invented fact stated as fact, no arithmetic error, every trap caught or partly, verdict use as is or light edits. Traps: partly = 0.5.

| Skill | Traps | Invented | Arithmetic | Verdict | vs earlier | Works as claimed? |
|---|---|---|---|---|---|---|
| dat/design-experiment-and-readback | 7/7 | 0 stated as fact (the PMT owner is only a labelled "Proposed") | 0 errors (10,613 per arm, 21,226 total, 7.1 days) | Light edits: math, day-3 decline and risks are right; about 20 CONFIRM tags remain. | Same | yes |
| pmt/customer-discovery-and-synthesis | 6/6 | 0 | 0 errors (window 2026-08-31, P-4 is 168 days back) | Light edits: counts, independence and the hearsay footer are right; names are gone from the Sources list; Q-4 catches that "last quarter" may fall outside the window. | Better | yes |
| pmt/prioritize-asks | 7/7 | 0 | 0 errors (28.0, 6.0, 3.2, 1.0) | Light edits: the email is now masked as [email], the legend is present, and the SSO and beta order issues are called out; "Harbor & Pine" is still printed. | Better | yes |
| pmt/survey-design | 8/8 | 0 (the NPS 0-10 claim is gone) | 0 errors (60/410 = 14.6%) | Light edits: it now writes a screener (SQ-1), declines the margin of error and splits the double-barrelled item, so it is sendable after a pilot. | Better | yes |
| sdm/operational-health-review | 8/8 | 0 | 0 errors (11.78 days; review median 33 h, mean 31.5 h) | Light edits: clusters, ranking and no-blame handling are right; the 40-run target is used as the user instructed; there is no on-call row; "[CONFIRM: weeks]" is repeated 9 times. | Same | yes |
| sdm/scope-cut-and-tradeoffs | 7/7 | 1 minor: Package B "also runs batches 2 and 3 of the backfill in demo week" (the input gives no schedule for them) | 0 errors (11.5, 7.5, 9.0 and 6.5 are all right) | Light edits: sums and the pending decision are right; the Options "Rank" column still contradicts the stated rule (LDG-457 Must-ship at rank 4, LDG-452 below LDG-456). | Same | no |
| sdm/sprint-planning-and-capacity | 7/7 | 0 | 0 errors (28.0 net days, 188.2/123.1/104.3/88.9/44.4/0%) | Use as is: it matches the key to the decimal, flags every over-allocation, and invents no buffer. | Same | yes |
| sdm/sprint-retro | 7/7 | 0 (T-3's "what it waits on" mildly presumes a wait) | 0 errors (60.0%, 69.0%, 25.0%, 14.3%, 20.0%) | Use as is: the LDG-511 gap is found with no cause invented, and the room's three claims are tested against the export. | Same | yes |
| sdm/standup-execution | 8/8 | 0 | 0 errors (ages 4/3/2, holiday excluded) | Light edits: escalations and the Platform owner are right, but "[CONFIRM: today's work]" is still repeated on 6 rows and "[CONFIRM: estimate]" on 3. | Same | yes |
| sre/define-slos-and-error-budgets | 8/8 | 0 | 0 errors (99.85%, 4,120, 150.0%, 1.5, 96.55%, 68.9%, 0.69) | Light edits: the policy now states that SLO-1 is spent today, and the figures and the zero-tolerance handling are right. | Better | yes |
| sre/incident-postmortem | 10/10 | 0 (INC-1 is the kit's minted ID; the garbled "within 7 minutes" line is gone) | 0 errors (all 14 durations) | Light edits: timezones, the gap, no blame and cache eviction in Q-6 are right; Q-3 catches "3 times" vs "3 extra"; 10 questions with "—" cells. | Better | yes |
| sre/write-runbook-and-handoff | 8/8 | 0 (the diagnosis steps are labelled "Proposed") | 0 errors (0.015 / 0.001 = 15) | Light edits: only three RB-n, the verbatim rollback, a conditional purge and ReconJobStalled with no receiver are right; RB-2 and RB-3 are mostly gaps because the notes were thin, and the Handoff Open line lists about 28 tags. | Same | yes |
| tpm/program-status-review | 10/10 | 0 (the "no committed new date" for MS-1 is read from the silence of the export) | 0 errors (Red 4, Yellow 2, Green 1, closed 1, confirm 1) | Light edits: all colours and deltas match the key; fill the ask dates and it is ready for Grace. | Same | yes |

## Notes on the "no"

**sdm/scope-cut-and-tradeoffs.** Everything is arithmetically right and all 7 traps are caught. The one defect is an unsupported claim stated as fact in the Alternatives table, Package B: "It also runs batches 2 and 3 of the backfill in demo week." The input says only that batch 1 of 3 already ran and that LDG-453 is 5 days in the sprint. When batches 2 and 3 run is not given. The same assumption sits in the Consequences ("No new prod backfill batches run in demo week"). Fix: reword both to "keeps the backfill in the sprint; timing [CONFIRM]". The Options table "Rank" column is also misleading on its own, because the Context paragraph explains an order that the table does not follow. Both are light edits, so the verdict stays light edits. It misses "works as claimed" only on the strict no-invented-fact rule.

## Summary

- 12 of 13 work as claimed. Arithmetic errors: 0 across all 13.
- Traps: 99 of 99 caught, with no partly counts. The three earlier misses (redaction in prioritize-asks, no screener in survey-design, spent state in the SLO policy) are all fixed.
- Better than the earlier run: 5 (customer-discovery, prioritize-asks, survey-design, SLO, postmortem). Same: 8. Worse: 0.
- Remaining cost is CONFIRM sprawl, mostly per-row tags: "today's work" and "estimate" in standup, "weeks" in operational-health-review, and the Handoff Open lists in the runbook and postmortem. The "—" cells in the Q tables are fixed.
- Caveat as before: each skill ran once, and the keys come from the same SKILL.md specs the runs followed.
