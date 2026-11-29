# Sprint retro — Sprints 46 and 47, 2026-10-26 to 2026-11-20

Kit 0.1.3 · Skill sdm/sprint-retro · Schema none

## What the data shows

Window: Sprint 46 = 2026-10-26 to 2026-11-06; Sprint 47 = 2026-11-09 to 2026-11-20 (from the request). Sizes for LDG-509, LDG-510 and LDG-511 in Sprint 46 are taken from the Sprint 47 plan; they sum to the stated 40 pts, shown below.

| Metric | Sprint 46 | Sprint 47 | Source |
|---|---|---|---|
| Committed (tickets / pts) | 11 / 40 (LDG-501 to LDG-511) | 10 / 42 (LDG-509, 510, 511 carry-ins + LDG-512 to LDG-518) | PLANS in the request. S47 sizes sum: 8+5+3+5+3+3+5+2+3+5 = 42 |
| Done (tickets / pts) | 8 / 24 (LDG-501 to LDG-508: 2+5+3+3+5+1+3+2 = 24) | 7 / 29 (LDG-509, 512, 513, 514, 515, 516, 517: 8+5+3+3+5+2+3 = 29) | DONE EXPORT |
| Completion vs commitment, pts | 24 ÷ 40 = 60.0% | 29 ÷ 42 = 69.0% | DONE EXPORT, PLANS |
| Completion vs commitment, tickets | 8 ÷ 11 = 72.7% | 7 ÷ 10 = 70.0% | DONE EXPORT, PLANS |
| Reconciliation, tickets | done 8 + carried 3 = committed 11 | done 7 + still open 2 = 9; committed 10; gap of 1 (LDG-511, see Q-2) | DONE EXPORT, STILL OPEN, PLANS |
| Reconciliation, pts | done 24 + carried 16 (LDG-509 8, LDG-510 5, LDG-511 3) = committed 40 | done 29 + still open 10 (LDG-510 5, LDG-518 5) = 39; committed 42; gap of 3 pts = LDG-511's size | DONE EXPORT, STILL OPEN, PLANS |
| Carry-over at the sprint boundary | 3 tickets, 16 pts (LDG-509, LDG-510, LDG-511) | 2 tickets, 10 pts listed open (LDG-510, LDG-518); LDG-511 not listed as done or open | PLANS (S47 carry-ins), STILL OPEN |
| Reopened (flag = Y) | 2 (LDG-503, LDG-508) | 1 (LDG-514) | DONE EXPORT |
| Reopen rate = reopens ÷ done | 2 ÷ 8 = 25.0% | 1 ÷ 7 = 14.3% | DONE EXPORT. Both sprints: 3 ÷ 15 = 20.0% |
| Biggest / smallest done item | LDG-502 and LDG-505 (5 pts each) / LDG-506 (1 pt) | LDG-509 (8 pts) / LDG-516 (2 pts) | DONE EXPORT |
| Interrupts | not logged | not logged. Jun's recollection of "about a day a week each" is from memory: [CONFIRM: unmeasured] | Request |
| On call | Tomasz | Aisha | Rota, per the request; no page counts supplied |

## Went well / hurt

The room's summary ("QA keeps bouncing our tickets back", "we always get pulled into support and lose the sprint", "SMS work never lands") is opinion until a pasted ticket backs it. Each row below says which part, if any, the paste supports.

| Kind (went well / hurt) | Observation | Tickets | Source |
|---|---|---|---|
| Went well | The 8-pt LDG-509 (Reminder schedule engine), carried from Sprint 46, was done in Sprint 47 and is not flagged reopened. | LDG-509 | DONE EXPORT |
| Went well | Six of the seven Sprint 47 done tickets are not flagged reopened; Sprint 47 reopen rate (1 ÷ 7 = 14.3%) is below Sprint 46 (2 ÷ 8 = 25.0%). Two sprints is too few to call a trend. | LDG-509, LDG-512, LDG-513, LDG-515, LDG-516, LDG-517 | DONE EXPORT |
| Went well | The only SMS ticket in the paste, LDG-513 (SMS channel spike, 3 pts), was done in Sprint 47. This is the only SMS evidence supplied, so "SMS work never lands" is not supported by this paste (see Q-3). | LDG-513 | DONE EXPORT |
| Hurt | Three of 15 done tickets carry the reopened flag. The export does not record who reopened them or why, so "QA keeps bouncing our tickets back" is not confirmed by the paste: [CONFIRM: who reopened and why]. Two of the three have webhook backoff in the summary (LDG-503, LDG-514); the paste records no cause for either. | LDG-503, LDG-508, LDG-514 | DONE EXPORT |
| Hurt | LDG-510 (5 pts) was committed in Sprint 46, carried into Sprint 47 and is still open at the end of Sprint 47. No cause is recorded: no ticket note exists. A comment from Mateus ("probably the vendor") is unverified and is not used as the cause: [CONFIRM: cause of the LDG-510 slip]. | LDG-510 | PLANS, STILL OPEN, request |
| Hurt | LDG-511 (3 pts) was committed in Sprint 46 and carried into Sprint 47. It is in neither the done export nor the still-open list. Its status is not supplied (see Q-2). | LDG-511 | PLANS, DONE EXPORT, STILL OPEN |
| Hurt | LDG-518 (5 pts) was committed in Sprint 47 and is open at the end of it. Its summary is not supplied: [CONFIRM: LDG-518 summary]. | LDG-518 | PLANS, STILL OPEN |
| Hurt | "We always get pulled into support and lose the sprint": interrupts were not logged in either sprint, so the size of the loss is unmeasured. No ticket exists for it. Not quantified here. | none (no ticket exists; interrupts not logged) | Request |

