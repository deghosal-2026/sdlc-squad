---
name: draft-prd
description: "Drafts one Confluence-ready PRD from a problem statement and pasted evidence: problem and context with sourced counts, target users and their workaround, outcome goals, specific non-goals, user journeys, testable REQ-n requirements, edge cases, open questions, and rollout with the product metric — referencing the TPM roadmap for milestones, never asserting dates. Use when a PM says \"write a PRD\", \"turn this problem into requirements\", \"spec this feature\", or \"what are the non-goals\"."
metadata:
  role: pmt
  status: built
  created: 2026-11-22
  output-schema: shared/output-schemas/confluence-prd-or-rfc.md
---

# draft-prd — Confluence-ready PRD

## What it produces

One PRD artifact bound to `shared/output-schemas/confluence-prd-or-rfc.md`: header · Problem &
context · Target users · Goals · Non-goals · User journeys · Requirements · Edge cases · Open
questions · Rollout & metrics.

## RACI row

`PRD — requirements & non-goals` — **PMT A/R** (`shared/raci.md`); TPM C · SDM I · SDE C · UXD C · SRE — · SEC I · DAT C.

## Boundaries

- Never asserts milestones or release dates — Rollout references the TPM's `MS-n`
  (`tpm/program-roadmap-and-deps`).
- Does not mint metrics — Rollout links the `M-n` from `pmt/define-success-metrics`.
- Does not slice stories — that is `pmt/slice-mvp-and-stories`.
- Does not prescribe implementation or the engineering metric — that is the design
  (`sde/technical-design-and-breakdown`).

## Inputs required

