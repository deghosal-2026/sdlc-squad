# Decision: Order-Status squad launch-week scope for Sprint 14 final week (2026-12-14 to 2026-12-18)

> Status: Proposed · Date: [CONFIRM: date] · Owner: [CONFIRM: name] · Deciders: [CONFIRM: names]

## Context

- **Fixed constraint:** the date. MS-3 is launch, before the change freeze that starts 2026-12-21. The window is the final week of Sprint 14, 2026-12-14 to 2026-12-18 (5 days). Scope bends; the date does not.
- **Capacity (given, not recomputed):** net focus for the week is 20.0 days.
- **Wanted:** US-3 3.0 + carrier deep-link 4.0 + launch hardening 10.0 + docs 2.0 + dark-mode spike 3.0 = 22.0 days.
- **Gap:** 22.0 wanted − 20.0 net focus = 2.0 days to move.
- **Value order (PMT, Rina Shah):** 1 US-3, 2 launch hardening, 3 carrier deep-link, 4 docs, 5 dark-mode spike.
- **Roadmap rows:** none supplied. Which `MS-n` / `DEP-n` each item touches is not known, so every milestone-impact cell is `[CONFIRM]`.
- **Rank order used:** milestone / DEP impact, then customer value lost, then technical risk, ties broken by days freed. Milestone impact is `[CONFIRM]` for every item, so it does not separate them; the rank below therefore rests on customer value lost (PMT's order), and is provisional until the roadmap rows arrive. Rank 1 is the item moved first; higher ranks would move next only if more days were needed.
- Defer here means past MS-3 and the change freeze, because the fixed constraint is a date.

## Options

| Rank | Move | Item | Days freed | Customer value | Technical risk | Milestone / DEP impact |
|---|---|---|---|---|---|---|
| 1 | Defer | Dark-mode spike | 3.0 | PMT value rank 5 of 5 (lowest); AC or north-star touched `[CONFIRM: AC / north-star]` | `[CONFIRM: any half-built state if the spike is paused]` | `[CONFIRM: MS-n from the program roadmap]` |
| 2 | Must-ship | Docs | 0.0 | PMT value rank 4 of 5; AC or north-star touched `[CONFIRM: AC / north-star]` | Not applicable to a must-ship (nothing moves) | `[CONFIRM: MS-n from the program roadmap]` |
| 3 | Must-ship | Carrier deep-link | 0.0 | PMT value rank 3 of 5; AC or north-star touched `[CONFIRM: AC / north-star]` | Q-1 "Which carriers' tracking links are in scope?" is open, owner `[CONFIRM: owner]` as of 2026-12-14; 4.0-day size depends on its answer `[CONFIRM: size after Q-1]` | `[CONFIRM: MS-n from the program roadmap]` |
| 4 | Must-ship | Launch hardening | 0.0 | PMT value rank 2 of 5; AC or north-star touched `[CONFIRM: AC / north-star]` | Not applicable to a must-ship (nothing moves); kept whole, no trim | `[CONFIRM: MS-n from the program roadmap]` |
| 5 | Must-ship | US-3 An archived order shows the archived message | 0.0 | PMT value rank 1 of 5; serves REQ-1 (EC-1) | Archive window not yet confirmed `[CONFIRM: archive window]` | `[CONFIRM: MS-n from the program roadmap]` |

**Recommended package:** defer the dark-mode spike past MS-3; ship the other four.

- Days freed: 3.0 (dark-mode spike) = 3.0 days, against a 2.0-day gap. Surplus 1.0 day.
- Check: must-ship 3.0 + 10.0 + 4.0 + 2.0 = 19.0 days ≤ 20.0 net focus; 20.0 − 19.0 = 1.0 day unallocated.
- Cost: the lowest-value item in PMT's order slips past the change freeze; its milestone impact is `[CONFIRM: MS-n from the program roadmap]`.
- Survives: US-3, launch hardening, carrier deep-link and docs, all at their stated sizes.

## Decision

pending: the user decides.

## Consequences

- **Easier:** the week's must-ship work (19.0 days) fits inside 20.0 days of net focus, with 1.0 day not committed to features.
- **Harder:** the dark-mode spike moves past the change freeze from 2026-12-21; when it resumes is `[CONFIRM: date]`.
- **Follow-ups:**
  - TPM confirms which `MS-n` / `DEP-n` each item touches; the rank is provisional until then, and may change if the dark-mode spike or docs feed a dependency. Owner `[CONFIRM: owner]`.
  - Q-1 needs an owner and an answer; if more carriers are in scope, the carrier deep-link's 4.0 days may grow past the 1.0-day surplus. Owner `[CONFIRM: owner]`.
  - US-3's archive window needs confirming before it is built. Owner `[CONFIRM: owner]`.
  - Use of the 1.0-day surplus (buffer, or held for Q-1 growth) is `[CONFIRM: surplus use]`.

## Alternatives considered

| Option | Why not |
|---|---|
| Cut the dark-mode spike instead of deferring it | Frees the same 3.0 days but drops the work outright; the input does not say the spike is no longer wanted, so deferring keeps the option open. The user may prefer a cut. |
| Defer docs (2.0 days) | Frees exactly the 2.0-day gap with no surplus, but docs rank 4 of 5 in PMT's order, above the dark-mode spike, so more customer value is lost. |
| Defer the carrier deep-link (4.0 days) | Frees 2.0 days of surplus, but it ranks 3 of 5 in PMT's order; more customer value lost than deferring the spike. |
| Defer docs and the dark-mode spike together (5.0 days) | Frees 3.0 days beyond the gap; moves more value than the gap requires. |
| Trim launch hardening to fit | Ranks 2 of 5 in PMT's order and any trim would be an unpriced partial cut; no trim is offered without its own sized row. |
| Commit all five items (22.0 days) | Over net focus by 2.0 days, with the date fixed; the over-commit lands as launch-week risk before the freeze. |

## Import target
Confluence — the decision log.
Also: the chosen option's moves update the Jira epic scope, by hand.
