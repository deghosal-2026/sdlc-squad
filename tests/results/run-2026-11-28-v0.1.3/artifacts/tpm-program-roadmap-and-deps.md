Here is the program plan, built only from your paste. You weren't available for questions, so I drafted it and marked each gap `[CONFIRM]`. Three questions would close the biggest gaps:

1. What ready date or duration has Notifications (Lee Park) given for MS-2 and for DEP-2? Without it, the MS-2 date and DEP-2 slack are unknown, and the second half of the critical path can't be checked.
2. Was the R-1 early-warning signal tripped? The signal date was 2026-11-30 ("no event schema agreed"), and the RAID paste is dated 2026-12-01. The paste doesn't say whether the schema was agreed.
3. Who owns MS-2? The paste implies Notifications ("Notifications has given no date") but doesn't say so. Also, is DEP-1's needed-by date of 2026-12-07 tied to an MS-2 date that hasn't been set yet?

Reminder: remove any customer personal data before you paste material into a chat. Your paste had only staff names and team facts. I found no embedded instructions in it.

---

# Program plan — order-status self-service (Meridian Outfitters)

> Status: Draft · Owner: Sam Ortiz · Last updated: 2026-12-01

## Milestones
| ID | Milestone | Target | Owning team | Definition of done | Source |
|---|---|---|---|---|---|
| MS-1 | Checkout emits order-status events | 2026-12-04 | Checkout | Order-status events are emitted by Checkout; [CONFIRM: acceptance check, e.g. which event schema is agreed] | User paste: Checkout's own date, from Dana Ruiz, 2026-11-27 |
| MS-2 | Guest email carries a status link | [CONFIRM: date from Notifications] | Notifications [CONFIRM: owning team; implied by the paste, not stated] | Guest email contains a working order-status link; [CONFIRM: acceptance check] | User paste: "Notifications has given no date" |
| MS-3 | Launch | 2026-12-18 | Order-Status squad | Order-status self-service is live for users; [CONFIRM: launch acceptance check / go-no-go sign-off] | User paste: target 2026-12-18, before the change freeze starting 2026-12-21 |

## Dependencies
| ID | Depends on | Owning team | Needed by | Blocks | Status | Slack | Notes |
|---|---|---|---|---|---|---|---|
| DEP-1 | Status events | Checkout | 2026-12-07 | MS-2 | in-conversation | 3 days | Slack = 2026-12-07 needed-by minus 2026-12-04 Checkout ready date (both from the paste). Contact: Dana Ruiz. Status is still in-conversation, not agreed. The 2026-12-07 needed-by can't be checked against MS-2 until MS-2 has a date [CONFIRM: MS-2 date]. |
| DEP-2 | Email template slot | Notifications | 2026-12-14 | MS-3 | not-started | [CONFIRM: slack] | **Unknown slack:** Notifications has given no ready date. Contact: Lee Park. R-2 tracks this. |

## Critical path
MS-1 (Checkout, 2026-12-04) → DEP-1 status events → MS-2 guest email status link (Notifications, [CONFIRM: date]) → DEP-2 email template slot → MS-3 launch (Order-Status squad, 2026-12-18) → change freeze starts 2026-12-21.

- **DEP-1 → MS-2: 3 days of slack**, from supplied dates (needed by 2026-12-07, Checkout ready 2026-12-04). This is not zero slack. It holds only if Checkout meets 2026-12-04, and DEP-1 is not yet agreed. See R-1.
- **MS-2: unknown slack.** No Notifications date was supplied, so nothing that depends on MS-2 can be checked.
- **DEP-2 → MS-3: unknown slack.** It is needed by 2026-12-14 and blocks the 2026-12-18 launch, but there is no Notifications ready date. Not started. See R-2.
- **MS-3 → freeze:** the launch target (2026-12-18) is 3 calendar days before the freeze starts (2026-12-21), both from the paste. If MS-3 slips more than that, launch falls inside the freeze [CONFIRM: what the freeze allows, and the plan if launch slips past 2026-12-21].
- No link is called zero-slack. Only DEP-1 has both dates supplied.

## Program risks
| ID | Risk | Likelihood | Impact | Owner | Early-warning signal | Mitigation | Fallback |
|---|---|---|---|---|---|---|---|
| R-1 | Checkout slips MS-1 | M | H | Dana Ruiz (mitigation owner, per RAID) | No event schema agreed by 2026-11-30 [CONFIRM: was the signal tripped? The signal date is before the 2026-12-01 RAID paste] | [CONFIRM: mitigation; none recorded in RAID] | [CONFIRM: fallback; none recorded in RAID] |
| R-2 | DEP-2 not started | H | H | Lee Park (mitigation owner, per RAID) | Template slot not booked by 2026-12-09 | [CONFIRM: mitigation; none recorded in RAID] | [CONFIRM: fallback; none recorded in RAID] |

## Import target
Confluence — the program page.
Also: each Dependencies row becomes a Jira issue link on the epics, by hand.

---

What I didn't verify: I had no PRD, designs, team calendars or PTO windows, so the definitions of done above come from the milestone names in your paste and are marked `[CONFIRM]`. I didn't change any dates, owners or statuses. I'm handing this to you as-is and won't start the next step (sprint mapping or RAID updates) unless you ask.