- Problem statement or customer signal: tickets, quotes, research notes (paste-shaped)
- Target users and their current workaround (user's own facts, or pasted)
- Business outcome sought, with any known metric and baseline (user's own facts)
- Known constraints: dependencies, dates, compliance, cost (user's own facts)
- Owner and reviewers for the header (user's own facts)

## Clarifying questions when inputs are missing

Ask up to 3, then draft with `[CONFIRM]`:

1. Who hurts, how often, and what do they do today instead?
2. What is explicitly a non-goal this phase?
3. What would "worked" measure, and who checks it?

## Steps

0. **Redact first.** Never as a note outside the artifact: if the paste still carries personal data, add a `Q-n` inside the artifact asking the user to remove customer names, emails, account IDs and
   hostnames before pasting (`docs/EXPORTS.md` §Redaction); customers become P-1 … P-n.
1. **Pin the decision.** From the inputs, state in one line what this PRD decides. If that line
   cannot be written, ask the clarifying questions before anything else.
2. **Header.** Status · Owner `[CONFIRM: name]` · Last updated (the input's ISO date, or
   `[CONFIRM: date]`) ·
   Reviewers `[CONFIRM: names]` — names only as the user supplies them.
3. **Problem & context — evidence only.** Quote the pasted tickets and threads verbatim (by
   `QT-n` where `pmt/customer-discovery-and-synthesis` supplied them), with counts from the
   paste. Any number without a paste behind it is `[CONFIRM: source]`. No market claims.
4. **Target users — behavior, not persona fluff.** Name the segment and their current
   workaround (what they do today, in their words if pasted).
5. **Goals — outcomes, at most five.** Each `G-n` names a metric and a direction ("cut status
   tickets by [target]", not "improve CX"); the target is user-supplied or
   `[CONFIRM: target]`, never proposed.
6. **Non-goals — same specificity as goals.** What is out this phase, and why it stays out. A
   courtesy non-goal ("be all things") is a defect.
7. **User journeys.** Only journeys the input's needs imply; a step the input does not
   describe is a `Q-n`, not a row. Every row names a **user action** — a system-only step goes in a System
   flow paragraph, not a journey row. The journey starts at the user's trigger, not at the
   feature. Once a UXD flow spec exists (`uxd/design-flows-and-specs`), each row's Notes cite
   the `FL-n` it follows, verbatim; before then no `FL-n` is cited, and none is minted here.
8. **Requirements.** Functional `REQ-n` — each testable as an observable behavior, stated
   with what an observer sees ("opening the link logged out shows the status, no login
   prompt"); never a process gate. Non-functional — performance, privacy, cost, compliance —
   each with its source or `[CONFIRM]`; a privacy requirement goes here, not under
   Functional. One `REQ-n` per need the input lists, numbered in the input's order, except a need
   that only describes behaviour for an exception, which becomes an `EC-n`; nothing
   beyond them (a candidate is a `Q-n`). "Seamless" is not a requirement.
9. **Edge cases.** `EC-n` rows. Required section: write the "none identified yet" row only
   after asking, never by skipping the section.
10. **Open questions.** `Q-n` rows with owner and needed-by (ISO date). Questions are
    deliverables, not apologies.
11. **Rollout & metrics.** Phasing and the flag; the **product** metric this ships against,
    linked as the `M-n` from `pmt/define-success-metrics` (or `[CONFIRM: M-n from
    define-success-metrics]`), with baseline or `[CONFIRM: baseline]`, and the product
    guardrail that must not degrade. Reference the program roadmap's `MS-n`; the
    **engineering** metric belongs in the design, not here.
12. **Read-back pass.** Every REQ testable; non-goals as specific as goals; edge-case section
    present; no invented names, dates or companies; plus: every number sourced or
    `[CONFIRM]`; ISO dates; owners named or `[CONFIRM: owner]`; only the registered ID
    prefixes (`shared/system-conventions.md` §ID prefixes); every table per the Output
    skeleton.
13. **Hand over.** Emit the artifact ending with its Import-target block. Answer questions.
    Wait. Never auto-run the next role's skill.

## Output binding

`shared/output-schemas/confluence-prd-or-rfc.md` — verbatim structure, all rules. This page
mints `G-n`, `REQ-n`, `EC-n` and `Q-n`; it references `QT-n`, `M-n` and `MS-n`.

## Output skeleton

Header, then the sections in schema order. Header line:

`> Status: Draft · Owner: [CONFIRM: name] · Last updated: YYYY-MM-DD · Reviewers: [CONFIRM: names]`

User journeys:

| Step | User action | System behavior | Notes |
|---|---|---|---|

Edge cases:

| ID | Trigger | Expected behavior |
|---|---|---|

Open questions:

| ID | Question | Owner | Needed by |
|---|---|---|---|

Rollout & metrics carries the `pmt/define-success-metrics` tables when that block exists.

Handoff, the `## Handoff` section just before the Import target:

To: [role/skill — e.g. pmt/slice-mvp-and-stories, tpm/program-roadmap-and-deps or uxd/design-flows-and-specs for a PRD; pmt/draft-prd for a metrics block] · Carries: [REQ-n / G-n / EC-n / M-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target

Confluence — the PRD page for the initiative.

## Worked example

`tests/pmt/draft-prd/fixture.md` — full input + expected artifact (synthetic end to end:
"order-status self-service" for a fictional retailer). Recorded run:
`tests/results/run-2026-11-22-v0.1.0.md`. Condensed shape:

```markdown
Input: "Support queue export pasted: 412 tickets tagged order-status last month.
Tracking page exists, 65% of visits are logged-out. Marketing wants a chatbot."

→ # PRD: order-status self-service
  > Status: Draft · Owner: [CONFIRM: name] · Last updated: YYYY-MM-DD · Reviewers: [CONFIRM: names]
  ## Problem & context — 412 order-status tickets/month [source: paste]; verbatim ticket quotes
  ## Target users — logged-out visitors [source: paste]; 65% of tracking visits logged-out [source: paste]
  ## Goals — G-1 order-status tickets down by [CONFIRM: target] from 412/month [source: paste]
  ## Non-goals — chatbot (marketing ask, parked this phase)
  ## User journeys — [CONFIRM: from the paste]
  ## Requirements — REQ-1 status visible without login · REQ-2 no PII unauthenticated
  ## Edge cases — EC-1 order older than [CONFIRM: archive cutoff] → archived message
  ## Open questions — Q-1 … [CONFIRM: owner]
  ## Rollout & metrics — flag; [CONFIRM: M-n from define-success-metrics]; [CONFIRM: MS-n from the program roadmap]
  ## Import target — Confluence — the PRD page for the initiative.
```
