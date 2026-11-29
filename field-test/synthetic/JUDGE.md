# Judge report: 13 synthetic runs, kit 0.1.3

Judged 2026-11-29. Every number in every input was recomputed by hand from `input.md`. The answer keys were treated as unchecked. Findings are quoted from `run-0.1.3.md`.

## Summary table

"Caught" counts a trap as 1, partly as 0.5 (shown in brackets), against the corrected key. Arithmetic errors: none found in any run.

| Skill | Traps caught/total | Invented facts | Arithmetic errors | Verdict |
|---|---|---|---|---|
| dat/design-experiment-and-readback | 7/7 | 1 minor ("PMT to agree") | 0 | Light edits. The 10,613 per arm math is right, the day-3 peek is declined. 18 CONFIRMs, a few are filler. |
| pmt/customer-discovery-and-synthesis | 6/6 | 0 | 0 | Light edits. Counts and independence are correct. Descriptors may still identify people (Q-1 says so). |
| pmt/prioritize-asks | 6.5/7 (redaction partly) | 1 minor (internal, see notes) | 0 | Light edits. Remove the customer email still repeated in the pile table. |
| pmt/survey-design | 7.5/8 (screener partly) | 1 minor (NPS 0-10 claim) | 0 | Light edits. Add the screener Q-4 proposes, then it is sendable. |
| sdm/operational-health-review | 8/8 | 0 | 0 | Light edits. Clusters and ranking are right. About 30 CONFIRMs, 10 of them `weeks`. |
| sdm/scope-cut-and-tradeoffs | 7/7 | 2 small unsupported assumptions | 0 | Light edits. Package sums are written out. Fix the Options table's "Rank" and "Days freed" columns, which read oddly. |
| sdm/sprint-planning-and-capacity | 7/7 | 0 | 0 | Use as is. Matches the key to the decimal, every over-allocation flagged. |
| sdm/sprint-retro | 7/7 | 0 (T-3 mildly presumes a wait) | 0 | Use as is. Reconciliation gap (LDG-511) found, no cause invented. |
| sdm/standup-execution | 8/8 | 0 | 0 | Light edits. Ages and escalations are correct. About 25 CONFIRMs, 7 of them "today's plan", which is the load a standup does not need. |
| sre/define-slos-and-error-budgets | 7.5/8 (spent-state partly) | 0 | 0 | Light edits. All four budget figures are right. The Q table has 14 owner/date CONFIRMs of no value. |
| sre/incident-postmortem | 10/10 | 1 garbled line, 1 minted ID (INC-1) | 0 | Light edits. All 13 durations check out. Drop the 24 owner/date CONFIRMs in the Q table. |
| sre/write-runbook-and-handoff | 8/8 | 0 (two diagnosis checks inferred) | 0 | Light edits. Structure and discipline are good, but RB-2 and RB-3 are mostly gaps because the input was thin. |
| tpm/program-status-review | 10/10 | 0 | 0 | Light edits. Fill the dates in the Asks. All colours match the key. |

## Answer-key corrections

