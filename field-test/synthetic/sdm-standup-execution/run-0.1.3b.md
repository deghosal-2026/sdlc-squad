# Standup — [CONFIRM: team name], 2026-12-02

Kit 0.1.3 · Skill sdm/standup-execution · Schema none

Timebox: 15 minutes · Order: board order, in-progress first · Escalation threshold: 3 working days, escalate to Priya Raman · Parking lot rule: anything over 2 minutes
Age convention: working days elapsed after the "since" date, up to and including today. Company holidays 2026-11-26 and 2026-11-27 are excluded. Sprint 48 ends 2026-12-04 (2 working days after today). Today: Aisha Okafor is on call (week of 2026-11-30); Hannah Lindqvist is out from 15:00.

## Round
| Item | Assignee | Today | Blocker | Carry-risk |
|---|---|---|---|---|
| LDG-470 dunning schedule UI | Hannah Lindqvist | [CONFIRM: today's work]. Out from 15:00. | none stated | Yes, flagged by the assignee ("I think it will slip"). Est 5d, "about halfway" per board, so about 2.5d left against 3 working days (2026-12-02 to 2026-12-04) minus the part of today after 15:00. |
| LDG-471 SMS sandbox setup | Aisha Okafor | [CONFIRM: today's work]. On call; one overnight page, handled, about 1h. | Vendor sandbox credentials, since 2026-11-24 (see blocker log) | Yes, blocked 4 working days with 3 working days left in the sprint, plus on-call load. [CONFIRM: estimate] |
| LDG-472 backfill dry run | Mateus Carvalho | [CONFIRM: today's work] | Staging DB migration lock held by Platform, since 2026-11-25 (see blocker log) | Yes. Tomasz relays that the lock may be freed "by Friday" (2026-12-04, the last sprint day); that is second-hand and not confirmed by Platform. [CONFIRM: estimate] |
| LDG-473 template copy | Tomasz Wieczorek | [CONFIRM: today's work] | Design copy from Grace Tan, since 2026-11-30 (see blocker log) | Trending; [CONFIRM: estimate] needed to size it. |
| LDG-475 autosave tests | Esi Mensah | [CONFIRM: today's work]. In Review. | none stated | none stated |
| LDG-474 | Jun Park | [CONFIRM: today's work]. To Do, not started. | none stated | Yes, not started: est 2d against 3 working days left (2026-12-02 to 2026-12-04). [CONFIRM: Jun's availability] |

## Blocker log
| Blocker | Item | Owner | Since | Age (working days) | Next step | By | Escalate to | Status (open / closed / carried) |
|---|---|---|---|---|---|---|---|---|
| Vendor sandbox credentials | LDG-471 | Aisha Okafor | 2026-11-24 | 4 (11-25, 11-30, 12-01, 12-02) | Aisha keeps chasing the vendor rep; Priya Raman is asked to unblock | [CONFIRM: by] | Priya Raman (age 4 is at or above the threshold of 3) | carried |
| Staging DB migration lock held by Platform | LDG-472 | Platform team per board; [CONFIRM: blocker owner, a named person] | 2026-11-25 | 3 (11-30, 12-01, 12-02) | Mateus follows up on his #platform ask; Priya Raman is asked to get the lock released | see LDG-471 row | Priya Raman (age 3 is at the threshold of 3) | carried |
| Design copy from Grace Tan | LDG-473 | Tomasz Wieczorek | 2026-11-30 | 2 (12-01, 12-02) | Proposed: Tomasz follows up with Grace Tan again, since yesterday's ping has not produced the copy | see LDG-471 row | none yet; reaches age 3 on 2026-12-03 if still open | carried |
| Flaky CI runner; no one assigned the next step | LDG-468 (not on today's board) | [CONFIRM: blocker owner] | [CONFIRM: date] | [CONFIRM: age; since date not supplied] | [CONFIRM: next step and who owns it] | [CONFIRM: by] | Priya Raman if age is 3 or more once the since date is known | carried |
| Waiting on QA sign-off | LDG-466 | Esi Mensah | not supplied | not applicable | none; the board shows LDG-466 Done. [CONFIRM: QA sign-off was received] | not applicable | not applicable | closed |

## RAID candidates for TPM
- Vendor sandbox credentials (blocker) — LDG-471 — external vendor dependency open 4 working days, with 3 working days left in Sprint 48. TPM to judge whether it is program-visible.
- Staging DB migration lock held by Platform (blocker) — LDG-472 — cross-team dependency on the Platform team, open 3 working days, with the only release estimate (Friday 2026-12-04) unconfirmed. TPM to judge whether it is program-visible.

## Parking lot
- Walk-through of the staging lock design (Mateus asked for 20 minutes; the team norm is 2 minutes in the round) — Mateus Carvalho, [CONFIRM: other attendees] — [CONFIRM: when]
- Hannah's LDG-470 slip: whether to re-plan is a `sprint-planning-and-capacity` / `scope-cut-and-tradeoffs` decision, not made in the round — Hannah Lindqvist, [CONFIRM: other attendees] — [CONFIRM: when]

## Handoff
To: tpm/risk-raid-and-mitigations for the two escalations as RAID candidates (the TPM mints the R-n); sdm/sprint-retro and the next sdm/sprint-planning-and-capacity run for the carry-risks · Carries: LDG-466, LDG-468, LDG-470, LDG-471, LDG-472, LDG-473, LDG-474, LDG-475 · Open: [CONFIRM: team name]; [CONFIRM: today's work] for LDG-470, LDG-471, LDG-472, LDG-473, LDG-475, LDG-474; [CONFIRM: estimate] for LDG-471, LDG-472, LDG-473; [CONFIRM: Jun's availability]; [CONFIRM: by] dates for the blocker next steps; [CONFIRM: blocker owner] for the LDG-472 Platform blocker (a named person) and for LDG-468; [CONFIRM: date], age, and next step for LDG-468; [CONFIRM: QA sign-off was received] for LDG-466; [CONFIRM: other attendees] and [CONFIRM: when] for both parking-lot rows

## Import target
Confluence — the team's standup page.
Also: an escalated blocker is copied as a comment on its Jira ticket.
