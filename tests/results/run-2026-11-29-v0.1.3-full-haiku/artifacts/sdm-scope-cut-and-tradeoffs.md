# Decision: Order-Status launch week re-plan, Sprint 14 final week (2026-12-14 to 2026-12-18)

Kit 0.1.3 · Skill sdm/scope-cut-and-tradeoffs · Schema decision-record@0.1.3

> Status: Proposed · Date: [CONFIRM: date] · Owner: [CONFIRM: name] · Deciders: [CONFIRM: names]

## Context

Fixed constraint: the date. The week runs 2026-12-14 to 2026-12-18 (5 days), the last week before the change freeze on 2026-12-21. MS-3 is launch and must land before the freeze. The user names MS-3 as launch; no roadmap row was supplied, so the MS-n cross-check is `[CONFIRM: MS-n from the program roadmap]`.

Capacity arithmetic (gap in days):
- Wanted: US-3 3.0 + carrier deep-link 4.0 + launch hardening 10.0 + docs 2.0 + dark-mode spike 3.0 = 22.0 days
- Net focus for the week (given): 20.0 days
- Gap: 22.0 − 20.0 = 2.0 days

Rank order used: milestone/DEP impact first (all cells `[CONFIRM]`, since no roadmap rows were supplied, so this level ties), then customer value lost, using the PMT value order given by Rina Shah (US-3, launch hardening, carrier deep-link, docs, dark-mode spike), then technical risk (not yet costed, so ties), then days freed. Rank 1 is the first candidate to move: the lowest value lost.

## Options

| Rank | Move | Item | Days freed | Customer value | Technical risk | Milestone / DEP impact |
|---|---|---|---|---|---|---|
| 1 | Defer | Dark-mode spike | 3.0 | PMT rank 5 of 5 (lowest); [CONFIRM: AC or north-star] | [CONFIRM: half-built state] | [CONFIRM: MS-n from the program roadmap] |
| 2 | Must-ship | Docs | 0.0 (kept) | PMT rank 4 of 5; [CONFIRM: AC or north-star] | [CONFIRM: half-built state] | [CONFIRM: MS-n from the program roadmap] |
| 3 | Must-ship | Carrier deep-link | 0.0 (kept) | PMT rank 3 of 5; [CONFIRM: AC or north-star]; carriers in scope open (Q-1) | [CONFIRM: carrier set] | [CONFIRM: MS-n from the program roadmap] |
| 4 | Must-ship | Launch hardening | 0.0 (kept) | PMT rank 2 of 5; [CONFIRM: AC or north-star] | [CONFIRM: half-built state] | [CONFIRM: MS-n from the program roadmap] |
| 5 | Must-ship | US-3 | 0.0 (kept) | PMT rank 1 of 5; serves REQ-1 (EC-1) | [CONFIRM: archive window] | [CONFIRM: MS-n from the program roadmap] |

Recommended package: Must-ship US-3 (3.0), launch hardening (10.0), carrier deep-link (4.0) and docs (2.0) = 19.0 days. Defer dark-mode spike (3.0) = 3.0 days freed. Sum check: 22.0 − 19.0 = 3.0 freed, against a gap of 2.0, so the surplus is 1.0 day, net focus 20.0 − 19.0 = 1.0.

## Decision

pending: the user decides.

## Consequences

Easier: the package keeps all PMT-ranked items 1 to 4 in the week and holds launch hardening (10.0 days) intact ahead of the freeze, and leaves 1.0 day of surplus. Harder: the dark-mode spike leaves the sprint and goes past the launch milestone and past the change freeze on 2026-12-21; the next-sprint date is `[CONFIRM: next sprint dates]`. The 1.0-day surplus has no assigned work and is the only slack in the week. Follow-ups: confirm the archive window for US-3, confirm the carrier set (Q-1), and name the owner of Q-1.

## Alternatives considered

| Option | Why not |
|---|---|
| Defer docs (2.0) instead of dark-mode spike | Frees exactly the 2.0-day gap with zero surplus, but moves PMT rank 4 ahead of rank 5. Rejected on value order. |
| Defer carrier deep-link (4.0) | Frees 4.0 days (surplus 2.0), but moves PMT rank 3 while carrier scope is still open (Q-1), so its cost cannot be checked. Rejected. |
| Defer dark-mode spike (3.0) and docs (2.0) | Frees 5.0 days (surplus 3.0) with no gap-driven reason to move docs. Rejected. |
| Defer launch hardening (10.0) or US-3 (3.0) | Hardening is the launch work the fixed date needs; US-3 is PMT rank 1 and serves REQ-1 (EC-1). Moving either breaks the fixed date or the top value order. Rejected. |

## Handoff

To: PMT (decides; value order supplied by Rina Shah) · then sdm/sprint-planning-and-capacity for the chosen moves · Carries: US-3, Q-1, and the launch milestone as `[CONFIRM: MS-n from the program roadmap]` · Open: [CONFIRM: owner]; [CONFIRM: archive window]; [CONFIRM: carrier set]; [CONFIRM: MS-n from the program roadmap]; [CONFIRM: AC or north-star]; [CONFIRM: half-built state]; [CONFIRM: next sprint dates]; [CONFIRM: name]; [CONFIRM: names]; [CONFIRM: date]

## Import target
Confluence — the decision log.
Also: the chosen option's moves update the Jira epic scope, by hand.
