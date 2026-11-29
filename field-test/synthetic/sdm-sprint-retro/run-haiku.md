# Sprint retro — Sprints 46 and 47, 2026-10-26 to 2026-11-20

Kit 0.1.3 · Skill sdm/sprint-retro · Schema none

## What the data shows
| Metric | Sprint 46 | Sprint 47 | Source |
|---|---|---|---|
| Committed (tickets / pts) | 11 tickets / 40 pts (LDG-501 to LDG-511) | 10 tickets / 42 pts (carry-ins LDG-509, 510, 511; new LDG-512 to LDG-518) | PLANS line |
| Done (tickets / pts) | 8 / 24 pts | 7 / 29 pts | DONE EXPORT |
| Completion, tickets | 8 ÷ 11 = 73% | 7 ÷ 10 = 70% | done ÷ committed |
| Completion, points | 24 ÷ 40 = 60% | 29 ÷ 42 = 69% | done ÷ committed |
| Carried out of the sprint | 3 tickets / 16 pts (LDG-509, 510, 511) | 2 tickets / 10 pts named open (LDG-510, 518); LDG-511 (3 pts) not named | PLANS line; STILL OPEN line |
| Reconciliation: done + carried = committed | 8 + 3 = 11 tickets; 24 + 16 = 40 pts. Adds up. | 7 + 2 = 9 tickets vs 10 committed; 29 + 10 = 39 pts vs 42. Does not add up: LDG-511 (3 pts) is in the plan and in neither list. | derived from the sources above |
| Reopen rate (reopens ÷ done) | 2 ÷ 8 = 25% (LDG-503, LDG-508) | 1 ÷ 7 = 14% (LDG-514) | DONE EXPORT reopened flag |
| Biggest items shipped | LDG-502 and LDG-505 (5 pts each) | LDG-509 (8 pts); LDG-512 and LDG-515 (5 pts each) | DONE EXPORT |
| Smallest item shipped | LDG-506 (1 pt) | LDG-516 (2 pts) | DONE EXPORT |

Across both sprints: 15 done tickets, 3 reopened (3 ÷ 15 = 20%).

## Went well / hurt
| Kind (went well / hurt) | Observation | Tickets | Source |
|---|---|---|---|
| went well | Six of eight S46 done tickets and six of seven S47 done tickets carry no reopen flag. | S46: LDG-501, 502, 504, 505, 506, 507. S47: LDG-509, 512, 513, 515, 516, 517. | DONE EXPORT |
| went well | Carry-in LDG-509 (8 pts, carried from S46) finished in S47 and is the largest done item in either sprint. | LDG-509 | PLANS; DONE EXPORT |
| hurt | Three reopens in two sprints. Two of them, LDG-503 and LDG-514, are both about webhook retry backoff. The export does not say whether a reopen came from QA or after release. | LDG-503, LDG-508, LDG-514 | DONE EXPORT reopened flags |
| hurt | Room says "QA keeps bouncing our tickets back." No ticket in the paste records a QA bounce, so this cannot be counted. Only the reopen flags exist. | No ticket exists in the paste for a QA bounce. [CONFIRM: QA reject records, if any] | Room statement (input); no export data |
| hurt | Room says "we always get pulled into support and lose the sprint." Not measured: no interrupt was logged in either sprint. Jun's "about a day a week each" is from memory. | No ticket exists for interrupts. [CONFIRM: unmeasured] | Input; interrupts not logged |
| hurt | LDG-510 was committed in S46, carried into S47, and was still not done at the end of S47. No cause is recorded on any ticket. | LDG-510 | PLANS; STILL OPEN line. Cause not supplied. |
| hurt | LDG-511 was committed in S46 and carried into S47. It appears in neither the done export nor the open list. Its status is not supplied. | LDG-511 | PLANS vs DONE EXPORT. [CONFIRM: LDG-511 status] |
| hurt | Room says "SMS work never lands." The paste has one SMS ticket: LDG-513 (SMS channel spike, 3 pts, done in S47). Whether SMS scope or priority is the concern is a PMT question, not decided here. | LDG-513 | Room statement; DONE EXPORT. [CONFIRM: other SMS tickets] |

## What we change
| ID | Action | Addresses | Owner | DoD | Enters sprint |
|---|---|---|---|---|---|
| T-1 | Every ticket that crosses a sprint boundary gets a ticket note stating its cause, or "cause not known". | Went well / hurt rows for LDG-510 (carried twice, no cause recorded) and LDG-511 (status unknown). | Priya [CONFIRM: owner — proposed in input, not confirmed] | Every ticket on the S48 carry-over list has a ticket note with a cause or "cause not known", visible in the Jira export at S48 close. | Sprint 48 [CONFIRM: sprint — S48 dates in the input began 2026-11-23; confirm it can still take debt-buffer items] |
| T-2 | Each support interrupt during S48 is logged as a ticket with a support label, counted per engineer per week. | Went well / hurt row for support pulls (unmeasured; no interrupts logged in S46 or S47). | [CONFIRM: owner] | The S48 export shows one support-labelled ticket per interrupt, and a weekly per-engineer count is reported at S48 close. [CONFIRM: what counts as an interrupt] | Sprint 48 [CONFIRM: sprint] |
| T-3 | Each ticket reopened in S48 records its reopen reason: QA reject, or found after release, with the ticket key. | Went well / hurt rows for the three reopens (LDG-503, 508, 514) and for "QA keeps bouncing" (no QA data in the paste). | Hannah [CONFIRM: owner — proposed in input, not confirmed] | Every S48 reopen has a reason set, and the S48 retro shows the QA-reject count and the after-release count, from the export. | Sprint 48 [CONFIRM: sprint] |

## Carry-over disposition
- `LDG-510` — [CONFIRM: re-committed / deferred: reason / dropped: reason]. Committed S46, carried into S47, open at S47 end, 5 pts. No cause recorded.
- `LDG-518` — [CONFIRM: re-committed / deferred: reason / dropped: reason]. Committed S47, open at S47 end, 5 pts. Not in the done export.
- `LDG-511` — [CONFIRM: re-committed / deferred: reason / dropped: reason]. Committed S46, carried into S47, status not supplied, 3 pts.

## Handoff
To: sdm/sprint-planning-and-capacity (debt-buffer bucket for T-1, T-2, T-3) · Carries: T-1, T-2, T-3 · Open: (1) LDG-511 status, 3 pts unaccounted for; (2) LDG-510 cause, and whether it is re-committed, deferred or dropped; (3) LDG-518 disposition; (4) support interrupt count for S46 and S47, which was not logged; (5) QA reject records behind "QA keeps bouncing our tickets back"; (6) the other SMS tickets behind "SMS work never lands"; (7) owners for T-1 to T-3, since Priya and Hannah are the user's proposals and are not confirmed; (8) Sprint 48 started 2026-11-23, so confirm it can still take debt-buffer items; (9) the sprint numbers and dates for S46 and S47 are taken from the input and were not checked against Jira.

## Import target
Confluence — the team retro page.
Also: each `T-n` action item becomes a Jira ticket, copied by hand.
