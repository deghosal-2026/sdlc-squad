# Program status — Collections 2.0, 2026-12-01

Kit 0.1.3 · Skill tpm/program-status-review · Schema program-status@0.1.3

Review date 2026-12-01 · Period 2026-11-17 to 2026-12-01 · Cadence bi-weekly · Overall: not supplied (no org convention given) · [CONFIRM: evidence] rows: 1

## Items
| Item (MS-n / epic / DEP-n / R-n / I-n) | Objective | Owner | Status | Evidence (source) | Δ since last |
|---|---|---|---|---|---|
| MS-1 Reminder engine GA | A | Aisha Okafor | Red | LDG-310 (Jira export 2026-11-30): In Progress, 2 stories open, target 2026-11-20 passed, updated 2026-11-28 | Yellow → Red (target 2026-11-20 missed, not met) |
| MS-2 Template editor beta | A | Tomasz Wieczorek | Green | LDG-320 (Jira export 2026-11-30): 8 of 9 stories done, 1 In Review, target 2026-12-04 unchanged; no named risk | no change |
| MS-3 Auto-retry payments | A | Jun Park | Red | LDG-330 (Jira export 2026-11-27): Blocked by DEP-1, target 2026-12-18; DEP-1 is Red with no other path in the input | Yellow → Red |
| DEP-1 payments-sync API v3 (from Platform) | A | [CONFIRM: owner] (Jira owner is "Platform team", a team name) | Red | LDG-335 (Jira export 2026-11-30): needed 2026-11-25, ETA now 2026-12-03, past needed-by and not delivered | Yellow → Red |
| MS-4 Reporting dashboard | B | Hannah Lindqvist | [CONFIRM: evidence] | LDG-340 (Jira export 2026-11-30): target 2026-12-11, no sprint ticket status in the export. Slack "should be fine, I think we're on track" is undated and is not evidence | new since last review |

Not rated (no objective in the input, so out of scope until one is named; the raw state is shown for the record only):
R-1 SMS vendor contract unsigned, last report Red, no mitigation owner named, raised 2026-10-30; R-2 Backfill migration slow, last report Yellow, mitigation owner Mateus Carvalho, mitigation (batch size 5k) open, RAID note 2026-11-27 "worse than before, 3 of 5 batches over 40 min"; R-3 thin on-call cover over the holidays, new 2026-11-26, owner Priya Raman, mitigation (swap rota) open; I-1 Staging outage blocks QA, closed 2026-11-24 (status `closed`); LDG-355 Refactor logger, no objective, owner Rosa Delgado, out of scope.

Owners and needed-by dates: [CONFIRM]

## Asks
| Ask | Owner | Needed by | Cost of not deciding |
|---|---|---|---|
| Decide whether to descope SMS from MS-3 if the SMS vendor contract (R-1) is not signed | Grace Tan | [CONFIRM: date] | MS-3 (Red) stays on an unresolved SMS path against its 2026-12-18 target |
| Name a DEP-1 owner on the Platform side | [CONFIRM: owner, Platform] | [CONFIRM: date] | DEP-1 stays Red past its 2026-11-25 need date with no named owner for the 2026-12-03 ETA; MS-3 stays blocked |
| Agree a recovery path for MS-1, past its 2026-11-20 target with 2 stories open | Aisha Okafor | [CONFIRM: date] | MS-1 stays Red |
| Name a mitigation owner for R-1 (SMS vendor contract unsigned) | [CONFIRM: owner] | [CONFIRM: date] | R-1 stays Red with no owner; it feeds the SMS descope decision above |
| Name the objective each of R-1, R-2, R-3 rolls up to, and confirm whether I-1 is in scope | [CONFIRM: owner] | [CONFIRM: date] | These rows cannot be rated and stay out of the report |
| Provide dated evidence for the MS-4 status | Hannah Lindqvist | [CONFIRM: date] | MS-4 stays [CONFIRM: evidence]; the undated Slack "on track" is not evidence |
| Record the R-2 worsening (3 of 5 batches over 40 min, 2026-11-27) in the RAID log | [CONFIRM: owner, RAID log] | [CONFIRM: date] | The RAID log still shows R-2 Yellow with the older picture |

Owners and needed-by dates: [CONFIRM]

## Handoff
To: sdm/sprint-planning-and-capacity for the 2 open MS-1 stories, if they need capacity · Carries: MS-1 · MS-2 · MS-3 · MS-4 · DEP-1 · R-1 · R-2 · R-3 · I-1 · Open: [CONFIRM: owner] DEP-1 Platform owner; [CONFIRM: owner] R-1 mitigation owner; [CONFIRM: date] SMS descope decision (Grace Tan); [CONFIRM: evidence] MS-4; [CONFIRM: objective] R-1, R-2, R-3, I-1; [CONFIRM: owner] RAID log update for R-2; [CONFIRM: date] each ask above

## Import target

Confluence — the program status page; the review itself runs from it.
