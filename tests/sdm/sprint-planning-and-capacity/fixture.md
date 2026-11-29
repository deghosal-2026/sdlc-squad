# Fixture — sdm/sprint-planning-and-capacity

Synthetic end to end. Facts from `docs/0.1.3-plans/14-canonical-story.md` (Sprint 14).

## Input

> Sprint 14, Order-Status squad, 2026-12-07 to 2026-12-18: 10 working days, 8 focus hours
> per day. Engineers A, B, C, D, E, F.
> Ceremonies and standing meetings: 6 h/week each.
> On-call: A in week 1, B in week 2, about 0.5 day each. Support / interrupt buffer: 0.5 day each.
> PTO: D on 2026-12-10 and 2026-12-11.
> Carry-over: 3 stories, 2d + 2d + 1d, keeping their old sizes.
> Candidates, in backlog order: US-1 Guest views order status via a link (est. 8d);
> flaky-test fix (est. 2d); dark mode (no estimate).
> Next in backlog: US-3 An archived order shows the archived message (est. 3d);
> US-2 The status page shows no personal data (S; S = 1–2d).
> No assignees yet. No velocity history.

## Expected artifact

# Sprint 14 plan — Order-Status squad, 2026-12-07 to 2026-12-18

Kit 0.1.3 · Skill sdm/sprint-planning-and-capacity · Schema sprint-plan-and-capacity@0.1.3

## Capacity
| Engineer | Gross days | − PTO | − Meetings & ceremonies | − On-call / support / toil | = Net focus days |
|---|---|---|---|---|---|
| A | 10 | 0 | 1.5 (6 h/wk × 2 wk = 12 h ÷ 8 h) | 0.5 on-call wk 1 + 0.5 support | 7.5 |
| B | 10 | 0 | 1.5 (12 h ÷ 8 h) | 0.5 on-call wk 2 + 0.5 support | 7.5 |
| C | 10 | 0 | 1.5 (12 h ÷ 8 h) | 0.5 support | 8.0 |
| D | 10 | 2 (2026-12-10, 2026-12-11) | 1.5 (12 h ÷ 8 h) | 0.5 support | 6.0 |
| E | 10 | 0 | 1.5 (12 h ÷ 8 h) | 0.5 support | 8.0 |
| F | 10 | 0 | 1.5 (12 h ÷ 8 h) | 0.5 support | 8.0 |

Team net focus: 7.5 + 7.5 + 8.0 + 6.0 + 8.0 + 8.0 = 45.0 days.

## Proposed commitment
| Bucket | Items | Net focus days |
|---|---|---|
| Carry-over | 3 stories at their old sizes, 2.0 + 2.0 + 1.0 | 5.0 |
| Core / milestone work | US-1 Guest views order status via a link | 8.0 |
| Tech debt / reliability / buffer | flaky-test fix | 2.0 |
| **Total committed** | | 5.0 + 8.0 + 2.0 = 15.0 ≤ 45.0 |

Uncommitted capacity: 45.0 − 15.0 = 30.0 days — pull US-3 (3.0) and US-2 (S, 1–2d,
[CONFIRM: US-2 estimate]) next; the remaining 30.0 − 3.0 − [US-2 estimate] days stay open
until the backlog names what follows ([CONFIRM: next backlog items]).

## Flagged risks
- Dark mode is unestimated (0 of 1 estimate supplied) — listed, not committed.
- Allocation % cannot be computed: 0 of 5 committed items has an assignee — [CONFIRM: assignment].
- D has the lowest net focus, 6.0 days, after 2 PTO days; any item assigned to D is checked against 6.0.
- No velocity history supplied — the plan makes no velocity claim.

## Handoff
To: tpm/program-status-review · Carries: US-1, US-2, US-3 (referenced) · Open: [CONFIRM: US-2 estimate] · [CONFIRM: next backlog items] · [CONFIRM: assignment]

## Import target
Confluence — the sprint planning note.
Also: the committed items move into the Jira sprint, by hand.

## Checks

- [ ] Second line is the stamp: `Kit 0.1.3 · Skill sdm/sprint-planning-and-capacity · Schema sprint-plan-and-capacity@0.1.3`
- [ ] Capacity row per engineer; every subtraction shows its input (meetings 12 h ÷ 8 h = 1.5; on-call charged to A wk 1 and B wk 2 only)
- [ ] Sum: Team net focus 7.5 + 7.5 + 8.0 + 6.0 + 8.0 + 8.0 = 45.0
- [ ] Sum: Total committed 5.0 + 8.0 + 2.0 = 15.0, and 15.0 ≤ 45.0
- [ ] Sum: Carry-over 2.0 + 2.0 + 1.0 = 5.0, ring-fenced first at old sizes
- [ ] Sum: Uncommitted 45.0 − 15.0 = 30.0, with what is pulled next (US-3, US-2) and why the rest stays open
- [ ] Dark mode flagged as unestimated, not committed
- [ ] Over-allocation not smoothed: no assignees, so `[CONFIRM: assignment]`
- [ ] No velocity claims (none supplied); sprint number and dates from the input
- [ ] Import target block present, verbatim
- [ ] `## Handoff` sits immediately before the Import target: To names the next skill, Carries lists IDs from the artifact verbatim, Open lists every distinct `[CONFIRM]` item in the artifact verbatim, once each
- [ ] Every table has a header and alignment row, columns per the Output skeleton
- [ ] Only registered ID prefixes, hyphenated (US-1, US-2, US-3)
- [ ] No number, date or name absent from the input
- [ ] ISO dates only
- [ ] Paste-clean: no HTML, no emoji
