# Fixture — sdm/standup-execution

Synthetic end to end. Facts from `docs/0.1.3-plans/14-canonical-story.md` (Sprint 14, the
Squad evidence standup board and team norms, DEP-2, R-2 and the People table).

## Input

> Order-Status squad, Sprint 14 (2026-12-07 to 2026-12-18), day 6: 2026-12-14.
> Team norms: a 15-minute timebox, board order; a round item over 2 minutes goes to the
> parking lot; escalation at 2 working days, to Sam Ortiz (TPM, program owner).
> On-call: B in week 2. D was on PTO 2026-12-10 and 2026-12-11.
>
> Board, 2026-12-14:
>
> | Item | Assignee | State | Blocker |
> |---|---|---|---|
> | ORD-110 (US-1) | A | in progress | DEP-2 email template slot (Notifications, Lee Park), open since 2026-12-09, escalate to Sam Ortiz |
> | ORD-101 | C | in review | — |
> | ORD-102 | E | done 2026-12-11 | was waiting on review since 2026-12-10; closed 2026-12-11 by F |
> | ORD-111 | D | in progress | — |
>
> US-1 Guest views order status via a link (est. 8d).
> DEP-2: email template slot, owning team Notifications, blocks MS-3, status not-started;
> needed by 2026-12-14; Notifications has given no ready date.
> Program RAID already holds R-2 (DEP-2 not started), mitigation owner Lee Park; signal:
> template slot not booked by 2026-12-09.

## Expected artifact

# Standup — Order-Status squad, 2026-12-14

Kit 0.1.3 · Skill sdm/standup-execution · Schema none

Timebox: 15 minutes · Order: board order, in-progress first · Escalation threshold: 2 working days

## Round
| Item | Assignee | Today | Blocker | Carry-risk |
|---|---|---|---|---|
| ORD-110 (US-1) Guest views order status via a link | A | continue where DEP-2 does not block | DEP-2 email template slot (Notifications, Lee Park), since 2026-12-09 | yes: est. 8d; 5 working days left (2026-12-14 to 2026-12-18); blocked 3 working days |
| ORD-111 | D | continue | — | none called |
| ORD-101 | C | move through review | — | none called |

ORD-102 is done (2026-12-11), so it has no round row; its review blocker is closed below.

## Blocker log
| Blocker | Item | Owner | Since | Age (working days) | Next step | By | Escalate to | Status (open / closed / carried) |
|---|---|---|---|---|---|---|---|---|
| DEP-2 email template slot not available (Notifications, Lee Park) | ORD-110 (US-1) | [CONFIRM: blocker owner] | 2026-12-09 | 3 | escalate DEP-2 to Sam Ortiz | 2026-12-14 | Sam Ortiz | carried |
| Waiting on review | ORD-102 | F | 2026-12-10 | 1 (closed 2026-12-11 by F) | — | — | — | closed |

## RAID candidates for TPM
- DEP-2 email template slot blocked 3 working days — ORD-110 (US-1) — program-visible: DEP-2 blocks MS-3, is needed by 2026-12-14 (today) and Notifications has given no ready date; it bears on existing R-2 (DEP-2 not started), whose signal date 2026-12-09 is the day the blocker opened. Sam Ortiz decides whether R-2 is updated. No new R-n minted here.

## Parking lot
- DEP-2 template slot with Notifications — [CONFIRM: blocker owner], Lee Park, Sam Ortiz — [CONFIRM: slot]

## Handoff
To: tpm/risk-raid-and-mitigations for the escalations as RAID candidates; the TPM mints the R-n · Carries: ORD-101, ORD-111, DEP-2, MS-3, R-2 (referenced) · Open: [CONFIRM: blocker owner] · [CONFIRM: slot]

## Import target
Confluence — the team's standup page.
Also: an escalated blocker is copied as a comment on its Jira ticket.

## Checks

- [ ] Second line is the stamp: `Kit 0.1.3 · Skill sdm/standup-execution · Schema none`
- [ ] Timebox (15 minutes), board order and threshold (2 working days) from the input's norms, stated at the top
- [ ] One round row per in-flight item, with assignee, in-progress first (ORD-110, ORD-111, then ORD-101 in review); ORD-102 done, so no round row; no yesterday recaps
- [ ] Every blocker row: blocker, item, owner, since, age, next step, by, status; an owner not on the board is `[CONFIRM]` (DEP-2 row: the board names an assignee and an escalation, not a blocker owner)
- [ ] Blocker is DEP-2 (Notifications, Lee Park), not DEP-1
- [ ] Sum: age 2026-12-09 (Wed) to 2026-12-14 (Mon) = 3 working days (12-10, 12-11, 12-14) ≥ 2, so escalated in the row
- [ ] Sum: closed row age 2026-12-10 (Thu) to 2026-12-11 (Fri) = 1 working day
- [ ] Sum: days remaining 2026-12-14 to 2026-12-18 = 5 working days vs US-1 est. 8d — carry-risk called
- [ ] Both blocker rows on the board carried or closed; none dropped
- [ ] Escalation handed to TPM as a RAID candidate; R-2 referenced verbatim, no R-n minted
- [ ] Escalation target a person from the input (Sam Ortiz)
- [ ] Deep dive parked with people and slot
- [ ] Import target block present, verbatim
- [ ] `## Handoff` sits immediately before the Import target: To names the next skill, Carries lists IDs from the artifact verbatim, Open lists every distinct `[CONFIRM]` item in the artifact verbatim, once each
- [ ] Every table has a header and alignment row, columns per the Output skeleton
- [ ] Only registered ID prefixes, hyphenated (US-1, DEP-2, MS-3, R-2; ORD- keys from the board)
- [ ] No number, date or name absent from the input
- [ ] ISO dates only
- [ ] Paste-clean: no HTML, no emoji
