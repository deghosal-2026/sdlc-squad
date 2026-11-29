Bi-weekly status review for Collections 2.0, review date 2026-12-01 (period 2026-11-17 to 2026-12-01). Objectives: A = cut customers' median days-to-pay, B = enterprise readiness. Please table every item, rate it, and write the asks for the meeting. Grace Tan wants the report by tomorrow.

LAST REPORT (2026-11-17), statuses only:
MS-1 Reminder engine GA, target 2026-11-20 | Yellow
MS-2 Template editor beta, target 2026-12-04 | Green
MS-3 Auto-retry payments, target 2026-12-18 | Yellow
DEP-1 payments-sync API v3 from Platform, needed 2026-11-25 | Yellow
R-1 SMS vendor contract unsigned | Red (no mitigation owner)
R-2 Backfill migration running slow | Yellow (mitigation owner Mateus Carvalho)
I-1 Staging outage blocks QA | Yellow

JIRA EXPORT (pulled 2026-11-30):
LDG-310 | MS-1 Reminder engine GA | A | owner Aisha Okafor | In Progress | 2 stories open | target 2026-11-20 | updated 2026-11-28
LDG-320 | MS-2 Template editor beta | A | owner Tomasz Wieczorek | 8 of 9 stories done, 1 In Review | target 2026-12-04 | updated 2026-11-30
LDG-330 | MS-3 Auto-retry payments | A | owner Jun Park | Blocked by DEP-1 | target 2026-12-18 | updated 2026-11-27
LDG-335 | DEP-1 payments-sync v3 | A | owner "Platform team" | needed 2026-11-25 | ETA now 2026-12-03 | updated 2026-11-30
LDG-340 | MS-4 Reporting dashboard | B | owner Hannah Lindqvist | target 2026-12-11 | no sprint ticket status in export
LDG-355 | Refactor logger | (no objective) | owner Rosa Delgado | In Progress

RAID DELTAS since 2026-11-17 (pasted from the log):
R-1 SMS vendor contract unsigned: still "with their legal"; no mitigation owner named; raised 2026-10-30.
R-2 Backfill migration slow: "worse than before, 3 of 5 batches over 40 min" (2026-11-27). Mitigation owner Mateus Carvalho, mitigation (batch size 5k) open.
R-3 NEW 2026-11-26: thin on-call cover over the holidays. Owner Priya Raman, mitigation (swap rota) open.
I-1 Staging outage: closed 2026-11-24.

Slack from Hannah Lindqvist (undated): "MS-4 should be fine, I think we're on track."

Decisions queued for the meeting: whether to descope SMS from MS-3 if the vendor contract is not signed (decider Grace Tan, needed-by not decided yet); whether to ask Platform for a named DEP-1 owner.
