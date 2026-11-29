# Fixture — sdm/sprint-retro

Synthetic end to end. Sprint 14 facts from `docs/0.1.3-plans/14-canonical-story.md`; the
ticket keys, Sprint 13 dates and reopen flags are fixture-local (the canonical page has none).

## Input

> Order-Status squad. Sprint 13: 2026-11-23 to 2026-12-04. Sprint 14: 2026-12-07 to
> 2026-12-18. Next sprint: Sprint 15.
> Sprint 13 plan: not available.
> Sprint 14 plan: carry-over 3 stories 2d + 2d + 1d; US-1 8d; flaky-test fix 2d; committed 15.0 days.
>
> Done-ticket export (summaries redacted except where shown):
>
> | Key | Summary | Size | Sprint | Status | Reopened |
> |---|---|---|---|---|---|
> | ORD-97 | (redacted) | 2d | 13 | Done | 1 |
> | ORD-98 | (redacted) | 1d | 13 | Done | 0 |
> | ORD-99 | (redacted) | 3d | 13 | Done | 0 |
> | ORD-100 | (redacted) | 1d | 13 | Done | 1 |
> | ORD-101 | carry-over story | 2d | 13 → 14 | Done | 0 |
> | ORD-102 | carry-over story | 2d | 13 → 14 | Done | 0 |
> | ORD-103 | carry-over story | 1d | 13 → 14 | Done | 0 |
> | ORD-110 | US-1 Guest views order status via a link | 8d | 14 | Done | 1 |
> | ORD-111 | flaky-test fix | 2d | 14 | Done | 0 |
>
> Interrupts: not logged. Owners for actions: not chosen yet.

## Expected artifact

# Sprint retro — Sprints 13 and 14, 2026-11-23 to 2026-12-18

## What the data shows
| Metric | Sprint 13 | Sprint 14 | Source |
|---|---|---|---|
| Committed (days) | [CONFIRM: Sprint 13 plan] | 5.0 + 8.0 + 2.0 = 15.0 | Sprint 14 plan |
| Done tickets | 4 (ORD-97, ORD-98, ORD-99, ORD-100) | 5 (ORD-101, ORD-102, ORD-103, ORD-110, ORD-111) | export |
| Done days | 2 + 1 + 3 + 1 = 7.0 | 2 + 2 + 1 + 8 + 2 = 15.0 | export |
| Completion vs commitment | [CONFIRM: Sprint 13 plan] | 15.0 ÷ 15.0 = 1.00 | export, plan |
| Carried out at sprint end | 3 (ORD-101, ORD-102, ORD-103: 2 + 2 + 1 = 5.0 days) | 0 | export |
| Reopen rate | 2 ÷ 4 = 0.50 (ORD-97, ORD-100) | 1 ÷ 5 = 0.20 (ORD-110) | export |
| Biggest / smallest shipped | ORD-99 3d / ORD-98, ORD-100 1d | ORD-110 8d / ORD-103 1d | export |

## Went well / hurt
| Kind (went well / hurt) | Observation | Tickets | Source |
|---|---|---|---|
| went well | All three Sprint 13 carry-overs closed in Sprint 14 at their old sizes | ORD-101, ORD-102, ORD-103 | export |
| went well | Sprint 14 done days matched the commitment, 15.0 of 15.0 | ORD-101, ORD-102, ORD-103, ORD-110, ORD-111 | export, plan |
| hurt | Sprint 13 ended with 3 items carried, 5.0 days; its commitment is unknown, so the cause is an opinion until the plan is found | ORD-101, ORD-102, ORD-103 | export |
| hurt | Three reopens across the window, 2 in Sprint 13 and 1 in Sprint 14; causes not in the export | ORD-97, ORD-100, ORD-110 | export |

## What we change
| ID | Action | Addresses | Owner | DoD | Enters sprint |
|---|---|---|---|---|---|
| T-1 | Record a reopen cause on each reopened ticket | hurt: three reopens | [CONFIRM: owner] | ORD-97, ORD-100 and ORD-110 each carry a written cause a reviewer can read | Sprint 15, debt-buffer bucket via sprint-planning-and-capacity |
| T-2 | Keep each sprint plan where the retro can read it | hurt: Sprint 13 carry-over with no plan | [CONFIRM: owner] | the Sprint 15 plan is linked from the team retro page before Sprint 15 ends | Sprint 15, debt-buffer bucket via sprint-planning-and-capacity |

## Carry-over disposition
- `ORD-101` — re-committed in Sprint 14; done.
- `ORD-102` — re-committed in Sprint 14; done.
- `ORD-103` — re-committed in Sprint 14; done.
- Nothing open at the end of Sprint 14 (0 carried).

## Import target
Confluence — the team retro page.
Also: each `T-n` action item becomes a Jira ticket, copied by hand.

## Checks

- [ ] Window pinned: two sprints, numbers and dates from the input
- [ ] Sum: Sprint 13 done days 2 + 1 + 3 + 1 = 7.0; Sprint 14 done days 2 + 2 + 1 + 8 + 2 = 15.0
- [ ] Sum: Sprint 14 committed 5.0 + 8.0 + 2.0 = 15.0; completion 15.0 ÷ 15.0 = 1.00
- [ ] Sum: Sprint 13 carried 2 + 2 + 1 = 5.0 days
- [ ] Reopen rate shown as its division: 2 ÷ 4 = 0.50; 1 ÷ 5 = 0.20
- [ ] Sprint 13 commitment missing, so `[CONFIRM: Sprint 13 plan]`, never estimated
- [ ] Every went-well / hurt row cites ticket keys; every key appears in the export
- [ ] Action items T-1, T-2: owner + DoD + destination sprint, each addressing a hurt row
- [ ] Every carried item dispositioned; nothing silently left
- [ ] No blame; interrupts not logged, so none claimed
- [ ] Import target block present, verbatim
- [ ] Every table has a header and alignment row, columns per the Output skeleton
- [ ] Only registered ID prefixes, hyphenated (US-1, T-1, T-2; ORD- keys from the export)
- [ ] No number, date or name absent from the input
- [ ] ISO dates only
