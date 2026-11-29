# Program status — Meridian Outfitters order-status self-service, 2026-12-18

Kit 0.1.3 · Skill tpm/program-status-review · Schema program-status@0.1.3

Review date 2026-12-18 · Period 2026-12-04 to 2026-12-18 · Cadence [CONFIRM: cadence] · [CONFIRM: evidence] rows: 1

## Items
| Item (MS-n / epic / DEP-n / R-n / I-n) | Objective | Owner | Status | Evidence (source) | Δ since last |
|---|---|---|---|---|---|
| MS-1 Checkout emits order-status events | G-1 | Dana Ruiz | Green | MS-1 done 2026-12-04, ORD-90 [this-period input]; target was 2026-12-04 | no change |
| MS-2 guest email carries a status link | G-1 | [CONFIRM: owner] | [CONFIRM: evidence] | Roadmap 2026-12-01 gives no date from Notifications; no status evidence supplied [CONFIRM: MS-2 date] | new since last review |
| MS-3 launch (target 2026-12-18) | G-1 | [CONFIRM: owner] (Order-Status squad is a team, not an owner) | Red | Blocked by DEP-2, which is past its needed-by date of 2026-12-14 and was not started as of 2026-12-16 [note from Lee Park]; no other path in the input [roadmap 2026-12-01] | new since last review |
| DEP-2 email template slot (Notifications) | G-1 | Lee Park | Red | Needed by 2026-12-14; not started as of 2026-12-16 [note from Lee Park]; past needed-by and not delivered | moved: Yellow → Red |
| R-1 Checkout slips MS-1 | G-1 | Dana Ruiz (mitigation owner) | closed | MS-1 done 2026-12-04 (ORD-90), so R-1 is closed [this-period input] | moved: Yellow → closed |
| R-2 DEP-2 not started | G-1 | Lee Park (mitigation owner) | Yellow | Mitigation owner named [RAID 2026-12-01; this-period input]. Mitigation not reported closed; DEP-2 still not started as of 2026-12-16. The risk's trigger has occurred. Per the rules it stays Yellow, and the RAID entry is an ask (ask 3), not a re-rating | new since last review |

## Asks
| Ask | Owner | Needed by | Cost of not deciding |
|---|---|---|---|
| Decide the MS-3 path with DEP-2 not started: a dated DEP-2 commitment from Notifications, or a changed MS-3 date | Sam Ortiz (TPM, program owner) | 2026-12-18 (MS-3 target) | MS-3 misses its 2026-12-18 target; the input gives no launch path before the change freeze from 2026-12-21 [CONFIRM: post-freeze launch path] |
| Lee Park to commit dated DEP-2 and MS-2 dates | Lee Park (Notifications) | [CONFIRM: date] | DEP-2 stays Red and MS-2 stays undated, so neither can be rated |
| Update R-2 in the RAID log: its trigger has occurred (DEP-2 not started past 2026-12-14) | Sam Ortiz (TPM, program owner) | [CONFIRM: date] | The RAID log keeps R-2 at Yellow while the dependency it tracks is Red |

## Handoff
To: sdm/sprint-planning-and-capacity (DEP-2 needs Notifications capacity) · Carries: MS-1, MS-2, MS-3, DEP-2, R-1, R-2 · Open: [CONFIRM: owner] MS-3; [CONFIRM: post-freeze launch path]; [CONFIRM: evidence] MS-2 status; [CONFIRM: owner] MS-2; [CONFIRM: MS-2 date]; [CONFIRM: date] for asks 2 and 3; [CONFIRM: target] for G-1; [CONFIRM: cadence]

## Import target
Confluence — the program status page; the review itself runs from it.
