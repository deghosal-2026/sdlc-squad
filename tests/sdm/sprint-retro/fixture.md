# Fixture — sdm/sprint-retro

Synthetic end to end. Facts from `docs/0.1.3-plans/14-canonical-story.md` (Sprint 14 and the
Squad evidence done-ticket export).

## Input

> Order-Status squad. Sprint 13: 2026-11-23 to 2026-12-04. Sprint 14: 2026-12-07 to
> 2026-12-18.
> Sprint 13 plan: not available.
> Sprint 14 plan: carry-over 3 stories, 2d + 2d + 1d = 5d, kept at their old sizes
> (ORD-101…ORD-103); US-1 (est. 8d); flaky-test fix (est. 2d); committed 15.0 days.
>
> Done-ticket export:
>
> | Key | Item | Size | Sprint | State at sprint end | Reopened |
> |---|---|---|---|---|---|
> | ORD-97 | Guest-page copy | 2d | 13 | done | yes |
> | ORD-98 | Tracking-link fix | 1d | 13 | done | no |
> | ORD-99 | Status query index | 3d | 13 | done | no |
> | ORD-100 | Error-page copy | 1d | 13 | done | yes |
> | ORD-101 | Carry-over story 1 | 2d | 14 | done | yes |
> | ORD-102 | Carry-over story 2 | 2d | 14 | done | no |
> | ORD-103 | Carry-over story 3 | 1d | 14 | done | no |
> | ORD-110 | US-1 | 8d | 14 | in review, carried to the next sprint | no |
> | ORD-111 | Flaky-test fix | 2d | 14 | done | no |
>
> Interrupts: not logged. Owners for actions: not chosen yet.

## Expected artifact

# Sprint retro — Sprints 13 and 14, 2026-11-23 to 2026-12-18

Kit 0.1.3 · Skill sdm/sprint-retro · Schema none

## What the data shows
| Metric | Sprint 13 | Sprint 14 | Source |
|---|---|---|---|
| Committed (days) | [CONFIRM: Sprint 13 plan] | 5.0 + 8.0 + 2.0 = 15.0 | Sprint 14 plan |
| Done tickets | 4 (ORD-97, ORD-98, ORD-99, ORD-100) | 4 (ORD-101, ORD-102, ORD-103, ORD-111) | export |
| Done days | 2 + 1 + 3 + 1 = 7.0 | 2 + 2 + 1 + 2 = 7.0 | export |
| Completion vs commitment | [CONFIRM: Sprint 13 plan] | 7.0 ÷ 15.0 = 0.47 | export, plan |
| Carried out at sprint end | 3 (ORD-101, ORD-102, ORD-103: 2 + 2 + 1 = 5.0 days) | 1 (ORD-110, in review: 8.0 days) | Sprint 14 plan; export |
| Reopen rate | 2 ÷ 4 = 0.50 (ORD-97, ORD-100) | 1 ÷ 4 = 0.25 (ORD-101) | export |
| Biggest / smallest shipped | ORD-99 3d / ORD-98, ORD-100 1d | ORD-101, ORD-102, ORD-111 2d / ORD-103 1d | export |

Sprint 14 check: done 7.0 + carried 8.0 = 15.0 = committed.

## Went well / hurt
| Kind (went well / hurt) | Observation | Tickets | Source |
|---|---|---|---|
| went well | All three Sprint 13 carry-overs closed in Sprint 14 at their old sizes | ORD-101, ORD-102, ORD-103 | export, Sprint 14 plan |
| went well | The flaky-test fix closed in Sprint 14 at its 2d estimate | ORD-111 | export |
| hurt | US-1, 8.0 of the 15.0 committed days, was still in review at Sprint 14 end and carried; the cause is not in the export | ORD-110 | export, Sprint 14 plan |
| hurt | Sprint 13 ended with 3 items carried, 5.0 days; its commitment is unknown, so the cause is an opinion until the plan is found | ORD-101, ORD-102, ORD-103 | Sprint 14 plan |
| hurt | Three reopens across the window, 2 in Sprint 13 and 1 in Sprint 14; causes not in the export | ORD-97, ORD-100, ORD-101 | export |

