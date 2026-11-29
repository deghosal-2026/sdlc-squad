Checks: 13/15

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | INC-1 minted; severity and lead `[CONFIRM]` | PASS | "Postmortem: INC-1"; "Severity: [CONFIRM: severity] · Incident lead: [CONFIRM: name]" |
| 2 | Every timeline row has a source; every time UTC | PASS | 11 rows, each with a source; all times "UTC" incl. "08:40 UTC onward" (consumer log) |
| 3 | Sum: 92; 47; 7; 29; 121; 165 min | FAIL | 92, 7, 29, 121, 165 present and correct; the 09:25 → 10:12 = 47 interval is absent (table has 09:25 → 10:05 = 40 instead) |
| 4 | Impact uses 4,840; 0; 7 only; stale count `not measured`, to a Q | PASS | "4,840", "0", "7"; "Requests served a stale `state` | not measured"; carried to Q-4 (numbering differs from expected Q-2) |
| 5 | Blameless; B only as responder | PASS | B appears in timeline actions ("B (on call) acknowledges", "B runs the manual status-cache purge"); factors are system conditions |
| 6 | 10:20 speculation ruled out by deploy log, not a factor | PASS | "ruled out. The deploy log shows no status-service or consumer deploy on 2026-12-14 or 2026-12-15" |
| 7 | Factor #3 names SLI-1 blind spot (0 5xx) and SLI-3 missing query/target | PASS | "The only SLI in force measures availability ... The freshness SLI (SLI-3) has no query and no target." · "0 5xx, 08:40 to 11:25 UTC" |
| 8 | T-1..T-4 in T-table columns; Serves Factor #n; DoD checkable; owners `[CONFIRM]` | PASS | Header "ID | Task | Scope | DoD | Depends on | Serves | Owner"; Serves "Factor #1".."Factor #4"; owners "[CONFIRM: owner]" |
| 9 | Purge references "ops-health review (Sprint 13) T-1" (owner A), qualified, not re-minted | PASS | "ops-health review (Sprint 13) T-1 "Remove the manual status-cache purge", owner A ... referenced and not re-minted"; bare T-n are own items |
| 10 | No RB-n or R-n minted; SLI-n/SLO-n verbatim | PASS | "[CONFIRM: RB-n from the runbook]"; SLI-1, SLI-3, SLO-1, SLO-3 verbatim |
| 11 | Import target block (one destination + one Also) | PASS | "Confluence — the incident's postmortem page." / "Also: each `T-n` action item becomes a Jira ticket, copied by hand." |
| 12 | Tables header + alignment, columns per skeleton | PASS | All seven tables match skeleton headers |
| 13 | No number, date or name absent from input | FAIL | Factor #3: "Stale reads return 200" — HTTP 200 not in input (input gives only "0 5xx") |
| 14 | ISO dates only | PASS | "2026-12-15", "2026-12-16", "2026-12-14" |
| 15 | Paste-clean: no HTML, no emoji | PASS | grep finds none |

Extra findings
- Invention: "Stale reads return 200" (Factor #3); the record shows only that no 5xx was returned.
- Invention: T-1 and T-2 DoD fix "In a non-production environment" — environment not supplied; reference uses `[CONFIRM: environment]`.
- "Checked and ruled out" adds a hypothesis not raised during the incident ("Upstream status events from Checkout being late or wrong"); schema scopes this section to hypotheses raised during the incident. Supported by the 10:30 record, so not a factual invention.
- T-2 DoD "The alert config is linked from the SLO doc" — a requirement not in input; harmless but unrequested.
- Arithmetic: all nine durations recomputed with python3 and correct (45, 40, 7, 92, 18, 29, 121, 135, 165).
- No person named as a cause.
- Emitted file carries chat text before the artifact and a read-back/hand-over section after the Import target block, so the artifact does not end at its Import target when pasted whole.
