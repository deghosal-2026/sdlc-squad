---
name: sprint-retro
description: "Produces a sprint retrospective from the last two sprints' pasted done-ticket exports — completion vs commitment, carry-over, reopen rate — with went-well / hurt / change items that each cite ticket keys, and T-n action items with owner, DoD and destination sprint. Use at sprint end, or when an SDM asks for a retro, \"what went wrong last sprint\", or \"lessons from sprints N–M\"."
metadata:
  role: sdm
  status: built
  created: 2026-11-22
  output-schema: none
---

# sprint-retro — last 2 sprints' done tickets → retro + action items

## What it produces

One retrospective: what went well / what hurt / what we change — **grounded in the last two
sprints' completed tickets** (past) — plus action items as `T-n` remediation tickets,
numbered within this artifact, each with owner, DoD and the sprint it enters (future).

## RACI row

`Sprint retrospective & action items` — **SDM A/R** (`shared/raci.md`); PMT I · TPM I · SDE C · UXD I · SRE — · SEC — · DAT —.

## Boundaries

- Reads the past; does not plan the next sprint. Action items enter a sprint through
  `sdm/sprint-planning-and-capacity`'s debt-buffer bucket.
- Does not audit toil, flaky tests or review turnaround across a period — that is
  `sdm/operational-health-review`.
- Does not re-order product priorities. A hurt item that is a value question is flagged for
  PMT, not decided here.

## Inputs required

- The last 2 sprints' **done** tickets (paste or export from Jira) — ticket key, summary,
  size, sprint, and reopen/escaped-defect flags where the export carries them
- The 2 sprint plans (commitments) those tickets landed against, if available
- Sprint numbers and dates (from the user or the export; never invented)
- Who was on call / what interrupted, if the team tracked it; recollection is marked
  `[CONFIRM: unmeasured]`

## Clarifying questions when inputs are missing

Ask up to 3, then draft with `[CONFIRM]`:

1. May I have the done-ticket export for the last two sprints — key, summary, size, sprint,
   reopen flag?
2. May I have the two sprint plans those tickets landed against — committed items and sizes?
3. What interrupted the team that neither sprint plan predicted — and was it logged?

## Steps

0. **Redact first.** Never as a note outside the artifact: if the paste still carries personal data, add a `Q-n` inside the artifact asking the user to remove customer names, emails, account IDs and
   hostnames before pasting (`docs/EXPORTS.md` §Redaction). Teammates who own work keep their
   real names (or `[CONFIRM: owner]`); customers and reporters become P-1 … P-n.
1. **Pin the retro window.** Name the two sprints (numbers + dates, from the user). Everything
   in the retro cites a ticket from inside this window, or it is an opinion — say which.
2. **Read the tickets.** Cluster the pasted done tickets: by epic/theme, by size, by reopen
   or escaped-defect flag. Counts come from the paste, never estimated.
3. **State what the data shows.** Per sprint: completion vs. commitment (from the plans, if
   supplied); carry-over count at each boundary; reopen rate = reopens ÷ done, written out;
   the biggest and smallest items shipped. Numbers first, narrative after — every number
   traceable to the paste. Per sprint, write the reconciliation line as a sum:
   "done [n] + carried [n] = committed [n]" (or the gap, if it does not add up).
4. **What went well — with receipts.** Each item names the tickets behind it
   ("flag flip with zero rollbacks — `<KEY-n>`, `<KEY-n>`"). No praise without a pasted ticket.
5. **What hurt — with receipts.** Same discipline: interruptions, reopen clusters, items that
   slipped twice, unplanned work the export shows. No blame — history is input, not verdict.
   Every hurt row cites its tickets, or says why no ticket exists. State only causes the
   export gives; a carry with no recorded cause is written as a fact, not explained, and an
   action item never presumes a cause the export does not give.
6. **What we change.** Each change maps to a hurt item it addresses, and lands as a `T-n`
   action item numbered within this artifact (T-1, T-2, …): owner (a person or
   `[CONFIRM: owner]`), DoD observable by someone else, and the sprint it enters (the next
   debt-buffer bucket, via `sprint-planning-and-capacity`, or `[CONFIRM: sprint]`).
7. **Carry-over disposition.** Anything still open from these two sprints is named here —
   re-committed, deferred with reason, or dropped with reason — never silently left.
8. **Read-back pass.** Every count traces to a paste; every ticket key in the artifact
   appears in the paste; reopen rate shown as its division; every action item has owner +
   DoD + destination sprint and addresses a hurt item; no invented tickets, names, or dates.
   Plus: every number sourced or `[CONFIRM]`; ISO dates; owners are people or
   `[CONFIRM: owner]`; only the registered ID prefixes (`shared/system-conventions.md`
   §ID prefixes); every table per the Output skeleton.
9. **Hand over.** Emit the retro ending with its Import-target block. Answer questions.
   Wait. Never auto-run the next role's skill.

## Output binding

No schema of its own yet (`metadata.output-schema: none`); its tables are fixed in the Output skeleton
below. Action items are `T-n` remediation tickets per `shared/system-conventions.md`
§ID prefixes; markdown per `shared/system-conventions.md`.

## Output skeleton

```markdown
# Sprint retro — Sprints [n-1] and [n], YYYY-MM-DD to YYYY-MM-DD

Kit 0.1.3 · Skill sdm/sprint-retro · Schema none

## What the data shows
| Metric | Sprint [n-1] | Sprint [n] | Source |
|---|---|---|---|

## Went well / hurt
| Kind (went well / hurt) | Observation | Tickets | Source |
|---|---|---|---|

## What we change
| ID | Action | Addresses | Owner | DoD | Enters sprint |
|---|---|---|---|---|---|

## Carry-over disposition
- `<KEY-n>` — [re-committed / deferred: reason / dropped: reason]

## Handoff
To: [role/skill — e.g. sdm/sprint-planning-and-capacity, the sprint each action item enters] · Carries: [T-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
Confluence — the team retro page.
Also: each `T-n` action item becomes a Jira ticket, copied by hand.
```

## Import target

Confluence — the team retro page.
Also: each `T-n` action item becomes a Jira ticket, copied by hand.

## Worked example

`tests/sdm/sprint-retro/fixture.md` — full input + expected artifact (synthetic).
Recorded run: `tests/results/run-2026-11-22-v0.1.0.md`.