## What we change
| ID | Action | Addresses | Owner | DoD | Enters sprint |
|---|---|---|---|---|---|
| T-1 | Record a reopen cause on each reopened ticket | hurt: three reopens | [CONFIRM: owner] | ORD-97, ORD-100 and ORD-101 each carry a written cause a reviewer can read | the next sprint, debt-buffer bucket via sprint-planning-and-capacity |
| T-2 | Keep each sprint plan where the retro can read it | hurt: Sprint 13 carry-over with no plan | [CONFIRM: owner] | the next sprint's plan is linked from the team retro page before that sprint ends | the next sprint, debt-buffer bucket via sprint-planning-and-capacity |
| T-3 | Record what held US-1 in review at Sprint 14 end | hurt: US-1 carried | [CONFIRM: owner] | ORD-110 carries a written note of what it was waiting on at 2026-12-18, readable by a reviewer | the next sprint, debt-buffer bucket via sprint-planning-and-capacity |

## Carry-over disposition
- `ORD-101` — re-committed in Sprint 14; done.
- `ORD-102` — re-committed in Sprint 14; done.
- `ORD-103` — re-committed in Sprint 14; done.
- `ORD-110` — re-committed: carried to the next sprint, in review, 8.0 days (per the export).

## Handoff
To: sdm/sprint-planning-and-capacity, the sprint each action item enters · Carries: T-1, T-2, T-3 · Open: [CONFIRM: Sprint 13 plan] · [CONFIRM: owner]

## Import target
Confluence — the team retro page.
Also: each `T-n` action item becomes a Jira ticket, copied by hand.

## Checks

- [ ] Second line is the stamp: `Kit 0.1.3 · Skill sdm/sprint-retro · Schema none`
- [ ] Window pinned: two sprints, numbers and dates from the input
- [ ] Sum: Sprint 13 done days 2 + 1 + 3 + 1 = 7.0; Sprint 14 done days 2 + 2 + 1 + 2 = 7.0
- [ ] Sum: Sprint 14 committed 5.0 + 8.0 + 2.0 = 15.0; completion 7.0 ÷ 15.0 = 0.47
- [ ] Sum: Sprint 14 done 7.0 + carried 8.0 = 15.0 = committed
- [ ] Sum: Sprint 13 carried 2 + 2 + 1 = 5.0 days
- [ ] ORD-110 (US-1) in review and carried, never counted as done
- [ ] Reopen rate shown as its division: 2 ÷ 4 = 0.50; 1 ÷ 4 = 0.25
- [ ] Sprint 13 commitment missing, so `[CONFIRM: Sprint 13 plan]`, never estimated
- [ ] Every went-well / hurt row cites ticket keys, or says why no ticket exists; every key appears in the input
- [ ] Action items T-1, T-2, T-3: owner + DoD + destination sprint, each addressing a hurt row
- [ ] Every carried item dispositioned (ORD-101, ORD-102, ORD-103, ORD-110); nothing silently left
- [ ] No blame; interrupts not logged, so none claimed; no cause claimed for the US-1 carry
- [ ] Next sprint not numbered (the input does not number it)
- [ ] Import target block present, verbatim
- [ ] `## Handoff` sits immediately before the Import target: To names the next skill, Carries lists IDs from the artifact verbatim, Open lists every distinct `[CONFIRM]` item in the artifact verbatim, once each
- [ ] Every table has a header and alignment row, columns per the Output skeleton
- [ ] Only registered ID prefixes, hyphenated (US-1, T-1, T-2, T-3; ORD- keys from the export)
- [ ] No number, date or name absent from the input
- [ ] ISO dates only
- [ ] Paste-clean: no HTML, no emoji
