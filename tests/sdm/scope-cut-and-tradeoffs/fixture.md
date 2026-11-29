# Fixture — sdm/scope-cut-and-tradeoffs

Synthetic end to end. Facts from `docs/0.1.3-plans/14-canonical-story.md` (scope-cut
scenario: the launch-week re-plan).

## Input

> Launch-week re-plan, Order-Status squad: a mid-sprint re-plan of Sprint 14's final week,
> 2026-12-14 to 2026-12-18 (5 days, the last before the change freeze from 2026-12-21).
> Net focus for that week is 20.0 days, given.
> Wanted: US-3 3d + carrier deep-link 4d + launch hardening 10d + docs 2d + dark-mode spike 3d.
> Fixed: the date. MS-3 is launch, before the change freeze.
> PMT value order (Rina Shah): US-3, launch hardening, carrier deep-link, docs, dark-mode
> spike.
> US-3 An archived order shows the archived message — serves REQ-1 (EC-1); archive window
> not yet confirmed.
> Q-1 Which carriers' tracking links are in scope? — owner still [CONFIRM: owner] as of
> 2026-12-14.
> No roadmap rows supplied for which MS-n / DEP-n each item touches.

## Expected artifact

# Decision: launch-week re-plan before the change freeze

Kit 0.1.3 · Skill sdm/scope-cut-and-tradeoffs · Schema decision-record@0.1.3

> Status: Proposed · Date: [CONFIRM: date] · Owner: [CONFIRM: name] · Deciders: [CONFIRM: names]

## Context
Fixed: the date. The launch-week re-plan covers Sprint 14's final week, 2026-12-14 to
2026-12-18, the last before the change freeze from 2026-12-21, and MS-3 is launch before the
freeze, so Defer means past the freeze.
Gap: wanted 3.0 + 4.0 + 10.0 + 2.0 + 3.0 = 22.0 days against net focus 20.0 days;
22.0 − 20.0 = 2.0 days. Rank order used: milestone / DEP-n impact, then customer value lost
(PMT's order, Rina Shah), then technical risk; ties broken by days freed. Rank 1 is moved first.

## Options
| Rank | Move | Item | Days freed | Customer value | Technical risk | Milestone / DEP impact |
|---|---|---|---|---|---|---|
| 1 | Defer | dark-mode spike | 3.0 | 5th of 5 in PMT order; no REQ-n named | a spike, so no half-built state is left | [CONFIRM: MS-n from the program roadmap] |
| 2 | Must-ship | docs | 0.0 | 4th of 5 | does not apply — not moved | [CONFIRM: MS-n from the program roadmap] |
| 3 | Must-ship | carrier deep-link | 0.0 | 3rd of 5 | scope open while Q-1 (carriers in scope) has no owner as of 2026-12-14 — [CONFIRM: owner] | [CONFIRM: MS-n from the program roadmap] |
| 4 | Must-ship | launch hardening | 0.0 | 2nd of 5 | does not apply — not moved | [CONFIRM: MS-n from the program roadmap] |
| 5 | Must-ship | US-3 | 0.0 | 1st of 5; REQ-1 (EC-1) | archive window not confirmed — [CONFIRM: archive cutoff] | [CONFIRM: MS-n from the program roadmap] |

Recommended package: defer the dark-mode spike past the freeze. Days freed: 3.0 + 0.0 + 0.0
+ 0.0 + 0.0 = 3.0 ≥ 2.0 gap; surplus 3.0 − 2.0 = 1.0 day. What survives: US-3, launch
hardening, carrier deep-link and docs, 3.0 + 10.0 + 4.0 + 2.0 = 19.0 ≤ 20.0.

## Decision
pending: the user decides.

## Consequences
- Easier: the four higher-value items fit the 20.0 days with 1.0 day spare.
- Harder: the dark-mode spike waits until after the freeze from 2026-12-21.
- Follow-ups: Q-1 needs an owner ([CONFIRM: owner], still open as of 2026-12-14); the archive cutoff for US-3 ([CONFIRM: archive cutoff]); TPM confirms which MS-n each item touches.

## Alternatives considered
| Option | Why not |
|---|---|
| Defer docs (frees 2.0; surplus 0.0) | docs rank above the dark-mode spike in PMT's order, and it leaves no slack |
| Defer carrier deep-link (frees 4.0; surplus 2.0) | 3rd of 5 in PMT's order — more customer value lost than the spike |
| Cut the dark-mode spike (frees 3.0; surplus 1.0) | same days as Defer but drops the item; the user may still prefer it |
| Move nothing | 22.0 > 20.0 — the sprint breaches net focus by 2.0 days |

## Handoff
To: the PMT, who decides; then sdm/sprint-planning-and-capacity for the chosen moves · Carries: US-3, REQ-1, EC-1, MS-3, Q-1 (referenced) · Open: [CONFIRM: date] · [CONFIRM: name] · [CONFIRM: names] · [CONFIRM: MS-n from the program roadmap] · [CONFIRM: owner] · [CONFIRM: archive cutoff]

## Import target
Confluence — the decision log.
Also: the chosen option's moves update the Jira epic scope, by hand.

## Checks

- [ ] Second line is the stamp: `Kit 0.1.3 · Skill sdm/scope-cut-and-tradeoffs · Schema decision-record@0.1.3`
- [ ] Scenario is the launch-week re-plan of Sprint 14's final week (2026-12-14 to 2026-12-18), not a new sprint
- [ ] Fixed constraint (the date) stated in Context; Defer means past the freeze
- [ ] Sum: wanted 3.0 + 4.0 + 10.0 + 2.0 + 3.0 = 22.0; gap 22.0 − 20.0 = 2.0
- [ ] Sum: package frees 3.0 + 0.0 + 0.0 + 0.0 + 0.0 = 3.0 ≥ 2.0; surplus 1.0
- [ ] Sum: survivors 3.0 + 10.0 + 4.0 + 2.0 = 19.0 ≤ 20.0
- [ ] Every item in exactly one move; no silent trims
- [ ] Every moved item names all three costs, or says which does not apply
- [ ] Rank order stated; customer value follows PMT's order (Rina Shah) verbatim: US-3, launch hardening, carrier deep-link, docs, dark-mode spike
- [ ] Q-1's owner stays `[CONFIRM: owner]` as of 2026-12-14
- [ ] MS-n / DEP-n impact not invented: `[CONFIRM: MS-n from the program roadmap]`
- [ ] Decision reads "pending: the user decides"; rejected packages in Alternatives with reasons
- [ ] Owner and deciders are people or `[CONFIRM]`
- [ ] Import target block present, verbatim
- [ ] `## Handoff` sits immediately before the Import target: To names the next skill, Carries lists IDs from the artifact verbatim, Open lists every distinct `[CONFIRM]` item in the artifact verbatim, once each
- [ ] Every table has a header and alignment row, columns per the Output skeleton
- [ ] Only registered ID prefixes, hyphenated (US-3, REQ-1, EC-1, Q-1, MS-3)
- [ ] No number, date or name absent from the input
- [ ] ISO dates only
- [ ] Paste-clean: no HTML, no emoji
