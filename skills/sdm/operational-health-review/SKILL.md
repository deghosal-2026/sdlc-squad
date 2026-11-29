---
name: operational-health-review
description: "Produces an operational health review from pasted evidence — recurring-bug clusters, toil hours, flaky-test failures, review turnaround — ranked by capacity stolen, with T-n remediation tickets (owner, DoD) for the next sprint's debt buffer. Use when an SDM asks for an ops review or toil audit, or says \"what is eating our capacity\", \"on-call is burning us out\", or \"why are reviews slow\"."
metadata:
  role: sdm
  status: built
  created: 2026-11-22
  output-schema: none
---

# operational-health-review — ops health summary + remediation tickets

## What it produces

One ops-health review: recurring-bug clusters, toil hotspots, flaky tests and review
bottlenecks — each with its evidence (counts, examples, timestamps as supplied) and its
capacity cost, ranked by capacity stolen — plus `T-n` remediation tickets, numbered within
this artifact, ready for an upcoming sprint's debt buffer.

## RACI row

`Operational health review & remediation tickets` — **SDM A/R** (`shared/raci.md`); PMT I ·
TPM C · SDE C · UXD — · SRE C · SEC I · DAT —.

## Boundaries

- Drafts remediation tickets; does not commit them. They enter a sprint through
  `sdm/sprint-planning-and-capacity`'s debt-buffer bucket.
- Does not design the fix. A ticket names scope and DoD; how it is built is SDE's
  (`sde/technical-design-and-breakdown`).
- Does not read back a sprint. Went-well / hurt for the last two sprints is `sdm/sprint-retro`.
- Does not mint risks. A hotspot that is program-visible is handed to TPM as a RAID
  candidate (`tpm/risk-raid-and-mitigations`); this artifact writes no `R-n`.

## Inputs required

- The period under review (dates)
- Bug/ticket history for the period (exported list or pasted rows)
- SRE postmortems for incidents in the period (`INC-n`, `sre/incident-postmortem`), where
  they exist (paste)
- Flaky-test evidence (runs, failure counts, merges blocked)
- Interrupt/support log; anything offered from recollection instead is marked
  `[CONFIRM: unmeasured]`
- Review turnaround as measured (timestamps from the paste, not as felt)
- Cost per occurrence for each toil or interrupt item, in engineer-hours, and who counted it
- Focus hours per working day (needed to turn hours into days)
- Proposed ticket owners, if known

## Clarifying questions when inputs are missing

Ask up to 3, then draft with `[CONFIRM]`:

1. Which period is under review, and may I have the bug/ticket export, flaky-test run
   history and review timestamps for it?
2. What does one occurrence of each toil or interrupt item cost in engineer-hours, and who
   counted it?
3. How many focus hours make a working day for this team?

## Steps

0. **Redact first.** Never as a note outside the artifact: if the paste still carries personal data, add a `Q-n` inside the artifact asking the user to remove customer names, emails, account IDs and
   hostnames before pasting (`docs/EXPORTS.md` §Redaction). Teammates who own work keep their
   real names (or `[CONFIRM: owner]`); customers and reporters become P-1 … P-n.
1. **Pin the period and the evidence.** Which dates, which exports pasted. Every number
   below traces to a paste or is `[CONFIRM]`.
2. **Cluster recurring bugs by signature.** Same error, same path, same page — one cluster
   with a count. Two bugs that share nothing but a day are two clusters. Incident data comes
   from the SRE postmortems when supplied: cite the `INC-n` verbatim and use its timeline and
   impact as written, never re-derived; without a postmortem, incident figures come from the
   paste or are `[CONFIRM]`.
3. **Quantify toil.** Frequency × cost per occurrence = hours, ÷ the team's hours per day =
   days per period — arithmetic written out, from supplied numbers only, naming who counted
   the cost. A figure from recollection is `[CONFIRM: unmeasured]`. Toil is capacity stolen
   from features; the artifact says how much, in days.
4. **Name the flaky tests.** Each with failure count, cost per failure (as supplied), and the
   last merge it blocked (from the paste). A flaky test is a false-alarm tax — priced like one.
5. **Measure the review bottleneck.** Turnaround as measured (timestamps from the paste),
   not as felt. Count against a threshold only when the input gives one ("waited longer than
   [n] h"); otherwise report the measured figures and write `[CONFIRM: threshold]`. If unmeasured, the row says `[CONFIRM: unmeasured]` and proposes the
   measurement first.
6. **Rank hotspots by capacity stolen**, descending — the review's own priority order. Rows
   with no computable cost rank last, marked `[CONFIRM: cost input]`.
7. **Draft remediation tickets.** `T-n` rows numbered within this artifact, in the design
   schema's T-table columns. *Serves* names the hotspot the ticket fixes by its rank in the Hotspots table
   (`Hotspot #n`); no `US-n` / `REQ-n` applies; *DoD* is checkable
   by someone else at ticket close; *Owner* is a person or `[CONFIRM: owner]`. A pass target
   or threshold in a DoD or outcome signal ("40 consecutive runs") comes from the input or
   is `[CONFIRM: target]`; an observed count is not a target.
8. **Name each ticket's outcome signal.** Separate from the DoD: the measure that should move
   (a cluster count, toil hours, a failure count, a turnaround) and the period it is watched
   over — the team's choice, or `[CONFIRM: weeks]`.
9. **Read-back pass.** Every count traced to a paste; every cost shows its arithmetic and who
   counted it; recollection marked `[CONFIRM: unmeasured]`; every ticket has owner + DoD +
   outcome signal; DoD and outcome signal not merged; no blame — hotspots, never culprits.
   Plus: every number sourced or `[CONFIRM]`; ISO dates; owners are people or
   `[CONFIRM: owner]`; only the registered ID prefixes (`shared/system-conventions.md`
   §ID prefixes); every table per the Output skeleton.
10. **Hand over.** Emit the review ending with its Import-target block. Answer questions.
    Wait. Never auto-run the next role's skill.

## Output binding

No schema of its own yet (`metadata.output-schema: none`); its tables are fixed in the Output skeleton
below. Remediation tickets use the `T-n` task-table columns of
`shared/output-schemas/technical-design-doc.md`; markdown per `shared/system-conventions.md`.

## Output skeleton

```markdown
# Operational health review — [team], YYYY-MM-DD to YYYY-MM-DD

Kit 0.1.3 · Skill sdm/operational-health-review · Schema none

## Hotspots
| Rank | Hotspot | Type (bug cluster / toil / flaky / review) | Evidence (source) | Frequency | Cost arithmetic | Capacity stolen (days per period) |
|---|---|---|---|---|---|---|

## Remediation tickets
| ID | Task | Scope | DoD | Depends on | Serves | Owner |
|---|---|---|---|---|---|---|

## Outcome signals
- T-n: [the measure that should move] — watched over [CONFIRM: weeks] weeks — source [export / log]

## Handoff
To: [role/skill — e.g. sdm/sprint-planning-and-capacity for the debt buffer, or tpm/risk-raid-and-mitigations for a risk candidate] · Carries: [T-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
Confluence — the team ops-health page.
Also: each `T-n` remediation row becomes a Jira ticket, copied by hand.
```

## Import target

Confluence — the team ops-health page.
Also: each `T-n` remediation row becomes a Jira ticket, copied by hand.

## Worked example

`tests/sdm/operational-health-review/fixture.md` — full input + expected artifact (synthetic).
Recorded run: `tests/results/run-2026-11-22-v0.1.0.md`.
