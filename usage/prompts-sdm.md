# Prompt book — SDM (Software Development Manager)

**Load first (every session):** `sdlc-squad prompt --role sdm --skill <skill> | pbcopy`, then
paste once. By hand: `shared/system-conventions.md` → `shared/glossary-and-org.md`
(your `my-org.md` in place of the template glossary) → `roles/sdm.md` → the skill's
`SKILL.md` → its bound schema, if its frontmatter names one. Or paste the one bundle
`usage/bundles/sdm-<skill>.md` (pip users: bundles ship pre-built; `make bundles` is for clones).
**Redact personal data before pasting anything.** Every prompt below is a sample — swap in
your real facts; anything you leave out comes back as `[CONFIRM: ...]`, never invented.
The example company (Meridian Outfitters) and every fact here are fictional, taken from the
kit's canonical story ([`../docs/0.1.3-plans/14-canonical-story.md`](https://github.com/deghosal-2026/sdlc-squad/blob/main/docs/0.1.3-plans/14-canonical-story.md)).

## 1. sprint-planning-and-capacity — net focus capacity + commitment

**Paste with:** `skills/sdm/sprint-planning-and-capacity/SKILL.md`

```
Plan Sprint 14 for the Order-Status squad: 2026-12-07 to 2026-12-18, 10 working days,
8 focus hours per day. Engineers A–F. Ceremonies and standing meetings: 6 h/week each.
On-call: A in week 1, B in week 2, about 0.5 day each. Support/interrupt buffer: 0.5 day
each. D is on PTO 2026-12-10 and 2026-12-11. Carry-over: 3 stories, 2d + 2d + 1d, keep
their sizes. Candidates: US-1 Guest views order status via a link (est. 8d), flaky-test
fix (est. 2d), dark mode (no estimate — flag it). Next in the backlog: US-3 An archived
order shows the archived message (est. 3d), US-2 The status page shows no personal data
(S; T-shirt S = 1–2d). Show all arithmetic; commit ≤ net focus.

[PASTE: roster / PTO calendar / candidate backlog with estimates]
```

The input above is complete — for a trial run, delete the `[PASTE: …]` line. The full run is
in [`WALKTHROUGH.md`](WALKTHROUGH.md).

**Import target:** Confluence — the sprint planning note.
Also: the committed items move into the Jira sprint, by hand.

## 2. standup-execution — daily round + blocker log

**Paste with:** `skills/sdm/standup-execution/SKILL.md`

```
Run today's standup log for Sprint 14 (2026-12-07 to 2026-12-18). Commitment: 3
carry-over stories, US-1 (est. 8d), flaky-test fix (est. 2d). Board: US-1 in progress,
waiting on DEP-1 (status events from Checkout, in-conversation) since
[CONFIRM: date]; flaky-test fix in progress. On-call: A this week (week 1). Yesterday's
log attached — carry open blockers forward with aging. Timebox: [CONFIRM: minutes];
board order: [CONFIRM: board order]. Escalation: after [CONFIRM: working days] to
[CONFIRM: escalation target]. Program-visible escalations go to the TPM as RAID
candidates — do not mint R-n.

[PASTE: board state / yesterday's blocker log]
```

**Import target:** Confluence — the team's standup page.
Also: an escalated blocker is copied as a comment on its Jira ticket.

## 3. scope-cut-and-tradeoffs — ranked keep/defer/cut options

**Paste with:** `skills/sdm/scope-cut-and-tradeoffs/SKILL.md`

```
Sprint 15 runs 2026-12-14 to 2026-12-18 (5 days, the last sprint before the change freeze
from 2026-12-21). Net focus is 20.0 days. Wanted: US-3 3d + carrier deep-link 4d + launch
hardening 10d + docs 2d + dark-mode spike 3d = 22.0 days. Gap: 2.0 days. Fixed: the date.
PMT's value order: US-3, launch hardening, carrier deep-link, docs, dark-mode spike.
Milestones and dependencies the items touch: MS-3 (launch, before the freeze);
[CONFIRM: MS-n / DEP-n per item]. Generate options in exactly three moves (Must-ship /
Defer / Cut), every item in exactly one; cost each on days freed, customer value,
technical risk and milestone/DEP impact. Rank by total damage; I decide.

[PASTE: current commitment + the capacity math]
```

**Import target:** Confluence — the decision log.
Also: the chosen option's moves update the Jira epic scope, by hand.

## 4. operational-health-review — toil/flaky/bottleneck review

**Paste with:** `skills/sdm/operational-health-review/SKILL.md`

```
Review the Order-Status squad's ops health for [CONFIRM: period dates]. Focus hours: 8 per
working day. Pasted below: the ticket history, the CI runs for the flaky test behind the
flaky-test fix (est. 2d) — failure count and merges blocked as the export shows them —
manual purges of the status cache ([CONFIRM: cache name]), and review timestamps. Cost
per occurrence for each toil item: [CONFIRM: engineer-hours + who counted]. Anything from
recollection is [CONFIRM: unmeasured]. Rank hotspots by capacity stolen; draft
remediation tickets (T-n) with DoDs for the debt buffer; owners [CONFIRM: owner] unless
named. No blame.

[PASTE: ticket history / flaky-test runs / interrupt log / review timestamps]
```

**Import target:** Confluence — the team ops-health page.
Also: each `T-n` remediation row becomes a Jira ticket, copied by hand.

## 5. sprint-retro — last 2 sprints' done tickets → retro + action items

**Paste with:** `skills/sdm/sprint-retro/SKILL.md`

```
Run the retro for Sprints 13–14. Sprint 13: [CONFIRM: Sprint 13 dates]; it carried 3
stories (2d + 2d + 1d) into Sprint 14. Sprint 14: 2026-12-07 to 2026-12-18; plan
committed 15.0 of 45.0 net focus days (carry-over 5.0, US-1 8.0, flaky-test fix 2.0).
On-call in Sprint 14: A in week 1, B in week 2. Done-ticket exports and both plans pasted
below. Went-well and hurt need receipts (ticket keys from the paste); action items as
T-n with owners ([CONFIRM: owner] unless named) and DoDs; disposition every open carry.

[PASTE: Sprint 13 + Sprint 14 done-ticket exports / both sprint plans / on-call log]
```

**Import target:** Confluence — the team retro page.
Also: each `T-n` action item becomes a Jira ticket, copied by hand.
