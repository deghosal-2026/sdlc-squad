# Program status — Collections 2.0, 2026-12-01

Kit 0.1.3 · Skill tpm/program-status-review · Schema program-status@0.1.3

Review date 2026-12-01 · Period 2026-11-17 to 2026-12-01 · Cadence bi-weekly · Overall: not given (org convention not supplied) · [CONFIRM: evidence] rows: 1

Objectives reported against: A = cut customers' median days-to-pay; B = enterprise readiness. Sources: last report 2026-11-17; Jira export pulled 2026-11-30; RAID deltas since 2026-11-17.

## Items
| Item (MS-n / epic / DEP-n / R-n / I-n) | Objective | Owner | Status | Evidence (source) | Δ since last |
|---|---|---|---|---|---|
| MS-1 Reminder engine GA (LDG-310) | A | Aisha Okafor | Red | Target 2026-11-20 passed; still In Progress with 2 stories open, updated 2026-11-28 (Jira export 2026-11-30) | Yellow → Red |
| MS-2 Template editor beta (LDG-320) | A | Tomasz Wieczorek | Green | 8 of 9 stories done, 1 In Review, target 2026-12-04 not yet passed, updated 2026-11-30 (Jira export 2026-11-30) | no change |
| MS-3 Auto-retry payments (LDG-330) | A | Jun Park | Red | Blocked by DEP-1, which is past its needed-by date; no other path in the input; target 2026-12-18, updated 2026-11-27 (Jira export 2026-11-30) | Yellow → Red |
| DEP-1 payments-sync API v3 from Platform (LDG-335) | A | [CONFIRM: owner] (export lists "Platform team", a team, not a person) | Red | Needed 2026-11-25, not delivered; ETA now 2026-12-03, updated 2026-11-30 (Jira export 2026-11-30) | Yellow → Red |
| MS-4 Reporting dashboard (LDG-340) | B | Hannah Lindqvist | [CONFIRM: evidence] | Target 2026-12-11; export carries no sprint ticket status. The undated Slack message ("should be fine, I think we're on track") is a sentiment, not dated evidence, so it is not used. | new since last review |
| R-1 SMS vendor contract unsigned | [CONFIRM: objective] | [CONFIRM: owner] (mitigation owner) | Red | Raised 2026-10-30; still "with their legal"; no mitigation owner named (RAID deltas); Red with no mitigation owner in the 2026-11-17 report | no change |
| R-2 Backfill migration running slow | [CONFIRM: objective] | Mateus Carvalho (mitigation owner) | Yellow | "Worse than before, 3 of 5 batches over 40 min" (2026-11-27); mitigation (batch size 5k) open, owner named (RAID deltas); Yellow with the same owner in the 2026-11-17 report | no change (worsening is an ask to the RAID log, see Asks) |
| R-3 Thin on-call cover over the holidays | [CONFIRM: objective] | Priya Raman | Yellow | Raised 2026-11-26; mitigation (swap rota) open, owner named (RAID deltas) | new since last review |
| I-1 Staging outage blocks QA | [CONFIRM: objective] | [CONFIRM: owner] | closed | Closed 2026-11-24 (RAID deltas) | Yellow → closed |

Out of scope: LDG-355 Refactor logger (owner Rosa Delgado) has no objective in the Jira export, so it is not reported.

## Asks
| Ask | Owner | Needed by | Cost of not deciding |
|---|---|---|---|
| Decide whether to descope SMS from MS-3 if the SMS vendor contract (R-1) is not signed | Grace Tan | [CONFIRM: date] (not yet decided) | R-1 stays Red with its contract unsigned since at least 2026-10-30, and MS-3 (target 2026-12-18) keeps SMS in scope while already Red |
| Decide whether to ask Platform for a named DEP-1 owner | Grace Tan [CONFIRM: owner of this decision; the input gives no decider] | [CONFIRM: date] | DEP-1 has no named person (the owner stays [CONFIRM: owner]); Platform's ETA is 2026-12-03, 8 days after the 2026-11-25 need, and MS-3 stays blocked |
| Name a mitigation owner for R-1 | [CONFIRM: owner] | [CONFIRM: date] | R-1 stays Red until an owner is named |
| Give a recovery date for MS-1 from the owning team | Aisha Okafor | [CONFIRM: date] | MS-1 is past its 2026-11-20 target with 2 stories open and no committed new date, so it stays Red |
| Supply dated evidence of MS-4 status (sprint ticket status from Jira) | Hannah Lindqvist | [CONFIRM: date] | MS-4 (target 2026-12-11) stays [CONFIRM: evidence] and cannot be rated |
| Ask to the RAID log (`tpm/risk-raid-and-mitigations`): record that R-2 worsened ("3 of 5 batches over 40 min", 2026-11-27) and review its mitigation (batch size 5k); also add objectives and owners for R-1, R-2, R-3 and I-1 | [CONFIRM: owner] | [CONFIRM: date] | R-2's rating stays Yellow while its owner and open mitigation are named, with the worsening unrecorded in the log |

Owners and needed-by dates not shown above: [CONFIRM].

## Handoff
To: tpm/risk-raid-and-mitigations for R-1, R-2 and the RAID updates; sdm/sprint-planning-and-capacity for MS-1 · Carries: MS-1, MS-2, MS-3, MS-4, DEP-1, R-1, R-2, R-3, I-1 · Open: [CONFIRM: evidence] for MS-4; [CONFIRM: owner] for DEP-1, R-1, I-1; [CONFIRM: objective] for R-1, R-2, R-3, I-1; [CONFIRM: owner] for the DEP-1 owner ask decision and the RAID-log ask; [CONFIRM: date] for every ask's needed-by date; whether the org wants an Overall status is not supplied

## Import target
Confluence — the program status page; the review itself runs from it.
