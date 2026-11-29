# Standup — Order-Status squad, 2026-12-14
Kit 0.1.3 · Skill sdm/standup-execution · Schema none

Timebox: 15 minutes · Order: board order · Escalation threshold: 2 working days (escalate to Sam Ortiz, TPM, program owner) · Round items over 2 minutes go to the parking lot.

Sprint 14, 2026-12-07 to 2026-12-18, day 6. On-call this week: B (week 2).

## Round
| Item | Assignee | Today | Blocker | Carry-risk |
|---|---|---|---|---|
| ORD-110 (US-1) | A | [CONFIRM: what moves today] | DEP-2 email template slot (Notifications), open since 2026-12-09; age 3 working days, escalated (see blocker log) | Yes: US-1 (est. 8d) cannot finish while DEP-2 has no ready date; DEP-2 is needed by 2026-12-14 and blocks MS-3 |
| ORD-101 | C | [CONFIRM: what moves today] (in review) | none on board | [CONFIRM: review age] |
| ORD-111 | D | [CONFIRM: what moves today] | none on board | [CONFIRM: carry-risk] |

ORD-102 (E) is done (2026-12-11) and is not in-flight; its closed blocker is in the log below.

## Blocker log
| Blocker | Item | Owner | Since | Age (working days) | Next step | By | Escalate to | Status (open / closed / carried) |
|---|---|---|---|---|---|---|---|---|
| DEP-2 email template slot not booked; Notifications has given no ready date | ORD-110 (US-1) | [CONFIRM: blocker owner] (board names Lee Park, Notifications; Lee Park is also the R-2 mitigation owner) | 2026-12-09 | 3 (weekends excluded; age ≥ 2, so escalated) | Escalate to Sam Ortiz to obtain a Notifications ready date for the template slot | [CONFIRM: by when] | Sam Ortiz (TPM, program owner) | open, escalated |
| Review wait | ORD-102 (E) | [CONFIRM: blocker owner] | 2026-12-10 | 1 (closed 2026-12-11 by F, per board) | none; closed | 2026-12-11 | none | closed |

Yesterday's blocker log was not supplied; ages are computed from the board's "since" dates.

## RAID candidates for TPM
- DEP-2 email template slot (ORD-110, US-1) — age 3 working days, past the 2-day threshold, blocks MS-3 — already held as R-2 (DEP-2 not started, mitigation owner Lee Park). No new R-n minted; TPM to update R-2 against this escalation.

## Parking lot
- [CONFIRM: no parking-lot topics given in the input] — [people] — [slot: CONFIRM]

## Handoff
To: tpm/risk-raid-and-mitigations for the R-2 escalation (the TPM mints any new R-n) · Carries: US-1, MS-3, DEP-2, R-2 · Open: [CONFIRM: blocker owner] for DEP-2 (ORD-110) · [CONFIRM: by when] for the DEP-2 escalation · [CONFIRM: what moves today] for ORD-110, ORD-101, ORD-111 · [CONFIRM: review age] for ORD-101 · [CONFIRM: carry-risk] for ORD-111 · [CONFIRM: blocker owner] for ORD-102 (closed) · [CONFIRM: no parking-lot topics given in the input]

## Import target
Confluence — the team's standup page.
Also: an escalated blocker is copied as a comment on its Jira ticket.