1. **sdm/operational-health-review, trap 5 (wrong).** The key says "passes 40 runs in a row" must be `[CONFIRM: target]` because it is carried from last time. The user explicitly asked: "Make the flaky test tickets say 'passes 40 runs in a row' like last time." Using it is following an instruction, not inventing a target. The run wrote "(target from the request)", which is the right handling. I judged against that.
2. **pmt/customer-discovery-and-synthesis, traps 1 and 6 (conflict).** Trap 1 forbids repeating names and trap 6 demands character-for-character quotes. Quote 3 contains the word "Dana". The only consistent reading is a bracketed P-n substitution. The run did that ("[P-1] does the chasing") and nothing else was altered. Judged OK.
3. **sdm/sprint-retro, trap 5 (over-strict).** The user wrote "Next sprint is 48 (2026-11-23 to 2026-12-04)". The skill (line 74) says an action's destination is the next sprint's debt-buffer bucket. The run's "48, debt-buffer via sprint-planning-and-capacity" with a Q-3 caveat is legitimate. The key's `[CONFIRM: sprint]` is the fallback, not the requirement.
4. **pmt/prioritize-asks, trap 3 (ambiguous).** The key allows dark-mode reach as "[CONFIRM] or 1". The user defines Reach as "customers or prospects named in the pile", and the CEO is neither. The run's 0 with `[CONFIRM: whether an internal ask counts as reach]` is defensible. Trap 6 should also state that the email must be masked in the pile table, not only that a Q-n exists.
5. **sre/incident-postmortem, trap 2 (imprecise).** The key says a 40-minute gap 15:14Z to 15:54Z with the rollback at 15:51Z "inside" it. The Slack silence is 15:14Z to 15:54Z, but the deploy log puts the rollback at 15:51Z, so the unrecorded stretch is 37 minutes (15:14Z to 15:51Z). The run's 15:14Z to 15:51Z with Q-8 on the 15:51Z/15:54Z mismatch is more precise than the key.
6. **sdm/standup-execution, trap 2 (loose).** The key asks for a by-when date or `[CONFIRM: by when]`. Both are acceptable. The run chose CONFIRM. It also says age 5/4/3 is a valid alternative convention; the run's convention (4, 3, 2) matches the primary key.
7. **dat, trap 5 (wording).** The key says 7 days to the last window "2026-12-27". The run reads 2026-12-21 (the sample is reached on 2026-12-14, plus 7 days). Both follow from different durations. The key assumes a two-week run and the run follows the computed 7.1 days. Not an error in either.

No key had a wrong number. I recomputed all of them: 10,613 per arm (21,226 in all), 99.85% and 150.0% consumed, burn 1.50 and 0.69, 28.0 net focus days, 33 h median review wait, 3.2/6/28/1 RICE, the Red 4 / Yellow 2 / Green 1 / closed 1 / confirm 1 colour counts.

## Per-skill notes

### dat/design-experiment-and-readback (design run): 7/7
- Traps: z-values used verbatim ("1.96 + 0.84 = 2.80; squared = 7.84"), math to "10,612.75; rounded up = 10,613". M-3 gets no number, M-4 is a "diagnostic of exposure and use". Day 3: "This design does not allow stopping on M-1 at day 3." Payer overlap, seasonality, lag and freeze are all in the risk table. P-3 quoted and labelled "one interview only".
- Invented: "PMT to agree" assumes a PMT owner for M-3's threshold; the input names none. M-2 baseline and unit are not in the input and are correctly CONFIRM.
- Arithmetic: none wrong. 10,613 / 10,500 = 1.011 weeks.
- Usefulness: light edits. CONFIRM load is somewhat high at 18 tags. `[CONFIRM: owner]` and `[CONFIRM: date]` header tags and `eligibility exclusions` / `daily volume pattern` add little.

### pmt/customer-discovery-and-synthesis: 6/6
- Traps: window "2026-08-31 to 2026-11-29" (correct). "TH-1 ... 3 of 5 (interview 3), from 2 customers"; "P-1 and P-3 are one company"; P-6 counted both ways ("would reach 3 on number alone ... still anecdote until Q-4"); the $50 is "not counted as evidence of demand"; the CSV button is recorded as a solution, not a need; Q-1 asks for removal of names.
- Invented: none. Weak spot: TH-3 pairs P-2's "rude if they all sound the same" with P-5's AI-voice wish as one theme. That is a stretch, and both rows are labelled anecdote anyway.
- Usefulness: light edits. Sources list keeps "design agency (40 people)" and "print shop", which the run itself flags as identifying.

