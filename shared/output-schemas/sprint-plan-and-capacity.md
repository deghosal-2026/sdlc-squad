# Output schema — Sprint plan and capacity

Version: 0.1.3

Bound by: `sdm/sprint-planning-and-capacity`.

## Canonical shape

```markdown
# Sprint [CONFIRM: number] plan — [team], YYYY-MM-DD to YYYY-MM-DD

Kit 0.1.3 · Skill [role/skill] · Schema sprint-plan-and-capacity@0.1.3

## Capacity
| Engineer | Gross days | − PTO | − Meetings & ceremonies | − On-call / support / toil | = Net focus days |
|---|---|---|---|---|---|

Team net focus: [the sum, written out — e.g. 7.5 + 7.5 + 5.5 = 20.5] days.

[Every subtraction shows the input behind it; no assumed averages. On-call is charged to the
engineer on call in each week, not spread across the team.]

## Proposed commitment
| Bucket | Items | Net focus days |
|---|---|---|
| Carry-over | [items] | ... |
| Core / milestone work | [items, by US-n / MS-n] | ... |
| Tech debt / reliability / buffer | [items] | ... |
| **Total committed** | | [sum] ≤ [team net focus] |

Uncommitted capacity: [team net focus − total committed] days — [what is pulled next, or why
it stays open].

## Flagged risks
- [Unestimated items, hidden dependencies, single-point-of-failure tasks,
   over-allocated engineers — each with the number that flags it.]

## Handoff
To: [role/skill — e.g. tpm/program-status-review, or sde/technical-design-and-breakdown for the committed scope] · Carries: [US-n / T-n committed] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
Confluence — the sprint planning note.
Also: the committed items move into the Jira sprint, by hand.
```

## Rules

- The arithmetic is shown, all of it: each capacity cell traces to an input (roster, PTO
  calendar, meeting list, on-call schedule) or is `[CONFIRM]`. Hours become days only with
  the user's own hours-per-day, stated.
- Net focus is never padded up. Committed total never exceeds net focus total; both sums are
  written out so a reader can re-add them.
- Over-allocation is flagged, never smoothed over: an engineer's allocation % is assigned days
  ÷ net focus days, and needs a supplied assignee per item (otherwise `[CONFIRM: assignment]`).
- No velocity claims without the user's own historical data supplied in the session. A
  points estimate is converted to days only from that history, otherwise
  `[CONFIRM: points-to-days]`.
- The sprint number and dates come from the user; never invent them.
- **Handoff.** The `## Handoff` line, immediately before the Import target, names the next
  skill (`usage/RELAY.md` transitions), the IDs it carries, and every distinct `[CONFIRM]`
  item in the artifact, verbatim — never silently dropped (`usage/RELAY.md`).
