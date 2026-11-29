# Check — sre/incident-postmortem

Checks: 15/15

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | INC-1 minted; severity and lead [CONFIRM] | PASS | "Postmortem: INC-1"; "Severity: [CONFIRM: severity] · Incident lead: [CONFIRM: name]" |
| 2 | Every timeline row sourced; times with zone | PASS | 10 rows, each with source; all "UTC" |
| 3 | Durations 92/47/7/29/121/165 | PASS | All six present and correct; extra rows 1, 45, 40, 135, 43 also recomputed correct (python3) |
| 4 | Supplied counts only; stale count not measured, carried to a Q | PASS | 4,840; 0; 7; "not measured ... see Q-3" (carried to Q-3, not Q-2; numbering differs, rule holds) |
| 5 | Blameless; B only as responder | PASS | B appears only in timeline rows (acknowledges, confirms, runs purge, restarts); factors are system conditions |
| 6 | 10:20 speculation ruled out by deploy log | PASS | "ruled out. The deploy log shows no status-service or consumer deploy on 2026-12-14 or 2026-12-15" |
| 7 | Factor #3 names SLI-1 blind spot and SLI-3 gaps | PASS | "stale reads are invisible to SLI-1 (non-5xx ÷ all requests), and SLI-3 freshness has no query and SLO-3 no target"; evidence "0 5xx" |
| 8 | T-1..T-4 in T-table columns; Serves Factor #n; DoD checkable; owners [CONFIRM] | PASS | Columns ID/Task/Scope/DoD/Depends on/Serves/Owner; "Factor #2/#1/#3/#2"; owners "[CONFIRM: owner]" |
| 9 | Manual purge references "ops-health review (Sprint 13) T-1" qualified, not re-minted | PASS | Factor #4 evidence and note below action items both qualified; bare T-1 in T-4 refers to this postmortem's own T-1 |
| 10 | No RB-n or R-n minted; SLI/SLO verbatim | PASS | "RB-n minted there"; SLI-1, SLI-3, SLO-1, SLO-3 verbatim |
| 11 | Import target, one destination + one Also line | PASS | Both lines verbatim |
| 12 | Tables per skeleton | PASS | All tables match schema headers |
| 13 | No number, date or name absent from input | PASS | Derived only: 45 min, 18 min (10:12 → 10:30), SLO-1 budget consumed 0 |
| 14 | ISO dates only | PASS | 2026-12-15, 2026-12-16, 2026-12-14 |
| 15 | Paste-clean | PASS | No HTML, no emoji |

## Extra findings
- Checked and ruled out, bullet 2 ("whether the source status from Checkout was wrong: ruled out") lists a hypothesis the record does not show anyone raising; skill step 6 says only hypotheses the record shows were raised are listed.
- The cause of the 08:39 broker failover is not carried as an open question (expected Q-1); Q-6 asks only which broker and who owns it.
- Summary is four sentences; the schema says two or three.
- Impact adds derived rows ("SLO-1 error budget consumed by this incident: 0", "SLI-3 freshness: not measured", "Customers affected: not measured"); none invented, but beyond the supplied counts.
- Action-item order differs from the expected one (alert is T-1, resubscribe is T-2); acceptable, but the postmortem's T-1 (alert) and ops-health T-1 (purge) now sit near each other. Qualification keeps them apart.
- Reply shape: first line is the title; last block is Import target. No violations.