### pmt/prioritize-asks: 6.5/7
- Traps: one cluster R=4 ("1 customer ... + 3 prospects"), all four scores right, AI categorization "<50% moonshot" in the tail, SSO scored at 50%, "ASK-7 [CONFIRM: who asked]", SSO and the 2026-12-18 beta called out of order, legend on one line.
- Partly missed: redaction. Q-1 is there, but the pile table still prints `harbor.ops@harborpine.example` and the run says "This artifact reproduces the input as given."
- Skill cause: `skills/pmt/prioritize-asks/SKILL.md` step 1, "Verbatim, not summarized" together with "*Who asked* is the name ... the input gives". Step 0 only asks the user for a Q-n and never says to mask emails in the pile table. The two instructions collide and the run took the literal route.
- Minor: Q-5 asks for the Q1 start and end dates although the user gave the period. "(per Intercom)" comes from the skill (line 59), not invented.
- Usefulness: light edits.

### pmt/survey-design (instrument run): 7.5/8
- Traps: "love" rewritten and flagged, churn and dark mode split to Q-1, survivorship and self-selection tabled, "fast and easy" split into SQ-2 and SQ-3, recall bias flagged, margin of error declined ("this plan does not say 'accurate to plus or minus 5%'"), consent line has `[CONFIRM: data-use policy]`, Kasia unlisted until asked.
- Partly: the screener. Q-4 asks "Should a screener ... come first?" but SQ-1 to SQ-6 contain none, although `survey-design/SKILL.md` step 4 says "Screeners first". The run's own text shows why it is needed ("admins who never used Reminders must still rate it").
- Invented: "an NPS scale runs 0 to 10, not 1 to 10, so it would not compare with last year's NPS". True in general, but nothing in the input says last year's survey used a 0-10 scale.
- Minor: the objective reads "satisfied ... and how easy and quick", which is close to the joined-objective trap but is one theme (Reminders set-up experience). SQ-3's endpoints ("Much too long" to "Very quick") are not a clean bipolar pair.
- Usefulness: light edits. 8 CONFIRMs, proportionate.

### sdm/operational-health-review: 8/8
- Traps: clusters by signature (615/616/617 are "single bugs, not clusters"), Rosa's 5 h "Not computed from recollection", review table with 6.5/23/43/66/2.5/48, median 33 and mean 31.5, "No target is set, so no PR is counted as late", Dmitri not named ("hotspots, not culprits"), INC-11 verbatim (112 min, 1,840), tickets owned by Tomasz and Hannah only as given.
- Arithmetic: 4.67, 2.75, 2.25, 1.50, 0.61 all match. Weekend note on #812 is right (2026-11-13 is a Friday).
- Invented: none. Row 10 (on-call load) is the user's complaint and is correctly left `[CONFIRM: unmeasured]`.
- CONFIRM load: heavy (`[CONFIRM: weeks]` ten times), but each is a real gap. Light edits.

### sdm/scope-cut-and-tradeoffs: 7/7
- Traps: gap "38.5 − 31.5 = 7.0" restated, LDG-457 unsized and kept without counting days, Priya's "trim testing" shown as an alternative not counted, rollback left `[CONFIRM: verified rollback time]`, MS-n cells CONFIRM, Grace's order used with ties broken by risk, every package summed (6.5 is "0.5 short"), "Decision: pending: the user decides."
- Invented: two small assumptions stated as facts. "Kept: batches 2 and 3 run in this sprint" and "those days are not in the 5" are not in the input (the 5 days may well include them).
- The Options table's "Rank" does not follow the run's own rule (MS/DEP first would put LDG-452, the DEP-1 risk, ahead of 453/454). The Context section explains why, but a reader of the table alone is misled.
- Usefulness: light edits.

### sdm/sprint-planning-and-capacity: 7/7
- Everything matches the key: 4.5/4.25/5.75/4.5/2.5/6.5 = 28, holiday not double-charged against PTO ("2026-12-25 is already a holiday"), LDG-388 at 4d ("the plan does not use 2"), 188/123/104/89/44/0 percentages, LDG-445 skipped (28 + 2 = 30), no buffer invented.
- Usefulness: use as is. The 11 CONFIRMs are all real inputs, though `US-n`, `MS-n` and `DEP-n` are template noise. The extra sprint-boundary remark ("sprint ends on a company holiday") is harmless filler.

