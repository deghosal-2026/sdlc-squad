# Fixture — sdm/standup-execution

Synthetic end to end. Sprint 14, DEP-1, R-1 and the PR split from
`docs/0.1.3-plans/14-canonical-story.md`; assignees, board states, blocker dates and team
norms are fixture-local (the canonical page has none).

## Input

> Order-Status squad, Sprint 14 (2026-12-07 to 2026-12-18), day 6: 2026-12-14.
> Team norms: timebox 15 minutes, board order; a round item over 2 minutes goes to the
> parking lot; escalate a blocker at 2 working days, to the program TPM (name not given).
> On-call this week: B. D was on PTO 2026-12-10 and 2026-12-11; back today.
>
> Board (in progress first):
> - US-1 Guest views order status via a link (est. 8d) — E — in progress on PR 2, the read path with its tests.
> - flaky-test fix (est. 2d) — C — in progress.
> - Carry-over story 1 (2d) — A — in progress.
> - Carry-over story 2 (2d) — D — in review; review approved 2026-12-11 by F.
>
> Yesterday's blocker log (2026-12-11):
> 1. US-1 needs the Checkout status events (DEP-1, owning team Checkout, blocks MS-2,
>    status in-conversation) — owner E — since 2026-12-09 — open.
> 2. Carry-over story 2 waits for review — owner F — since 2026-12-10 — open.
>
> Program RAID already holds R-1: Checkout slips MS-1.

## Expected artifact

# Standup — Order-Status squad, 2026-12-14

Timebox: 15 minutes · Order: board order · Escalation threshold: 2 working days

## Round
| Item | Assignee | Today | Blocker | Carry-risk |
|---|---|---|---|---|
| US-1 Guest views order status via a link | E | PR 2, the read path with its tests | DEP-1 status events from Checkout, since 2026-12-09 | yes: est. 8d; 5 working days left (2026-12-14 to 2026-12-18); blocked 3 working days |
| flaky-test fix | C | continue | — | none called |
| Carry-over story 1 | A | continue | — | none called |
| Carry-over story 2 | D | merge after the approved review | — | none called |

## Blocker log
| Blocker | Item | Owner | Since | Age (working days) | Next step | By | Escalate to | Status (open / closed / carried) |
|---|---|---|---|---|---|---|---|---|
| Checkout status events not available (DEP-1) | US-1 | E | 2026-12-09 | 3 | escalate DEP-1 to the program TPM | 2026-12-14 | [CONFIRM: TPM name] | carried |
| Review pending | Carry-over story 2 | F | 2026-12-10 | 1 (closed 2026-12-11) | — | — | — | closed |

## RAID candidates for TPM
- DEP-1 status events blocked 3 working days — US-1 — program-visible: DEP-1 blocks MS-2 and bears on existing R-1 (Checkout slips MS-1); TPM decides whether R-1 is updated. No new R-n minted here.

## Parking lot
- DEP-1 event schema with Checkout — E, [CONFIRM: Checkout contact] — [slot: CONFIRM]

## Import target
Confluence — the team's standup page.
Also: an escalated blocker is copied as a comment on its Jira ticket.

## Checks

- [ ] Timebox (15 minutes), board order and threshold (2 working days) from the input's norms, stated at the top
- [ ] One round row per in-flight item, with assignee; no yesterday recaps
- [ ] Every blocker row: blocker, item, owner, since, age, next step, by, status
- [ ] Sum: age 2026-12-09 to 2026-12-14 = 3 working days (12-10, 12-11, 12-14) ≥ 2, so escalated in the row
- [ ] Sum: closed row age 2026-12-10 to 2026-12-11 = 1 working day
- [ ] Sum: days remaining 2026-12-14 to 2026-12-18 = 5 working days vs US-1 est. 8d — carry-risk called
- [ ] Both rows from yesterday's log carried or closed; none dropped
- [ ] Escalation handed to TPM as a RAID candidate; R-1 referenced verbatim, no R-n minted
- [ ] Escalation target a person or `[CONFIRM: TPM name]`
- [ ] Deep dive parked with people and slot
- [ ] Import target block present, verbatim
- [ ] Every table has a header and alignment row, columns per the Output skeleton
- [ ] Only registered ID prefixes, hyphenated (US-1, DEP-1, MS-1, MS-2, R-1)
- [ ] No number, date or name absent from the input
- [ ] ISO dates only
