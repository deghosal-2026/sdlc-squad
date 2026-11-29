# Sprint retro — Sprints 46 and 47, 2026-10-26 to 2026-11-20

Kit 0.1.3 · Skill sdm/sprint-retro · Schema none

## What the data shows
| Metric | Sprint 46 (2026-10-26 to 2026-11-06) | Sprint 47 (2026-11-09 to 2026-11-20) | Source |
|---|---|---|---|
| Committed | 11 tickets, 40 pts (LDG-501 to LDG-511) | 10 tickets, 42 pts (LDG-509, 510, 511 carry-ins + LDG-512 to LDG-518) | PLANS lines. S46 sizes for LDG-509, 510, 511 (8, 5, 3) are taken from the S47 plan; with them the S46 sizes sum to 40. |
| Done | 8 tickets, 24 pts (2+5+3+3+5+1+3+2) | 7 tickets, 29 pts (8+5+3+3+5+2+3) | DONE EXPORT |
| Completion by tickets | 8 ÷ 11 = 72.7% | 7 ÷ 10 = 70.0% | PLANS + DONE EXPORT |
| Completion by points | 24 ÷ 40 = 60.0% | 29 ÷ 42 = 69.0% | PLANS + DONE EXPORT |
| Reconciliation, tickets | done 8 + carried 3 = committed 11 (carried: LDG-509, 510, 511) | done 7 + still open 2 = 9, committed 10: gap of 1 ticket (LDG-511 is in neither the done export nor the still-open list) | PLANS, DONE EXPORT, STILL OPEN |
| Reconciliation, points | done 24 + carried 16 (8+5+3) = committed 40 | done 29 + still open 10 (5+5) = 39, committed 42: gap of 3 pts (LDG-511, 3 pts) | PLANS, DONE EXPORT, STILL OPEN |
| Carried out at sprint end | 3 tickets (LDG-509, 510, 511) | 2 listed open (LDG-510, 518); LDG-511 [CONFIRM: status of LDG-511] | PLANS, STILL OPEN |
| Reopened (of done) | 2 (LDG-503, 508) | 1 (LDG-514) | DONE EXPORT, reopened? column |
| Reopen rate = reopens ÷ done | 2 ÷ 8 = 25.0% | 1 ÷ 7 = 14.3% | DONE EXPORT. Counts are small; one ticket moves the rate by 12 to 14 points. |
| Biggest done item | LDG-502, LDG-505 (5 pts each) | LDG-509 (8 pts) | DONE EXPORT |
| Smallest done item | LDG-506 (1 pt) | LDG-516 (2 pts) | DONE EXPORT |
| Interrupts | Not logged [CONFIRM: unmeasured] | Not logged [CONFIRM: unmeasured] | Paste: "Interrupts: not logged either sprint" |
| On call | Tomasz; page counts [CONFIRM: page counts] | Aisha; page counts [CONFIRM: page counts] | Paste, from the rota |

Across the window: 3 reopens ÷ 15 done = 20.0%.

## Went well / hurt
| Kind (went well / hurt) | Observation | Tickets | Source |
|---|---|---|---|
| Went well | Points completed rose from 24 of 40 (60.0%) to 29 of 42 (69.0%) while the commitment grew by 2 pts. Ticket completion was flat (72.7% vs 70.0%), so the gain is in points, not count. | LDG-509, LDG-512, LDG-513, LDG-514, LDG-515, LDG-516, LDG-517 (S47 done) | DONE EXPORT, PLANS |
| Went well | The largest item in the window, the 8-pt reminder schedule engine, was carried from S46 and finished in S47 without a reopen. | LDG-509 | DONE EXPORT |
| Went well | The reopen rate fell from 2 ÷ 8 = 25.0% to 1 ÷ 7 = 14.3%. Counts are small, so this is a direction, not a trend. | LDG-503, LDG-508 (S46 reopens); LDG-514 (S47 reopen) | DONE EXPORT |
| Went well | The SMS channel spike was done in S47 and not reopened. | LDG-513 | DONE EXPORT |
| Hurt | Three of 11 committed S46 tickets (16 of 40 pts) did not finish in S46. LDG-509 finished in S47. LDG-510 carried S46 to S47 and is still open. LDG-511 was a carry-in to S47 and its status is not in the paste. No cause is recorded for any of the three. | LDG-509, LDG-510, LDG-511 | PLANS, DONE EXPORT, STILL OPEN |
| Hurt | LDG-510 slipped twice (S46, then S47) and is still open. "Probably the vendor" is a verbal remark with no ticket note, so the cause is not recorded here as a fact. | LDG-510 | STILL OPEN; paste: "Nothing is recorded about why 510 slipped" |
| Hurt | LDG-518 (5 pts), committed for the first time in S47, is open at sprint end. No cause is recorded. | LDG-518 | PLANS, STILL OPEN |
| Hurt | Three tickets were reopened (20.0% of done across the window). The export has no reopen reason and does not say who reopened them. Two of the three, LDG-503 "Webhook retry backoff" (S46) and LDG-514 "Fix webhook 429 backoff" (S47), carry webhook backoff in their summaries; whether they are related is not in the paste. | LDG-503, LDG-508, LDG-514 | DONE EXPORT |
| Hurt | Room opinion: "QA keeps bouncing our tickets back". The reopen counts above are measured; that QA is the source of the reopens is [CONFIRM: unmeasured]. This is an opinion, not a finding. | LDG-503, LDG-508, LDG-514 (reopen counts only) | Paste summary of the room; DONE EXPORT |
| Hurt | Room opinion: "we always get pulled into support and lose the sprint". Interrupts were not logged in either sprint and no ticket in the paste is flagged as support work. Jun's "about a day a week each" is from memory: [CONFIRM: unmeasured]. This is an opinion, not a finding. | No ticket exists for this (not logged) | Paste: "Interrupts: not logged either sprint" |
| Hurt | Room opinion: "SMS work never lands". The paste carries one SMS ticket, LDG-513, which was done in S47 and not reopened. Other SMS tickets, if any, are not in the paste: [CONFIRM: other SMS tickets]. As far as the export shows, the claim is not borne out; it is an opinion. | LDG-513 | DONE EXPORT |

