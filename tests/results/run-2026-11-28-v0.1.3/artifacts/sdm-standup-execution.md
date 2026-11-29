Before you paste more: please take out customer names, emails, account IDs and hostnames first. Teammates who own work keep their names. Customers and reporters become P-1 … P-n.

Three inputs were missing, so I drafted with `[CONFIRM]` in their place:

1. Yesterday's blocker log (2026-12-11). Without it I could only carry the blocker rows that show on today's board.
2. Each person's "today". The board shows state, not plans, so the Today cells are `[CONFIRM]` until the round fills them.
3. The sprint commitment and the estimates for ORD-101 and ORD-111. Without them, those carry-risks are flagged as "watch", not called.

I counted ages in working days on a Monday–Friday calendar with no holidays: `[CONFIRM: team working calendar]`.

# Standup — Order-Status squad, 2026-12-14

Timebox: 15 minutes · Order: board order (in progress, then in review) · Escalation threshold: 2 working days, to Sam Ortiz · Parking-lot rule: a round item over 2 minutes is parked

Sprint 14, 2026-12-07 to 2026-12-18, day 6. Working days left including today: 5 (2026-12-14, 15, 16, 17, 18).
Interrupts today: B is on call for week 2 (2026-12-14 to 2026-12-18). D was on PTO on 2026-12-10 and 2026-12-11 and is back today.

## Round
| Item | Assignee | Today | Blocker | Carry-risk |
|---|---|---|---|---|
| ORD-110 (US-1) | A | [CONFIRM: what A moves today while DEP-2 is blocked] | DEP-2 email template slot (Notifications, Lee Park), open since 2026-12-09, 3 working days | High. US-1 is estimated at 8d and 5 working days remain. It has been blocked for 3 of the last 4 working days. DEP-2 was needed by 2026-12-14 (today) and Notifications has given no ready date. Days already done on US-1: [CONFIRM: start date / remaining estimate] |
| ORD-111 | D | [CONFIRM: what D moves today] | none on the board | Watch. D lost 2 working days to PTO (2026-12-10, 2026-12-11). Estimate and remaining work: [CONFIRM: estimate] |
| ORD-101 | C | [CONFIRM: reviewer and review status] | none on the board | Watch. In review. Review start date and reviewer: [CONFIRM]. ORD-102 waited 1 working day for review this sprint (see the blocker log) |

ORD-102 (E) was done on 2026-12-11, so it is not in the round. B has no in-flight item on the board while on call.

## Blocker log
| Blocker | Item | Owner | Since | Age (working days) | Next step | By | Escalate to | Status (open / closed / carried) |
|---|---|---|---|---|---|---|---|---|
| DEP-2 email template slot not booked (Notifications); blocks MS-3 | ORD-110 (US-1) | Lee Park | 2026-12-09 | 3 (2026-12-10, 2026-12-11, 2026-12-14) | Lee Park gives a ready date for the template slot | [CONFIRM: date] | Sam Ortiz. Escalate today, 2026-12-14. The 2-day threshold was reached on 2026-12-11 | carried (open) |
| Waiting on review | ORD-102 | F | 2026-12-10 | 1 at close (2026-12-11) | none. F closed it on 2026-12-11 | 2026-12-11 | not needed (under threshold) | closed |

Rows from yesterday's log that are not on the board: `[CONFIRM: yesterday's blocker log — every row must be shown as closed or carried]`.

## RAID candidates for TPM
- DEP-2 email template slot: ORD-110 (US-1), age 3 working days, past the threshold. It is program-visible because DEP-2 blocks MS-3, its need-by date of 2026-12-14 is today, and Notifications has given no ready date. This is not a new risk. It updates the existing R-2 (DEP-2 not started, mitigation owner Lee Park), whose signal ("template slot not booked by 2026-12-09") has fired. For Sam Ortiz to update R-2 in `tpm/risk-raid-and-mitigations`. No new R-n is minted here.

## Parking lot
- What happens to US-1 / ORD-110 if DEP-2 slips past the sprint (carry-over versus a scope cut). This is input for `sdm/scope-cut-and-tradeoffs` and is not decided in the round. People: A, Sam Ortiz, [CONFIRM: PMT owner]. Slot: [CONFIRM]

## Import target
Confluence — the team's standup page.
Also: an escalated blocker is copied as a comment on its Jira ticket (ORD-110).

---

Read-back:
- The only blocker past the 2-day threshold is DEP-2, and its row names the escalation.
- The two blocker rows on the board are carried or closed. The rest of yesterday's log still needs your paste.
- No R-n was minted. R-2 is referenced as given.
- I recorded no recaps of yesterday's work.

The US-1 carry-risk is a flag for the next `sprint-planning-and-capacity` run and for `sprint-retro`. Whether to carry or cut it is your call.
