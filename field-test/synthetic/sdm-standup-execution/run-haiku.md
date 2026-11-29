# Standup — [CONFIRM: team], 2026-12-02

Kit 0.1.3 · Skill sdm/standup-execution · Schema none

Timebox: 15 minutes (team norm) · Order: board order, in-progress first · Escalation threshold: 3 working days, escalate to Priya Raman (team norm)

Age = working days after the "since" date up to and including 2026-12-02, skipping the company holidays 2026-11-26 and 2026-11-27. Sprint 48 ends Friday 2026-12-04, so 3 working days remain today (Wed, Thu, Fri).

## Round

Context: Aisha Okafor is on call this week; one overnight page was handled (about 1h). Hannah Lindqvist is out from 15:00 today. LDG-466 is Done, so it is not in the round; it is closed in the blocker log.

| Item | Assignee | Today | Blocker | Carry-risk |
|---|---|---|---|---|
| LDG-470 dunning schedule UI (est 5d) | Hannah Lindqvist | [CONFIRM: what moves today] | none on board | Yes. Hannah says "about halfway", so about 2.5d is left (5d × 1/2), against 3 working days less today's afternoon. Hannah: "I think it will slip." |
| LDG-471 SMS sandbox setup | Aisha Okafor | [CONFIRM: what moves today] | vendor sandbox credentials, since 2026-11-24, age 4, escalated (see blocker log) | Yes. Blocked 4 working days; the board has no vendor date. |
| LDG-472 backfill dry run | Mateus Carvalho | [CONFIRM: what moves today] | staging DB migration lock held by Platform team, since 2026-11-25, age 3, escalated (see blocker log) | Yes. The dry run cannot start until the lock is freed. |
| LDG-473 template copy | Tomasz Wieczorek | [CONFIRM: what moves today] | design copy from Grace Tan, since 2026-11-30, age 2 | [CONFIRM: estimate]. Proposed: flag at Thursday's standup if the design copy is still missing, since Thursday and Friday are the last two days. |
| LDG-474 (To Do) | Jun Park | [CONFIRM: what moves today] | none on board | Yes. Not started, est 2d. The latest full-day start that still finishes by Friday is Thursday 2026-12-03. |
| LDG-475 autosave tests (In Review) | Esi Mensah | [CONFIRM: what moves today] | none on board | No flag. In Review with no blocker on the board. |

## Blocker log

| Blocker | Item | Owner | Since | Age (working days) | Next step | By | Escalate to | Status (open / closed / carried) |
|---|---|---|---|---|---|---|---|---|
| vendor sandbox credentials | LDG-471 | Aisha Okafor | 2026-11-24 | 4 | Proposed: Priya Raman takes the vendor escalation for the sandbox credentials; Aisha keeps the vendor thread. Reason: the item is age 4 and Aisha is on call. | [CONFIRM: by when] | Priya Raman | open, carried from Y1 |
| staging DB migration lock | LDG-472 | [CONFIRM: blocker owner] (board names "Platform team") | 2026-11-25 | 3 | Proposed: Priya Raman gets a committed date for the lock from Platform, with Mateus Carvalho as the contact for the dry run. Reason: Mateus asked in #platform on 2026-12-01 with no date returned. | [CONFIRM: by when] | Priya Raman | open, carried from Y2 |
| design copy from Grace Tan | LDG-473 | Tomasz Wieczorek | 2026-11-30 | 2 | Proposed: Tomasz Wieczorek asks Grace Tan for a due time. Reason: Tomasz pinged Grace on 2026-12-01. | [CONFIRM: by when] | — (below threshold) | open, carried from Y3 |
| flaky CI runner | LDG-468 | [CONFIRM: owner] | [CONFIRM: since] | [CONFIRM: since] | [CONFIRM: next step] (no next step was assigned on 2026-12-01) | [CONFIRM: by when] | [CONFIRM: escalation target] | carried from Y5; LDG-468 is not on today's board: [CONFIRM: status] |
| QA sign-off | LDG-466 | Esi Mensah | [CONFIRM: since] | — | — | — | — | closed: the board shows LDG-466 Done with no blocker |

Note: in chat, Tomasz Wieczorek reports that Oskar Lindgren from Platform said he would free the staging lock by Friday 2026-12-04. This is not on the board and is unverified. It does not change the LDG-472 owner or the escalation: [CONFIRM: committed date] from Platform.

Escalated at age 3 or more (threshold 3 working days, to Priya Raman): LDG-471 and LDG-472.

## RAID candidates for TPM

- staging DB migration lock held by Platform team (LDG-472, age 3, escalated) — crosses into the Platform team, blocks the backfill dry run before sprint end on 2026-12-04, and has no committed date on the board.
- vendor sandbox credentials (LDG-471, age 4, escalated) — external vendor dependency that blocks SMS sandbox setup, with no vendor date on the board.

No R-n is minted here.

## Parking lot

- Lock design walkthrough, requested as 20 minutes by Mateus Carvalho — people: Mateus Carvalho, [CONFIRM: attendees] — when: [CONFIRM: when]. Parked because it exceeds the 2-minute rule.

## Handoff

To: tpm/risk-raid-and-mitigations for the two escalations as RAID candidates; the TPM mints the R-n · Carries: LDG-466, LDG-468, LDG-470, LDG-471, LDG-472, LDG-473, LDG-474, LDG-475 (keys as given; the input carries no R-n, DEP-n or MS-n) · Open: [CONFIRM: blocker owner] (LDG-472); [CONFIRM: committed date] (LDG-472); [CONFIRM: by when] (LDG-471, LDG-472, LDG-473, LDG-468); [CONFIRM: owner], [CONFIRM: since], [CONFIRM: next step], [CONFIRM: escalation target], [CONFIRM: status] (LDG-468); [CONFIRM: what moves today] (every round row); [CONFIRM: estimate] (LDG-473); [CONFIRM: dry-run duration] (LDG-472); [CONFIRM: return time] (Hannah Lindqvist after 15:00 today); [CONFIRM: attendees] and [CONFIRM: when] (parking lot); [CONFIRM: team] (title).

## Import target
Confluence — the team's standup page.
Also: an escalated blocker is copied as a comment on its Jira ticket.