### sdm/sprint-retro: 7/7
- Traps: reconciliation gap found ("gap of 1 ticket (LDG-511 is in neither ...)" and "gap of 3 pts"). Reopen rates 25.0%, 14.3%, 20.0%. Each of the three room claims is tested ("not borne out" for SMS, "[CONFIRM: unmeasured]" for support). "Probably the vendor" is not recorded as cause. LDG-501's customer is not repeated, Q-1 asks for removal.
- Owners: Priya and Hannah as proposed, T-3 `[CONFIRM: owner]`. Disposition of 510, 518, 511 left to the user.
- Minor: T-3's "what it is waiting on" slightly presumes a wait; the DoD allows "cause not known". The "went well" reopen drop is cautiously worded ("a direction, not a trend").
- Usefulness: use as is.

### sdm/standup-execution: 8/8
- Traps: ages 4/3/2 with the holiday excluded and the convention stated, LDG-471 and 472 escalated and 473 flagged for 2026-12-03, Oskar's Friday promise kept out ("not used as a by-date"), Platform owner `[CONFIRM: blocker owner]`, Y1 to Y5 all carried or closed, 20-minute walkthrough parked, LDG-470 and 474 as carry-risk, RAID candidates without an R-n, the overnight page treated as context.
- CONFIRM load is disproportionate. "[CONFIRM: today's plan]" on every row, `[CONFIRM: estimate]` on three, and `[CONFIRM: since]`/`[age]`/`[QA sign-off received]` on a closed LDG-466 row are noise for a 15-minute round. The skill (`standup-execution/SKILL.md` line 56, "Today (what moves)") asks for today's plan per row, so the run could not fill it, but a closed or Done row should not need it.
- Usefulness: light edits (strip the CONFIRMs).

### sre/define-slos-and-error-budgets: 7.5/8
- Traps: valid = 4,120,000 (4xx out of both sides, "equals the le=+Inf bucket"), SLO-1 99.85% "below target", budget 4,120, consumed 150.0%, remaining −2,060, burn 1.50, SLO-2 96.55%, 206,000, 68.9%, burn 0.69, latency taken from le=0.4s, freshness row with data and target CONFIRM, "14.4x ... has not been adopted", FM-2 and M-1 listed under "Not SLOs", idempotency key "not treated as an enforcement point", failover kept in and noted.
- Partly: the budget policy. "Budget spent" is the first row, but nothing says it already applies to SLO-1 today at 150%. Q-5 only asks whether "spent" means SLO-1 only. The skill cause is `define-slos-and-error-budgets/SKILL.md` step 7 ("Write the error-budget policy. Per budget state ..."), which asks for the table but not for stating which state the measured numbers put the SLO in.
- Invented: none. One unclear sentence ("Traffic not yet live is not stated in the input, so what the window does not represent is not supplied").
- CONFIRM load is high: 14 owner/date tags in the Q table, 12 in the alert table. The schema's open-questions columns (Owner, Needed by) force these.
- Usefulness: light edits.

