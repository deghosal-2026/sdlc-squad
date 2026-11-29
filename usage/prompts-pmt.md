# Prompt book — PMT (Product Manager, Technical)

**Load first (every session):** `shared/system-conventions.md` → `shared/glossary-and-org.md`
(fill your org slots) → `roles/pmt.md` → the skill's `SKILL.md`. Or paste the one generated
bundle `usage/bundles/pmt-<skill>.md` (regenerate with `make bundles`).
**Redact personal data before pasting anything.** Every prompt below is a sample — swap in
your real facts; anything you leave out comes back as `[CONFIRM: ...]`, never invented.
The example company (Meridian Outfitters) is fictional.

## 1. draft-prd — Confluence-ready PRD

**Paste with:** `skills/pmt/draft-prd/SKILL.md`

```
Draft a PRD for this. Problem: support gets ~412 "where is my order?" tickets a month
(queue export pasted below); 65% of tracking-page visits are logged-out. Target users:
guests mid-order. Outcome wanted: cut order-status support load. Constraints: launch
before the Dec-15 freeze. Known non-goal candidates: a chatbot (marketing ask).

[PASTE: ticket export rows / customer quotes / research notes]
```

**Import target:** Confluence — the PRD page for the initiative.

## 2. slice-mvp-and-stories — epic + vertical stories

**Paste with:** `skills/pmt/slice-mvp-and-stories/SKILL.md`

```
Slice the attached PRD into an epic + vertically sliced stories. Estimate scale:
T-shirt (S=2d, M=5d, L=10d, one engineer). Dependencies: guest status events come
from the Checkout team; email template from Notifications. Order the stories so the
riskiest assumption ships first.

[PASTE: the accepted PRD]
```

**Import target:** Jira — choose **one** per run: CSV bulk import of the Stories table, **or**
per-ticket paste of each story block. Never both.

## 3. define-success-metrics — north star + guardrails

**Paste with:** `skills/pmt/define-success-metrics/SKILL.md`

```
Define success metrics for the order-status PRD. Goal G-1: order-status tickets −50%
in 2 months (baseline 412/mo). Dashboards we already have: support queue volume, web
latency. Guardrail concern: tracking p95 latency must not degrade.

[PASTE: PRD §Rollout & metrics / current dashboard names]
```

**Import target:** Confluence — the PRD page, as its §Rollout & metrics section.

## 4a. customer-discovery-and-synthesis — guide run

**Paste with:** `skills/pmt/customer-discovery-and-synthesis/SKILL.md`

```
Guide run: draft a discovery interview guide. Decision it informs: should v1 include
live carrier chat? Reachable: 5 recent order-status ticket submitters. Mom Test rules —
past behavior only, no hypotheticals.
```

**Import target:** Confluence — the research page for this initiative.

## 4b. customer-discovery-and-synthesis — synthesis run

**Paste with:** `skills/pmt/customer-discovery-and-synthesis/SKILL.md`

```
Synthesis run: synthesize these 5 interview notes into themes with verbatim quotes,
split signal vs. anecdote.

[PASTE: interview notes / call transcripts / support threads]
```

**Import target:** Confluence — the research page for this initiative.

## 5a. survey-design — instrument run

**Paste with:** `skills/pmt/survey-design/SKILL.md`

```
Instrument run: design a survey instrument. One objective: do guest users trust an
unauthenticated status page? Audience: recent order-email recipients, expected n≈200.
Bias-check every question.
```

**Import target:** Confluence — the research page for this initiative.
Also (instrument run): the instrument's question table is paste-ready for the survey tool.

## 5b. survey-design — read-back run

**Paste with:** `skills/pmt/survey-design/SKILL.md`

```
Read-back run: read back these results against the instrument's SQ-n — distributions
and the cross-tabs the analysis plan named, as pasted, no extrapolation.

[PASTE: result tables / export rows]
```

**Import target:** Confluence — the research page for this initiative.

## 6. prioritize-asks — ranked ask list

**Paste with:** `skills/pmt/prioritize-asks/SKILL.md`

```
Rank this pile of asks on RICE (or tell me if another framework fits better):
- order-status self-serve (support paste, ~412 tickets/mo)
- carrier deep-link (support paste, 3 tickets)
- chatbot (marketing, one exec ask)
- dark mode (sales, one ask)
Reach figures from the pasted analytics where available; where not, mark CONFIRM.
Don't invent effort numbers — flag where engineering must estimate.

[PASTE: raw asks — tickets, sales requests, exec asks, verbatim]
```

**Import target:** Confluence — the intake / prioritization page for this product area.
Also: each ranked row can seed a Jira candidate ticket, copied by hand.