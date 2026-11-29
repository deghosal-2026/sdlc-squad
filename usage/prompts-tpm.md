# Prompt book — TPM (Technical Program Manager)

**Load first (every session):** `sdlc-squad prompt --role tpm --skill <skill> | pbcopy`, then
paste once. By hand: `shared/system-conventions.md` → `shared/glossary-and-org.md`
(your `my-org.md` in place of the template glossary) → `roles/tpm.md` → the skill's
`SKILL.md` → its bound schema, if its frontmatter names one. Or paste the one bundle
`usage/bundles/tpm-<skill>.md` (pip users: bundles ship pre-built; `make bundles` is for clones).
**Redact personal data before pasting anything.** Every prompt below is a sample — swap in
your real facts; anything you leave out comes back as `[CONFIRM: ...]`, never invented.
The example company (Meridian Outfitters) and every fact here are fictional, taken from the
kit's canonical story ([`../docs/0.1.3-plans/14-canonical-story.md`](https://github.com/deghosal-2026/sdlc-squad/blob/main/docs/0.1.3-plans/14-canonical-story.md)).

## 1. program-roadmap-and-deps — milestones + dependency graph

**Paste with:** `skills/tpm/program-roadmap-and-deps/SKILL.md`

```
Build the program plan for the accepted order-status PRD (REQ-1, REQ-2). Teams: Checkout
owns order events, Notifications owns email templates, the Order-Status squad builds the
feature. Moves: Checkout emits order-status events (date [CONFIRM: date from Checkout]);
the guest email carries a status link (date [CONFIRM: date from Notifications]); launch
before the change freeze from 2026-12-21. Dependencies: status events from Checkout
(in-conversation), an email template slot from Notifications (not-started). Owners by
name: [CONFIRM: owner] per move. Mint the MS-n and DEP-n here. Show slack per link (only
from supplied dates); name the critical path end to end; flag zero-slack and
unknown-slack links. Carry the top risks by their RAID R-n — R-1, Checkout slips MS-1.

[PASTE: the PRD / team commitments you already have / the RAID log, if one exists]
```

**Import target:** Confluence — the program page.
Also: each Dependencies row becomes a Jira issue link on the epics, by hand.

## 2. risk-raid-and-mitigations — RAID log

**Paste with:** `skills/tpm/risk-raid-and-mitigations/SKILL.md`

```
Draft a RAID log for this program, from the roadmap pasted below (MS-1..MS-3, DEP-1,
DEP-2). Known worry: Checkout slips MS-1 — early-warning signal: no event schema agreed
by [CONFIRM: date]. Assumption the plan rests on: Notifications can give the email
template slot (DEP-2, not-started) before the freeze from 2026-12-21 — not yet checked.
Open issue: Q-1 (which carriers' tracking links are in scope?) has no owner. Owners by
name: [CONFIRM: owner] for each. Every risk needs an early-warning signal, a mitigation,
AND a fallback. Turn any standup escalations pasted below into R-n here.

[PASTE: the program roadmap / prior RAID entries / standup escalations (RAID candidates)]
```

**Import target:** Confluence — the program RAID page.

## 3. release-readiness-check — go/no-go checklist

**Paste with:** `skills/tpm/release-readiness-check/SKILL.md`

```
Run the go/no-go checklist for the order-status launch (MS-3, before the change freeze
from 2026-12-21). Flag: order_status_self_serve, default off; ramp
[CONFIRM: ramp percentages]. Migration 0431, reversible, runs pre-deploy. The design's
rollback, verbatim: 1. Flag order_status_self_serve off. 2. Reverse migration 0431.
3. Purge the status cache ([CONFIRM: cache name]). It does not undo: status emails already
sent. Dashboards and alerts: [CONFIRM: monitoring state]. Smoke and both-flag-states
evidence: the test plan's TC-n, pasted below. Sign-offs: PMT, SDM, SDE —
[CONFIRM: names], due by 2026-12-18. Name the last safe abort moment and who calls it.

[PASTE: design §Rollback + §Observability / test plan (TC-n) / PR plan + deploy plan /
success-metrics block (M-1)]
```

**Import target:** Confluence — the launch doc.
Also: the decision line and open blockers are copied to the Jira release ticket.

## 4. program-status-review — R/Y/G status of all items (bi-weekly/monthly)

**Paste with:** `skills/tpm/program-status-review/SKILL.md`

```
Produce the program status report for the review on 2026-12-18. Cadence: bi-weekly. This
is the first review — no prior report. Report against: G-1 (cut order-status tickets,
from 412/month) and the milestones MS-1, MS-2, MS-3 (launch before the freeze from
2026-12-21). Evidence, all dated before the review: the Jira export (taken
[CONFIRM: export date, before 2026-12-18]); the program roadmap — DEP-1 status events
in-conversation, DEP-2 email template slot not-started, MS-1 and MS-2 dates still
[CONFIRM]; the Sprint 14 plan of 2026-12-07 — US-1 committed; the RAID log — R-1, Checkout
slips MS-1. No status without its evidence; every ask needs an owner ([CONFIRM: owner]
if unknown) and a by-when. Decisions already queued: [CONFIRM: decisions + owners].

[PASTE: Jira milestones/epics export + RAID changes since the roadmap]
```

**Import target:** Confluence — the program status page; the review itself runs from it.