## What we change

| ID | Action | Addresses | Owner | DoD | Enters sprint |
|---|---|---|---|---|---|
| T-1 | Proposed: record the reopen reason (who reopened it, and what failed) on every reopened ticket, starting with LDG-503, LDG-508 and LDG-514. Reason: the export carries a flag but no cause. | Hurt: reopens (LDG-503, LDG-508, LDG-514) | Priya (proposed in the request for process items; [CONFIRM: accepts]) | Someone other than the owner can open each of LDG-503, LDG-508 and LDG-514 and read a recorded reopen reason, and any ticket reopened in Sprint 48 has one when the sprint closes. | Sprint 48 debt-buffer, via sdm/sprint-planning-and-capacity |
| T-2 | Proposed: log each interrupt (date, who, what, time spent) for the whole of Sprint 48. Reason: the support-pull claim is currently unmeasured. | Hurt: support interrupts, not logged | Priya (proposed in the request for process items; [CONFIRM: accepts]) | An interrupt log for Sprint 48 exists in a place the team can read, so the next retro can cite its totals instead of memory. | Sprint 48 debt-buffer, via sdm/sprint-planning-and-capacity |
| T-3 | Add a ticket note to LDG-510 stating its current state and what is stopping it, written by someone who worked on it. | Hurt: LDG-510 carried twice, no cause recorded | [CONFIRM: owner] | LDG-510 carries a dated note that a reader outside the team can follow, saying what is done, what remains and what it waits on. | Sprint 48 debt-buffer, via sdm/sprint-planning-and-capacity |
| T-4 | Proposed: for each of LDG-503, LDG-508 and LDG-514, record whether an automated test covers the behaviour that was reopened (covered / not covered / not applicable). Reason: it separates "a test would have caught it" from "it would not" without assuming a cause. | Hurt: reopens (LDG-503, LDG-508, LDG-514) | Hannah (proposed in the request for test items; [CONFIRM: accepts]) | A three-row list, linked from each ticket, states the test-coverage answer for each reopened ticket and names the test file where one exists. | Sprint 48 debt-buffer, via sdm/sprint-planning-and-capacity |

## Carry-over disposition

- `LDG-510` — [CONFIRM: re-committed / deferred: reason / dropped: reason]. Proposed: re-commit first in Sprint 48, ahead of new work, at its old size of 5 pts or explicitly re-estimated; the user decides.
- `LDG-518` — [CONFIRM: re-committed / deferred: reason / dropped: reason]. Proposed: same as LDG-510, at its old size of 5 pts or re-estimated.
- `LDG-511` — [CONFIRM: status: done, open or dropped]. Not in the done export or the still-open list; see Q-2.

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | The LDG-501 summary named a customer; it is shown here as P-1 and not repeated. Please remove customer names, emails, account IDs and hostnames from the paste before sharing it (docs/EXPORTS.md §Redaction). | — | — |
| Q-2 | What is the status of LDG-511 (3 pts, committed in Sprint 46, carried into Sprint 47)? It is in neither the done export nor the still-open list, which leaves a gap of 1 ticket and 3 pts in the Sprint 47 reconciliation. | — | — |
| Q-3 | Were there other SMS tickets, in these sprints or earlier, beyond LDG-513? "SMS work never lands" cannot be judged from one spike ticket. A value question here is for PMT, not this retro. | — | — |

Owners and needed-by dates: [CONFIRM]

## Handoff
To: sdm/sprint-planning-and-capacity, Sprint 48 debt-buffer bucket (2026-11-23 to 2026-12-04) · Carries: T-1, T-2, T-3, T-4; open carry-over LDG-510 and LDG-518 (LDG-511 status pending) · Open: [CONFIRM: status: done, open or dropped] for LDG-511 (blocking); [CONFIRM: re-committed / deferred: reason / dropped: reason] for LDG-510 and for LDG-518; [CONFIRM: cause of the LDG-510 slip]; [CONFIRM: owner] for T-3; [CONFIRM: accepts] for Priya (T-1, T-2) and Hannah (T-4); [CONFIRM: who reopened and why]; [CONFIRM: LDG-518 summary]; [CONFIRM: unmeasured] for Jun's interrupt estimate; Q-1, Q-2, Q-3; Owners and needed-by dates: [CONFIRM]

## Import target
Confluence — the team retro page.
Also: each `T-n` action item becomes a Jira ticket, copied by hand.
