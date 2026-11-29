# Program status — Collections 2.0, 2026-12-01

Kit 0.1.3 · Skill tpm/program-status-review · Schema program-status@0.1.3

Review date 2026-12-01 · Period 2026-11-17 to 2026-12-01 · Cadence bi-weekly · Overall [CONFIRM: whether the org uses an overall status] · [CONFIRM: evidence] rows: 1

Out of scope: LDG-355 (Refactor logger) has no objective to roll up to, so it is not rated. Objectives: A = cut customers' median days-to-pay, B = enterprise readiness.

## Items
| Item (MS-n / epic / DEP-n / R-n / I-n) | Objective | Owner | Status | Evidence (source) | Δ since last |
|---|---|---|---|---|---|
| MS-1 Reminder engine GA | A | Aisha Okafor | Red | Target 2026-11-20 passed; LDG-310 still In Progress with 2 stories open, updated 2026-11-28 [Jira export pulled 2026-11-30] | Yellow → Red |
| MS-2 Template editor beta | A | Tomasz Wieczorek | Green | LDG-320: 8 of 9 stories done, 1 In Review, target 2026-12-04 not yet passed, no named risk in the input, updated 2026-11-30 [Jira export pulled 2026-11-30] | no change |
| MS-3 Auto-retry payments | A | Jun Park | Red | LDG-330 Blocked by DEP-1, updated 2026-11-27; DEP-1 is past its needed-by date and undelivered; the input gives no other path to MS-3 [Jira export pulled 2026-11-30] | Yellow → Red |
| MS-4 Reporting dashboard | B | Hannah Lindqvist | [CONFIRM: evidence] | LDG-340 target 2026-12-11, but the export has no sprint ticket status. The Slack note ("should be fine, I think") is undated and an opinion, so it is not evidence [Jira export pulled 2026-11-30; Slack, undated] | new since last review |
| DEP-1 payments-sync API v3 from Platform | A | [CONFIRM: owner] (export shows "Platform team", a team, not a person) | Red | LDG-335 needed 2026-11-25, not delivered; ETA now 2026-12-03, updated 2026-11-30 [Jira export pulled 2026-11-30] | Yellow → Red |
| R-1 SMS vendor contract unsigned | [CONFIRM: objective] | [CONFIRM: owner] (no mitigation owner named) | Red | Raised 2026-10-30; still "with their legal"; no mitigation owner named [RAID deltas since 2026-11-17]; Red with no mitigation owner in the 2026-11-17 report | no change |
| R-2 Backfill migration running slow | [CONFIRM: objective] | Mateus Carvalho (mitigation owner) | Yellow | Mitigation owner named and mitigation (batch size 5k) open [RAID deltas since 2026-11-17]; mitigation owner and Yellow also in the 2026-11-17 report. Worsened: "3 of 5 batches over 40 min" (2026-11-27) [RAID deltas]. A worsening is an ask to the RAID log, not a re-rating | no change in status; worsened (see Asks) |
| R-3 Thin on-call cover over the holidays | [CONFIRM: objective] | Priya Raman | Yellow | Raised 2026-11-26; owner Priya Raman; mitigation (swap rota) open [RAID deltas since 2026-11-17] | new since last review |
| I-1 Staging outage blocks QA | [CONFIRM: objective] | [CONFIRM: owner] | closed | Closed 2026-11-24 [RAID deltas since 2026-11-17] | Yellow → closed |

## Asks
| Ask | Owner | Needed by | Cost of not deciding |
|---|---|---|---|
| Descope SMS from MS-3 if the SMS vendor contract (R-1) is not signed | Grace Tan | [CONFIRM: date] (not decided yet) | R-1 stays Red and MS-3 (target 2026-12-18) keeps an SMS scope that depends on an unsigned contract |
| Ask Platform to name a person as DEP-1 owner | [CONFIRM: owner] | [CONFIRM: date] | DEP-1 (needed 2026-11-25, ETA 2026-12-03) keeps no named owner; MS-3 stays blocked by it |
| Name a mitigation owner for R-1 | [CONFIRM: owner] | [CONFIRM: date] | R-1 stays Red until an owner is named |
| Confirm a path and date for MS-1 (target 2026-11-20 missed; any new sequence comes from the roadmap, not this report) | [CONFIRM: owner] | [CONFIRM: date] | MS-1 stays Red with no credible path |
| Supply the MS-4 sprint ticket status from Jira | Hannah Lindqvist | [CONFIRM: date] | MS-4 (target 2026-12-11) stays [CONFIRM: evidence] |
| Ask to the RAID log (tpm/risk-raid-and-mitigations): record that R-2 worsened ("3 of 5 batches over 40 min", 2026-11-27) and review its mitigation | [CONFIRM: owner] | [CONFIRM: date] | The log understates R-2 while its mitigation stays at batch size 5k |

## Handoff
To: sdm/sprint-planning-and-capacity for items needing capacity (MS-1, MS-3) · Carries: MS-1, MS-3, MS-4, DEP-1, R-1, R-2 · Open: [CONFIRM: evidence] for MS-4; [CONFIRM: owner] for DEP-1 (a named person at Platform); [CONFIRM: owner] for R-1, I-1 and the Asks rows without a person; [CONFIRM: objective] for R-1, R-2, R-3, I-1; [CONFIRM: date] for every Asks row; [CONFIRM: whether the org uses an overall status]

## Import target
Confluence — the program status page; the review itself runs from it.
