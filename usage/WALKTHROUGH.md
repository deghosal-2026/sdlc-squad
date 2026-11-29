# Walkthrough — one full run, start to finish

One skill, end to end: the raw input → the load → the questions → the artifact → the
`[CONFIRM]`s resolved → where it lands. The company (**Meridian Outfitters**) and every value
below are **fictional**, taken from the kit's one canonical story
([`../docs/0.1.3-plans/14-canonical-story.md`](https://github.com/deghosal-2026/sdlc-squad/blob/main/docs/0.1.3-plans/14-canonical-story.md),
Sprint 14), the same story as the fixture
[`../tests/sdm/sprint-planning-and-capacity/fixture.md`](../tests/sdm/sprint-planning-and-capacity/fixture.md).

## 0. Before you start

```bash
pipx install sdlc-squad && sdlc-squad   # prints the kit path + load order
```

(Or `pip install sdlc-squad` in a virtual environment — see
[`USER-GUIDE.md`](USER-GUIDE.md) §Install.)

## 1. The raw input

```
Plan Sprint 14 for the Order-Status squad: 2026-12-07 to 2026-12-18, 10 working days,
8 focus hours per day. Engineers A–F. Ceremonies and standing meetings: 6 h/week each.
On-call: A in week 1, B in week 2, about 0.5 day each. Support/interrupt buffer: 0.5 day
each. D is on PTO 2026-12-10 and 2026-12-11. Carry-over: 3 stories, 2d + 2d + 1d, keep
their sizes. Candidates: US-1 Guest views order status via a link (est. 8d), flaky-test
fix (est. 2d), dark mode (no estimate — flag it). Next in the backlog: US-3 An archived
order shows the archived message (est. 3d), US-2 The status page shows no personal data
(S; T-shirt S = 1–2d). Show all arithmetic; commit ≤ net focus.
```

## 2. The load (five files, in order)

One paste:

```bash
sdlc-squad prompt --role sdm --skill sprint-planning-and-capacity | pbcopy
```

(`| clip` on Windows, `| xclip -sel c` on Linux.) It concatenates
`shared/system-conventions.md` → the glossary (your `my-org.md` in place of
`shared/glossary-and-org.md` for real work) → `roles/sdm.md` →
`skills/sdm/sprint-planning-and-capacity/SKILL.md` →
`shared/output-schemas/sprint-plan-and-capacity.md` (the bound schema). The same load ships
as one file in `usage/bundles/sdm-sprint-planning-and-capacity.md`.

## 3. The questions it would ask if these were missing

The input above already answers them, so this run goes straight to the artifact. With a
thinner input, the skill asks these (its §Clarifying questions, up to 3), then drafts with
`[CONFIRM]`:

1. **How many focus hours make a working day, and how many hours of ceremonies and standing
   meetings does each person carry per week?** → 8 focus hours/day; 6 h/week each
   (12 h ÷ 8 h = 1.5 days per sprint).
2. **What carried over, at what size — and does it keep its old size or re-estimate?** →
   3 stories, 2d + 2d + 1d, old sizes kept.
3. **Who is on call in each week, and what support load comes with it?** → A in week 1,
   B in week 2, about 0.5 day each; support/interrupt buffer 0.5 day each.

## 4. The artifact

This is the **reference answer**, the fixture's expected artifact, written by hand. It is not a
model's reply. Your chat's output will differ: in the
[full Haiku run](../tests/results/run-2026-11-29-v0.1.3-full-haiku.md) this skill met 14 of 16
checks. Compare yours against it with [`../docs/REVIEWING-OUTPUT.md`](../docs/REVIEWING-OUTPUT.md).

```markdown
# Sprint 14 plan — Order-Status squad, 2026-12-07 to 2026-12-18
Kit 0.1.3 · Skill sdm/sprint-planning-and-capacity · Schema sprint-plan-and-capacity@0.1.3

## Capacity
| Engineer | Gross days | − PTO | − Meetings & ceremonies | − On-call / support / toil | = Net focus days |
|---|---|---|---|---|---|
| A | 10 | 0 | 1.5 | 0.5 + 0.5 | 7.5 |
| B | 10 | 0 | 1.5 | 0.5 + 0.5 | 7.5 |
| C | 10 | 0 | 1.5 | 0.5 | 8.0 |
| D | 10 | 2 | 1.5 | 0.5 | 6.0 |
| E | 10 | 0 | 1.5 | 0.5 | 8.0 |
| F | 10 | 0 | 1.5 | 0.5 | 8.0 |

Team net focus: 7.5 + 7.5 + 8.0 + 6.0 + 8.0 + 8.0 = 45.0 days.

Sources: Gross = 10 working days (2026-12-07 to 2026-12-18). PTO = D, 2026-12-10 and
2026-12-11 (2 days). Meetings = 6 h/week × 2 weeks = 12 h ÷ 8 focus hours/day = 1.5 days.
On-call / support = 0.5 day support buffer each, plus 0.5 day on-call for A (week 1) and
B (week 2) only.

## Proposed commitment
| Bucket | Items | Net focus days |
|---|---|---|
| Carry-over | 3 stories (2d + 2d + 1d, old sizes kept) | 5.0 |
| Core / milestone work | US-1 Guest views order status via a link (est. 8d) | 8.0 |
| Tech debt / reliability / buffer | flaky-test fix (est. 2d) | 2.0 |
| **Total committed** | | 5.0 + 8.0 + 2.0 = 15.0 ≤ 45.0 |

Uncommitted capacity: 45.0 − 15.0 = 30.0 days — pull US-3 (est. 3d) and US-2 (S, 1–2d)
next, in backlog order; the rest stays open for [CONFIRM: next backlog items].

## Flagged risks
- Dark mode: no estimate supplied (size unknown) — listed here, not committed.
- Allocation %: no assignee supplied for any of the 5 committed items — over-allocation
  cannot be checked; [CONFIRM: assignment].

## Handoff
To: tpm/program-status-review · Carries: US-1, US-2, US-3 (referenced) · Open: [CONFIRM: next backlog items] · [CONFIRM: assignment]

## Import target
Confluence — the sprint planning note.
Also: the committed items move into the Jira sprint, by hand.
```

Every number is either in the input or re-addable from it: the sprint number and dates, the
six net-focus rows, both sums, and the 30.0-day remainder. Nothing computable is left as
`[CONFIRM]`. The plan commits only 15.0 of 45.0 days on purpose: the input names just five
candidates, US-3 and US-2 are labelled "next in backlog", and the skill never invents work to
fill a sprint.

## 5. Resolve the `[CONFIRM]`s

- `[CONFIRM: assignment]` → name an assignee per committed item; the plan then shows each
  engineer's allocation % (assigned days ÷ net focus days) and flags anyone over-allocated.
- `[CONFIRM: next backlog items]` → name what follows US-3 and US-2 in the backlog, or say
  why the remaining capacity stays open.
- Dark mode → get an estimate (then it can be pulled from the uncommitted 30.0 days) or leave
  it **uncommitted and flagged** — never a silent trim
  ([`../docs/REVIEWING-OUTPUT.md`](../docs/REVIEWING-OUTPUT.md)).

## 6. Where it lands

Paste the artifact into the Confluence sprint-planning note; move the committed items into
the Jira sprint by hand. You are the import mechanism — the kit pushes nothing.

## What to read next

[`../docs/START-HERE.md`](../docs/START-HERE.md) (task chooser) ·
[`../docs/REVIEWING-OUTPUT.md`](../docs/REVIEWING-OUTPUT.md) (the pre-paste checklist) ·
[`FEATURE-RELAY.md`](FEATURE-RELAY.md) (this sprint plan as one hop of the whole feature) ·
[`../docs/EVIDENCE.md`](../docs/EVIDENCE.md) (how the kit catches itself)
