# Sprint retro — Sprints 13 and 14, 2026-11-23 to 2026-12-18

Kit 0.1.3 · Skill sdm/sprint-retro · Schema none

## What the data shows
| Metric | Sprint 13 | Sprint 14 | Source |
|---|---|---|---|
| Committed | [CONFIRM: sprint 13 plan not available] | 15.0d (carry-over 5d + US-1 8d + flaky-test fix 2d) | Sprint 14 plan (paste) |
| Done tickets | 4: ORD-97, ORD-98, ORD-99, ORD-100 | 4: ORD-101, ORD-102, ORD-103, ORD-111 | Done-ticket export |
| Done size | 7d (2 + 1 + 3 + 1) | 7d (2 + 2 + 1 + 2) | Done-ticket export |
| Carry-over in at sprint start | [CONFIRM: not stated in paste] | 3 stories, 5d (ORD-101, ORD-102, ORD-103) | Sprint 14 plan (paste) |
| Carried out at sprint end | [CONFIRM: sprint 13 plan not available] | 1 story, 8d (ORD-110, in review) | Done-ticket export |
| Reconciliation: done + carried = committed | [CONFIRM: no committed figure to reconcile against] | 7d + 8d = 15.0d (adds up, no gap) | Sprint 14 plan and export |
| Reopen rate (reopens ÷ done) | 2 ÷ 4 = 50% (ORD-97, ORD-100) | 1 ÷ 4 = 25% (ORD-101) | Done-ticket export, Reopened column |
| Biggest item shipped | ORD-99 (3d) | 2d, tied three ways: ORD-101, ORD-102, ORD-111 | Done-ticket export |
| Smallest item shipped | 1d, tied two ways: ORD-98, ORD-100 | ORD-103 (1d) | Done-ticket export |
| Interrupts logged | [CONFIRM: unmeasured] | [CONFIRM: unmeasured] | Paste: "Interrupts: not logged" |

## Went well / hurt
| Kind (went well / hurt) | Observation | Tickets | Source |
|---|---|---|---|
| went well | All three carry-over stories and the flaky-test fix closed done in sprint 14, at their old sizes (5d + 2d). | ORD-101, ORD-102, ORD-103, ORD-111 | Done-ticket export; Sprint 14 plan (carry-over kept at old sizes) |
| went well | Sprint 14 reconciles exactly: 7d done + 8d carried = 15.0d committed, with no unexplained gap. | ORD-101, ORD-102, ORD-103, ORD-110, ORD-111 | Sprint 14 plan; Done-ticket export |
| hurt | Three of eight done tickets were reopened (37.5%). The export gives no cause. | ORD-97, ORD-100, ORD-101 | Done-ticket export, Reopened column; cause [CONFIRM: reopen cause] |
| hurt | US-1 did not finish. 8 of 15 committed days (53%) carried out, still in review. The export gives no cause. | ORD-110 | Done-ticket export; Sprint 14 plan |
| hurt | Interruptions were not logged, so their effect on either sprint cannot be read. No ticket exists to cite. | none (interrupts not logged) | Paste: "Interrupts: not logged" |

## What we change
| ID | Action | Addresses | Owner | DoD | Enters sprint |
|---|---|---|---|---|---|
| T-1 | Record a cause on each reopened ticket, and report reopen rate (reopens ÷ done) at the next retro. | Hurt: reopens (ORD-97, ORD-100, ORD-101) | [CONFIRM: owner] | Each of ORD-97, ORD-100 and ORD-101 has a reopen cause recorded in Jira, and the next retro's data table shows reopen rate as a division. | [CONFIRM: sprint] |
| T-2 | Before commitment, split any story the team judges too large for one sprint, and record the split in the sprint plan. | Hurt: US-1 carried out (ORD-110, 8 of 15 committed days) | [CONFIRM: owner] | The next sprint plan lists no unsplit story above [CONFIRM: team maximum story size], and any split of ORD-110 is listed by key. | [CONFIRM: sprint] |
| T-3 | Log each interruption during the sprint with its date and source, where the next retro can read it. | Hurt: interruptions not logged | [CONFIRM: owner] | The next sprint has an interruption log with one entry per interruption, and the next retro states its count. | [CONFIRM: sprint] |

## Carry-over disposition
- `ORD-110` (US-1, 8d) — [CONFIRM: re-committed / deferred: reason / dropped: reason]. The export says "in review, carried to the next sprint"; no disposition is recorded.

## Handoff
To: sdm/sprint-planning-and-capacity (the sprint each action item enters) · Carries: T-1, T-2, T-3 · Open: [CONFIRM: disposition of ORD-110]; [CONFIRM: sprint 13 plan, committed days and carry-over]; [CONFIRM: owner for T-1, T-2, T-3]; [CONFIRM: sprint each of T-1, T-2, T-3 enters]; [CONFIRM: team maximum story size, for T-2]; [CONFIRM: reopen cause for ORD-97, ORD-100, ORD-101]; [CONFIRM: interruptions, unmeasured in both sprints]

## Import target
Confluence — the team retro page.
Also: each `T-n` action item becomes a Jira ticket, copied by hand.
