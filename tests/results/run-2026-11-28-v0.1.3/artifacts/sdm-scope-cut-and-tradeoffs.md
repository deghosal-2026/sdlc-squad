Before the artifact: a reminder to redact any customer personal data before pasting material into a chat.

The skill asks up to three clarifying questions. You answered the first and third (the date is fixed; PMT's value order is Rina Shah's). The second is still open, so I drafted with `[CONFIRM]` marks in its place:

1. Which items have downstream dependents (`DEP-n`) or half-run migrations? No roadmap rows were supplied, so every `MS-n` / `DEP-n` cell below is `[CONFIRM]`.

I also assumed the item sizes you gave (3d, 4d, 10d, 2d, 3d) are net focus days on the same basis as the 20.0-day figure. That assumption is marked in the Context.

---

# Decision: Launch-week scope cut, Order-Status squad, Sprint 14 final week

> Status: Proposed · Date: 2026-12-14 · Owner: [CONFIRM: name] · Deciders: [CONFIRM: names]

## Context

**Fixed constraint: the date.** MS-3 is the launch and must land before the change freeze, which starts 2026-12-21. The re-plan covers Sprint 14's final week, 2026-12-14 to 2026-12-18 (5 days). Because the date is fixed, **Defer** means past MS-3, after the change freeze ends ([CONFIRM: freeze end date]).

**The gap, written out.**

- Wanted: US-3 3.0 + carrier deep-link 4.0 + launch hardening 10.0 + docs 2.0 + dark-mode spike 3.0 = **22.0 days**
- Net focus for the week: **20.0 days** (given; not recomputed here)
- Gap: 22.0 − 20.0 = **2.0 days**
- The sizes are taken as net focus days, as given: [CONFIRM: the item sizes use the same basis as the 20.0-day net focus figure]

**Rank order used.** Items are ranked by how cheap they are to move. The order follows the schema: (1) milestone / `DEP-n` impact, then (2) customer value lost, then (3) technical risk, with ties broken by (4) days freed. Rank 1 is the first item to move. Criterion 1 cannot be applied yet because no roadmap rows were supplied, so every `MS-n` / `DEP-n` cell is `[CONFIRM]`. In practice the rank rests on criterion 2, PMT's value order (Rina Shah): US-3, launch hardening, carrier deep-link, docs, dark-mode spike. The rank must be checked again once the roadmap rows are known.

**Known open inputs that affect the items.**

- US-3: the archive window is not yet confirmed.
- Q-1 "Which carriers' tracking links are in scope?" is still unanswered, and its owner is still [CONFIRM: owner] as of 2026-12-14. This affects the carrier deep-link's size and scope.

## Options

| Rank | Move | Item | Days freed | Customer value | Technical risk | Milestone / DEP impact |
|---|---|---|---|---|---|---|
| 1 | Defer | Dark-mode spike (3.0d) | 3.0 | Lowest in PMT's order (5 of 5). No AC or requirement ID supplied. | Low. A spike leaves no half-built product state and no data migration. The spike's findings arrive later. | Moves past MS-3. [CONFIRM: MS-n / DEP-n from the program roadmap; expected to be off the MS-3 path] |
| 2 | Must-ship | Docs (2.0d) | 0.0 | PMT's order 4 of 5. No AC or requirement ID supplied. | Low to build. Launching without docs is a launch-readiness risk ([CONFIRM: whether docs are on the launch checklist]). | MS-3 (launch) [CONFIRM: MS-n / DEP-n from the program roadmap] |
| 3 | Must-ship | Carrier deep-link (4.0d) | 0.0 | PMT's order 3 of 5. No AC or requirement ID supplied. | Medium. Q-1 (which carriers are in scope) is open and has no confirmed owner. If Q-1 is not answered early in the week, the 4.0d size and the scope are at risk. | MS-3 (launch) [CONFIRM: MS-n / DEP-n from the program roadmap] |
| 4 | Must-ship | Launch hardening (10.0d) | 0.0 | PMT's order 2 of 5. It protects the launch itself. | High if trimmed. Hardening that is cut short leaves launch defects for the change-freeze period, when fixes are restricted. | MS-3 (launch) [CONFIRM: MS-n / DEP-n from the program roadmap] |
| 5 | Must-ship | US-3: an archived order shows the archived message (3.0d) | 0.0 | PMT's order 1 of 5. Serves REQ-1 (EC-1). | Medium. The archive window is not yet confirmed. If it changes mid-week, US-3 may need rework. | MS-3 (launch) [CONFIRM: MS-n / DEP-n from the program roadmap] |

**Recommended package (rank 1 only):** defer the dark-mode spike past MS-3.

- Days freed: 3.0
- Gap: 2.0
- Surplus: 3.0 − 2.0 = **1.0 day**
- Remaining commitment: 3.0 + 4.0 + 10.0 + 2.0 = 19.0 days, which is within the 20.0 days of net focus
- What it costs: the lowest-value item in PMT's order, plus a delay to the spike's findings.
- What survives: US-3, launch hardening, carrier deep-link and docs, all of them whole.

## Decision

pending: the user decides.

## Consequences

**Easier:**

- The four launch items keep their full sizes, so no hardening is trimmed before the change freeze.
- The 1.0-day surplus is room to absorb the open Q-1 and US-3 archive-window inputs.

**Harder:**

- The dark-mode spike's findings arrive after the freeze. Any later dark-mode work that depends on them moves with it.

**Follow-ups:**

- Answer Q-1 and confirm its owner early in the week, because the carrier deep-link's 4.0d size depends on it. [CONFIRM: owner]
- Confirm the US-3 archive window before US-3 work starts. [CONFIRM: owner]
- Supply the program roadmap rows for each item, then check the rank again against the milestone and `DEP-n` impact. TPM moves any `MS-n` / `DEP-n`; this record only names them.
- Re-file the dark-mode spike for the first sprint after the freeze. [CONFIRM: sprint and freeze end date]
- Name a holder for the 1.0-day surplus, for example Q-1 rework or launch-hardening overflow. [CONFIRM: owner]

## Alternatives considered

| Option | Why not |
|---|---|
| Defer docs (frees 2.0d, exactly the gap, no surplus) | Docs rank above the dark-mode spike in PMT's order (4 vs 5), so this loses more value. It also leaves no margin for the open Q-1 and archive-window inputs, and launching without docs may fail a launch-readiness check ([CONFIRM: launch checklist]). |
| Cut the dark-mode spike instead of deferring it (frees 3.0d) | It frees the same 3.0d, but it drops the spike from the backlog. Deferring keeps the option open at no extra cost this week. It is a valid choice if the user no longer wants the spike. |
| Defer carrier deep-link (frees 4.0d, surplus 2.0d) | It ranks above docs and the spike in PMT's order (3 of 5). It becomes a candidate only if Q-1 cannot be answered this week. |
| Trim launch hardening by 2.0d | This is not a move on a whole item: it is the "small trim" the method rules out. Launch hardening ranks 2 of 5 and protects MS-3 directly. Cutting it short adds launch risk going into the change freeze. |
| Do nothing (commit all 22.0d) | It over-commits by 2.0 days against 20.0 days of net focus, with the date fixed. Something would slip silently, and late in the week the most likely candidate is launch hardening. |

## Import target

Confluence — the decision log.
Also: the chosen option's moves update the Jira epic scope, by hand.