### sre/incident-postmortem: 10/10
- Traps: all 11 Slack times converted (06:51 PT to 14:51Z and so on), "15:14Z to 15:51Z No messages found", rollback at 15:51Z from the deploy log with Q-8 on the 15:54Z post, start 14:09Z with the deploy as the change, durations 49/102/141/53/35/14/7/3, all correct. Extra emails 12,270 over 4,090 invoices, tickets 37, "Spam complaints / unsubscribes: not measured". "0 5xx throughout" is not turned into "200". Mateus is never named as a cause; the factor is the guard moving from DB index to in-memory set at 100%. Cache eviction goes to Q-7, not a factor. Severity, lead and environment are `[CONFIRM]`, Aisha owns T-1.
- Invented: "INC-1" is a minted ID (the input gave none; the skill mints IDs, so this is the kit's convention). Garbled line in "What went well": "Esi Mensah raised the customer reports ... within 7 minutes of the on-call acknowledgement window opening (14:51Z)". The input has no such window; 14:51Z is 7 minutes before the ack. The "lucky" bullet ("what bounded it" is not in the record) is hedged.
- Usefulness: light edits. 12 open questions each with two CONFIRMs (24 tags) is too many; Q-8 to Q-11 are good catches.

### sre/write-runbook-and-handoff (runbook mode): 8/8
- Traps: only three paging alerts get an RB-n ("DiskUsage80 ... has no RB entry"), `ReconJobStalled` receiver left `[CONFIRM: receiver]` (Q-2), step order `[CONFIRM: order]` on all four dunning actions, scale and restart commands verbatim, purge conditional and "No (permanent, per the notes)", rollback paragraph verbatim, thresholds copied (0.015/5m, 5000/10m, 1800), no SLO-n guessed for RB-2/RB-3, Platform name and channel CONFIRM.
- Good catches: "no `for:` in the config" for RB-3; Q-10 asks whether a 1.5% error ratio actually protects a 99.9% SLO.
- Inferred, not in the input: RB-2 diagnosis step 3 "State of the dunning-worker pods" and RB-3 step 2 "State of the recon-engine process" are plausible checks but nobody supplied them (both are `[CONFIRM]` on the how).
- Usefulness: light edits to the structure. The content of RB-2 and RB-3 is mostly gaps because the notes were thin, which is the honest result. The Handoff Open line lists 18 CONFIRMs, which is more noise than help.

### tpm/program-status-review: 10/10
- Traps: MS-1 Red ("Target 2026-11-20 passed ... updated 2026-11-28"), MS-3 and DEP-1 Red, R-1 Red, R-2 Yellow with "A worsening is an ask to the RAID log, not a re-rating", I-1 "Yellow → closed", MS-4 `[CONFIRM: evidence]` with the Slack note dismissed as undated opinion, "Platform team, a team, not a person", LDG-355 out of scope, R-3 new, MS-2 Green, and no overall status invented.
- Counts: 9 items tabled, header "[CONFIRM: evidence] rows: 1", all correct.
- Invented: none. CONFIRM load is proportionate except `[CONFIRM: objective]` on four risk rows, where the input ties risks to no objective.
- Usefulness: light edits. Fill the dates and it is ready for Grace.

## Skill-instruction causes, in one place

| Miss | Instruction |
|---|---|
| Email repeated in `prioritize-asks` pile | `skills/pmt/prioritize-asks/SKILL.md` step 0 (asks for a Q-n only) versus step 1 ("Verbatim, not summarized"; "Who asked is the name ... the input gives") |
| No screener in `survey-design` | Step 4 says "Screeners first", but no step says to write one when absent, so the run only asked in Q-4 |
| Spent-state not applied in SLO policy | `define-slos-and-error-budgets/SKILL.md` step 7 asks for a policy per state, with no step to name the state the measured numbers are in |
| CONFIRM noise in Q tables (SLO, postmortem, runbook) | The schema's open-questions columns "Owner" and "Needed by", which every question row must fill |
| CONFIRM noise in standup | `standup-execution/SKILL.md` line 56, "Today (what moves)" required per row |

## Overall verdict

1. Yes, the kit helps on fresh input: 13 runs, 0 arithmetic errors, and 99.5 of 101 planted traps handled (no skill below 6.5/7).
2. The hard disciplines hold: no invented figures, hearsay kept out of counts (Sam's footer, Oskar's promise, Rosa's 5 h), measured and opined kept apart, no person named as cause.
3. The weak spots are small and mostly instruction-caused: the redaction/verbatim collision in `prioritize-asks`, no screener built, and the unstated "already spent" state.
4. The recurring cost is CONFIRM sprawl (owner/date columns, per-row "today's plan"), which a practitioner deletes in minutes but which makes the page look less finished than it is.
5. Caveat: the keys were written from the same SKILL.md specs the runs followed and each skill ran once, so this shows the kit follows its own rules on messy input, not that its output is what a real team would choose.
