# Standup — [CONFIRM: team name], 2026-12-02

Kit 0.1.3 · Skill sdm/standup-execution · Schema none

Timebox: 15 minutes (team norm; anything over 2 minutes goes to the parking lot) · Order: board order, in-progress first · Escalation threshold: 3 working days, escalate to Priya Raman (team norm). Ages count working days since the blocker opened, excluding the 2026-11-26 and 2026-11-27 company holidays.

## Round
| Item | Assignee | Today | Blocker | Carry-risk |
|---|---|---|---|---|
| LDG-470 dunning schedule UI | Hannah Lindqvist | [CONFIRM: today's plan]. Hannah is out from 15:00. | None on the board | Yes. Board: est 5d, "about halfway", so about 2.5d of the estimate is left. Days left in the sprint: today (out from 15:00), 2026-12-03, 2026-12-04. Hannah: "I think it will slip, but let's see." Feeds `sdm/sprint-retro` and the next sprint plan. |
| LDG-471 SMS sandbox setup | Aisha Okafor | [CONFIRM: today's plan]. Aisha is on call this week (from 2026-11-30); one page overnight, handled, about 1h. | Vendor sandbox credentials, since 2026-11-24, age 4 | Yes. Blocked 4 working days; 2 working days remain after today. Estimate not supplied: [CONFIRM: estimate]. |
| LDG-472 backfill dry run | Mateus Carvalho | [CONFIRM: today's plan] | Staging DB migration lock held by Platform, since 2026-11-25, age 3 | Yes. Blocked 3 working days. The only release date mentioned is a second-hand remark (see Blocker log), not a confirmed date. Estimate not supplied: [CONFIRM: estimate]. |
| LDG-473 template copy | Tomasz Wieczorek | [CONFIRM: today's plan] | Waiting on design copy from Grace Tan, since 2026-11-30, age 2 | Not stated on the board. Estimate not supplied: [CONFIRM: estimate]. Reaches the 3-day threshold on 2026-12-03 if still open. |
| LDG-475 autosave tests | Esi Mensah | [CONFIRM: today's plan] | None on the board | None stated on the board (In Review). |
| LDG-474 | Jun Park | [CONFIRM: today's plan] | None on the board | Yes, to watch. To Do, est 2d, not started, with 3 working days left in the sprint including today (2026-12-02, 2026-12-03, 2026-12-04). Jun's available days are not supplied: [CONFIRM: Jun Park's capacity this week]. |
| LDG-466 | Esi Mensah | None; Done on the board | None on the board | None |

## Blocker log
| Blocker | Item | Owner | Since | Age (working days) | Next step | By | Escalate to | Status (open / closed / carried) |
|---|---|---|---|---|---|---|---|---|
| Vendor sandbox credentials | LDG-471 | Aisha Okafor | 2026-11-24 | 4 | Aisha Okafor continues chasing the vendor rep for the credentials | [CONFIRM: by] | Priya Raman (age 4 is at or past the 3-day threshold); by [CONFIRM: by] | carried |
| Staging DB migration lock held by Platform | LDG-472 | [CONFIRM: blocker owner] (board names "Platform team", not a person) | 2026-11-25 | 3 | Mateus Carvalho's ask in #platform stands; Priya Raman to be asked to raise the lock with Platform | [CONFIRM: by] | Priya Raman (age 3 is at the 3-day threshold); by [CONFIRM: by] | carried |
| Design copy from Grace Tan | LDG-473 | Tomasz Wieczorek | 2026-11-30 | 2 | Tomasz Wieczorek follows up with Grace Tan for the copy | [CONFIRM: by] | Priya Raman if still open on 2026-12-03 (age 3) | carried |
| Waiting on QA sign-off | LDG-466 | Esi Mensah | [CONFIRM: since] | [CONFIRM: age] | None needed: the board shows LDG-466 as Done with no blocker. [CONFIRM: QA sign-off received] | n/a | n/a | closed (per the board) |
| Flaky CI runner | LDG-468 | [CONFIRM: blocker owner] (yesterday's log: no one assigned) | [CONFIRM: since] | [CONFIRM: age; needs the since date] | [CONFIRM: next step and who owns it] | [CONFIRM: by] | [CONFIRM: escalation; depends on age] | carried |

Notes on the log:

- LDG-468 is not on today's board and yesterday's log gives no owner, date or next step, so none is filled here. A blocker without a next step is a complaint, not a row; this one stays carried until someone is named.
- Tomasz reports that Oskar Lindgren from Platform "told me he'd free the lock by Friday". This is second-hand, from someone outside the team, and was not verified here. It is not used as a by-date or as a next step. Friday is 2026-12-04, the last day of the sprint.
- LDG-471 and LDG-472 are at or past the threshold and are escalated in their rows. LDG-473 is not yet.

## RAID candidates for TPM
- Vendor sandbox credentials (blocked since 2026-11-24, age 4) — LDG-471 — depends on an external vendor; whether other work or a program milestone depends on the SMS sandbox is not supplied: [CONFIRM: program impact]
- Staging DB migration lock held by Platform (blocked since 2026-11-25, age 3) — LDG-472 — depends on another team (Platform); the backfill dry run cannot proceed until the lock is released; whether this matches an existing dependency: [CONFIRM: DEP-n from the program roadmap]

## Parking lot
- Walk-through of the lock design (Mateus asked for 20 minutes "to walk everybody through the lock design"; over the 2-minute norm) — Mateus Carvalho plus [CONFIRM: attendees] — [CONFIRM: when]

## Handoff
To: tpm/risk-raid-and-mitigations for the two escalations as RAID candidates (the TPM mints the R-n); carry-risks LDG-470, LDG-471, LDG-472 and LDG-474 to `sdm/sprint-retro` and the next `sdm/sprint-planning-and-capacity` run · Carries: LDG-466, LDG-468, LDG-470, LDG-471, LDG-472, LDG-473, LDG-474, LDG-475 · Open: [CONFIRM: blocker owner] for LDG-472 and LDG-468 (blocking); LDG-468 [CONFIRM: since], [CONFIRM: age], [CONFIRM: next step and who owns it], [CONFIRM: escalation]; [CONFIRM: by] on every blocker row that has one; [CONFIRM: team name]; [CONFIRM: today's plan] for every round row; [CONFIRM: estimate] for LDG-471, LDG-472, LDG-473; [CONFIRM: Jun Park's capacity this week]; LDG-466 [CONFIRM: since], [CONFIRM: age], [CONFIRM: QA sign-off received]; [CONFIRM: program impact] for LDG-471; [CONFIRM: DEP-n from the program roadmap] for LDG-472; parking lot [CONFIRM: attendees] and [CONFIRM: when]

## Import target
Confluence — the team's standup page.
Also: an escalated blocker is copied as a comment on its Jira ticket.
