# Program status — Collections 2.0, 2026-12-01

Kit 0.1.3 · Skill tpm/program-status-review · Schema program-status@0.1.3

Review date 2026-12-01 · Period 2026-11-17 to 2026-12-01 · Cadence bi-weekly · Overall: none shown (no org convention supplied) · [CONFIRM: evidence] rows: 1

Objectives: A = cut customers' median days-to-pay; B = enterprise readiness (labels as in the Jira export).

## Items
| Item (MS-n / epic / DEP-n / R-n / I-n) | Objective | Owner | Status | Evidence (source) | Δ since last |
|---|---|---|---|---|---|
| MS-1 Reminder engine GA (LDG-310) | A | Aisha Okafor | Red | LDG-310 In Progress, 2 stories open; target 2026-11-20 passed and not met; updated 2026-11-28 [Jira export, pulled 2026-11-30] | Yellow → Red |
| MS-2 Template editor beta (LDG-320) | A | Tomasz Wieczorek | Green | LDG-320 8 of 9 stories done, 1 In Review; target 2026-12-04 not yet passed; no slip stated; updated 2026-11-30 [Jira export] | no change |
| MS-3 Auto-retry payments (LDG-330) | A | Jun Park | Red | LDG-330 Blocked by DEP-1; target 2026-12-18; updated 2026-11-27 [Jira export]; blocking dependency DEP-1 is Red, with no other path in the input | Yellow → Red |
| DEP-1 payments-sync API v3 from Platform (LDG-335) | A | [CONFIRM: owner] ("Platform team" is a team, not a named owner) | Red | LDG-335 needed 2026-11-25, not delivered; ETA now 2026-12-03; updated 2026-11-30 [Jira export] | Yellow → Red |
| R-1 SMS vendor contract unsigned | [CONFIRM: objective] | [CONFIRM: owner] (no mitigation owner named) | Red | Raised 2026-10-30; still "with their legal"; no mitigation owner named [RAID deltas paste; paste date not supplied] | Red → Red, no change |
| R-2 Backfill migration slow | [CONFIRM: objective] | Mateus Carvalho (mitigation owner) | Yellow | 3 of 5 batches over 40 min, 2026-11-27; mitigation (batch size 5k) open; mitigation owner named [RAID deltas]. Worsened since last review; recording that is an ask to the RAID log, not a re-rating | no change (worsened; see Asks) |
| R-3 Thin on-call cover over the holidays | [CONFIRM: objective] | Priya Raman | Yellow | Raised 2026-11-26; mitigation (swap rota) open; mitigation owner named [RAID deltas] | new since last review |
| I-1 Staging outage blocks QA | [CONFIRM: objective] | [CONFIRM: owner] | closed | Closed 2026-11-24 [RAID deltas] | Yellow → closed |
| MS-4 Reporting dashboard (LDG-340) | B | Hannah Lindqvist | [CONFIRM: evidence] | Target 2026-12-11; the Jira export has no sprint ticket status for LDG-340. The undated Slack remark "should be fine, I think we're on track" is an opinion, not evidence | new since last review |

Out of scope: LDG-355 Refactor logger has no objective in the Jira export, so it is not rated.

## Asks
| Ask | Owner | Needed by | Cost of not deciding |
|---|---|---|---|
| Decide whether to descope SMS from MS-3 if the SMS vendor contract (R-1) is not signed | Grace Tan (decider, per input) | [CONFIRM: date] | MS-3 (Red) keeps SMS scope with no decided fallback |
| Ask Platform for a named DEP-1 owner, and accept or challenge the ETA 2026-12-03 | [CONFIRM: owner] | [CONFIRM: date] | DEP-1 stays Red with no named owner, and MS-3 (target 2026-12-18) stays blocked |
| Name a mitigation owner for R-1 (SMS vendor contract) | [CONFIRM: owner] | [CONFIRM: date] | R-1 stays Red |
| Agree a recovery plan and a new date for MS-1 Reminder engine GA (target 2026-11-20 passed) | Aisha Okafor (Jira item owner) | [CONFIRM: date] | MS-1 stays Red with no date |
| Record R-2's worsening (3 of 5 batches over 40 min) in the RAID log | [CONFIRM: owner] | [CONFIRM: date] | The RAID log keeps showing R-2 without the worsening |
| Supply a sprint ticket status and evidence for MS-4 | Hannah Lindqvist | [CONFIRM: date] | MS-4 (objective B, target 2026-12-11) stays [CONFIRM: evidence] |

## Handoff
To: sdm/sprint-planning-and-capacity, only if MS-1 (2 stories open) or MS-2 (1 story in review) needs capacity [CONFIRM: capacity] · Carries: MS-1 · MS-2 · MS-3 · MS-4 · DEP-1 · R-1 · R-2 · R-3 · I-1 · Open: [CONFIRM: evidence] MS-4 status; [CONFIRM: owner] DEP-1; [CONFIRM: owner] R-1 mitigation; [CONFIRM: owner] I-1; [CONFIRM: objective] R-1, R-2, R-3, I-1; [CONFIRM: owner] and [CONFIRM: date] for each ask above; [CONFIRM: owner] for R-2 RAID-log entry; [CONFIRM: date] for the SMS descope decision (Grace Tan); [CONFIRM: owner] for the R-1 mitigation

## Import target
Confluence — the program status page; the review itself runs from it.
