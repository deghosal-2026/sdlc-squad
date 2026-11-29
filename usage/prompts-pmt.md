# Prompt book — PMT (Product Manager, Technical)

**Load first (every session):** `sdlc-squad prompt --role pmt --skill <skill> | pbcopy`, then
paste once. By hand: `shared/system-conventions.md` → `shared/glossary-and-org.md`
(your `my-org.md` in place of the template glossary) → `roles/pmt.md` → the skill's
`SKILL.md` → its bound schema, if its frontmatter names one. Or paste the one bundle
`usage/bundles/pmt-<skill>.md` (pip users: bundles ship pre-built; `make bundles` is for clones).
**Redact personal data before pasting anything.** Every prompt below is a sample — swap in
your real facts; anything you leave out comes back as `[CONFIRM: ...]`, never invented.
The example company (Meridian Outfitters) and every fact here are fictional, taken from the
kit's canonical story ([`../docs/0.1.3-plans/14-canonical-story.md`](https://github.com/deghosal-2026/sdlc-squad/blob/main/docs/0.1.3-plans/14-canonical-story.md)).

## 1. draft-prd — Confluence-ready PRD

**Paste with:** `skills/pmt/draft-prd/SKILL.md`

```
Draft a PRD for this. Problem: customers cannot see where their order is without
logging in. Support received 412 "where is my order" tickets last month [source: queue
export]; 65% of order-tracking page visits are logged out [source: tracking analytics
export]. Target users: customers checking an order while logged out; today they open a
support ticket instead. Outcome wanted: cut order-status tickets from 412/month — target
[CONFIRM: target]. Constraints: launch before the change freeze from 2026-12-21; Checkout
owns order events, Notifications owns email templates; ship behind the flag
order_status_self_serve, default off. Known non-goal: a chatbot (marketing ask) — the
problem is status visibility, not conversation. Owner: [CONFIRM: owner]. Reviewers:
[CONFIRM: reviewers].

[PASTE: ticket export rows / customer quotes / research notes]
```

**Import target:** Confluence — the PRD page for the initiative.

## 2. slice-mvp-and-stories — epic + vertical stories

**Paste with:** `skills/pmt/slice-mvp-and-stories/SKILL.md`

```
Slice the attached PRD (REQ-1, REQ-2, EC-1; success metric M-1) into an epic + vertically
sliced stories. Estimate scale: T-shirt, one engineer — S = 1–2d, M = 3–5d, L = 6–10d.
Dependencies: reference the program roadmap's Dependencies table pasted below — DEP-1
status events (Checkout, in-conversation) and DEP-2 email template slot (Notifications,
not-started); do not mint new DEP IDs. Order the stories so the riskiest assumption ships
first.

[PASTE: the accepted PRD + the roadmap's Dependencies table]
```

**Import target:** Jira — choose **one** per run: CSV bulk import of the Stories table, **or**
per-ticket paste of each story block. Never both; the artifact names the one chosen.

## 3. define-success-metrics — north star + guardrails

**Paste with:** `skills/pmt/define-success-metrics/SKILL.md`

```
Define success metrics for the order-status PRD, goal G-1: cut order-status tickets —
target [CONFIRM: target], from a baseline of 412/month [source: queue export]. North-star
candidate: order-status tickets per month. Dashboards we already track:
[CONFIRM: dashboard names + baselines]. Guardrail thresholds: [CONFIRM: thresholds] — do
not propose them. Events we emit today: pasted below. Review date and decider:
[CONFIRM: review date] · [CONFIRM: owner].

[PASTE: PRD §Goals + §Rollout & metrics / event list or tracking plan]
```

**Import target:** Confluence — the PRD page, as its §Rollout & metrics section.

## 4a. customer-discovery-and-synthesis — guide run

**Paste with:** `skills/pmt/customer-discovery-and-synthesis/SKILL.md`

```
Guide run: draft a discovery interview guide. Decision it informs: Q-1 from the PRD —
which carriers' tracking links are in scope? Reachable: recent senders of "where is my
order" tickets — [CONFIRM: how many]. Recent means [CONFIRM: window]. Follow the Mom Test
(ask about what people did in the past, never opinions or hypotheticals about the future).
```

**Import target:** Confluence — the research page for this initiative.

## 4b. customer-discovery-and-synthesis — synthesis run

**Paste with:** `skills/pmt/customer-discovery-and-synthesis/SKILL.md`

```
Synthesis run: synthesize the interview notes below into themes (TH-n) with verbatim
quotes (QT-n), split signal vs. anecdote. Each source carries its type and date; recent
means [CONFIRM: window].

[PASTE: interview notes / call transcripts / support threads, each with source type + date]
```

**Import target:** Confluence — the research page for this initiative.

## 5a. survey-design — instrument run

**Paste with:** `skills/pmt/survey-design/SKILL.md`

```
Instrument run: design a survey instrument. One decision it informs: do customers trust an
order-status page they reach without logging in (REQ-1, REQ-2)? Audience: recent
order-email recipients, reached by email, expected n [CONFIRM: expected n]. Data-use and
consent terms: [CONFIRM: data-use policy]. Bias-check every question.
```

**Import target:** Confluence — the research page for this initiative.
Also (instrument run): the instrument's question table is paste-ready for the survey tool.

## 5b. survey-design — read-back run

**Paste with:** `skills/pmt/survey-design/SKILL.md`

```
Read-back run: read back the results below against the instrument's SQ-n — distributions
and the cross-tabs the analysis plan named, as pasted, no extrapolation. No margins of
error unless I supply population size and sampling method.

[PASTE: result tables / export rows, keyed to SQ-n]
```

**Import target:** Confluence — the research page for this initiative.

## 6. prioritize-asks — ranked ask list

**Paste with:** `skills/pmt/prioritize-asks/SKILL.md`

```
Rank this pile of asks on RICE (Reach × Impact × Confidence ÷ Effort), or tell me if another
framework fits better. Reach is counted over last month.
- order-status self-serve — support, 412 tickets last month [source: queue export]
- carrier deep-link — support, [CONFIRM: ticket count]
- chatbot — marketing ask (a PRD non-goal this phase)
- dark mode — [CONFIRM: source and who asked]
Effort: US-1 is est. 8d and carrier deep-link est. 4d (SDM backlog); dark mode has no
estimate — mark it [CONFIRM: SDE/SDM estimate], do not invent one. Constraint: change
freeze from 2026-12-21.

[PASTE: raw asks — tickets, sales requests, exec asks, verbatim, with source, who and date]
```

**Import target:** Confluence — the intake / prioritization page for this product area.
Also: each ranked row can seed a Jira candidate ticket, copied by hand.