## What we change
| ID | Action | Addresses | Owner | DoD | Enters sprint |
|---|---|---|---|---|---|
| T-1 | Record a reopen reason on every reopened ticket from now on, starting with the three already reopened (LDG-503, 508, 514), so the next retro can count reasons instead of recalling them. | Hurt: three reopens, no reason in the export; "QA keeps bouncing our tickets back" | Priya (proposed by the user for process items) | Each of LDG-503, 508 and 514 has a reopen-reason note in Jira, readable by someone who was not in the room; the export for Sprint 48 shows reopens with a reason or a stated "unknown". | 48, debt-buffer via sprint-planning-and-capacity |
| T-2 | Read LDG-503 and LDG-514 side by side and write down what was reopened on each and whether an automated test covers it. Propose a test only if the review finds a gap. | Hurt: two reopened tickets that both carry webhook backoff in their summaries | Hannah (proposed by the user for tests) | A note on each of LDG-503 and LDG-514 states what was reopened and whether an automated test covers it (yes / no / not known); if "no", a follow-up ticket exists. | 48, debt-buffer via sprint-planning-and-capacity |
| T-3 | Add a status note to LDG-510 stating what it is waiting on, or "cause not known" if that is the honest answer. | Hurt: LDG-510 slipped twice with no recorded cause | [CONFIRM: owner] (the person working LDG-510 is not named in the paste) | LDG-510 carries a dated note, written by its assignee, that someone else can read to see why it is not done. | 48, debt-buffer via sprint-planning-and-capacity |
| T-4 | Log every interrupt during Sprint 48 (date, who, duration, ticket or "no ticket"), so the Sprint 48 retro has a count. | Hurt: interrupts not logged; "we always get pulled into support and lose the sprint" is unmeasured | Priya (proposed by the user for process items) | At the end of Sprint 48 there is one log the whole team can open, with an entry per interrupt, or a stated "none". | 48, debt-buffer via sprint-planning-and-capacity |

Owners Priya and Hannah are the ones you proposed; each is yours to ratify.

## Carry-over disposition
- LDG-510 (5 pts) — [CONFIRM: re-commit / defer: reason / drop: reason]. Open after two sprints, cause not recorded. The SDM lens commits carry-over before new work, so re-commit at its old 5 pts is the option to ratify or reject at planning.
- LDG-518 (5 pts) — [CONFIRM: re-commit / defer: reason / drop: reason]. Open, first committed in S47.
- LDG-511 (3 pts) — [CONFIRM: status of LDG-511]. Carry-in to S47; it is not in the done export or the still-open list, so its disposition cannot be written from the paste.
- LDG-509 — finished in S47; nothing to dispose.

## Open questions
- Q-1: The LDG-501 summary in the paste names a customer. The retro does not repeat it (the customer would be P-1). Please remove customer names, emails, account IDs and hostnames from the paste before sharing it beyond this session.
- Q-2: Where is LDG-511 (3 pts)? It was committed in both sprints and appears in neither the done export nor the still-open list.
- Q-3: Is Sprint 48's plan (2026-11-23 to 2026-12-04) already committed? If it is, T-1 to T-4 enter its debt-buffer only if the plan is reopened; otherwise they move to [CONFIRM: sprint].

## Handoff
To: sdm/sprint-planning-and-capacity, Sprint 48 debt-buffer · Carries: T-1, T-2, T-3, T-4 · Open: [CONFIRM: status of LDG-511]; [CONFIRM: re-commit / defer: reason / drop: reason] for LDG-510; [CONFIRM: re-commit / defer: reason / drop: reason] for LDG-518; [CONFIRM: owner] on T-3; [CONFIRM: unmeasured] interrupts (S46, S47); [CONFIRM: unmeasured] QA as the source of reopens; [CONFIRM: page counts] for Tomasz (S46) and Aisha (S47); [CONFIRM: other SMS tickets]; [CONFIRM: sprint] if Sprint 48 is already committed (Q-3)

## Import target
Confluence — the team retro page.
Also: each `T-n` action item becomes a Jira ticket, copied by hand.
