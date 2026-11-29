# Fixture — tpm/risk-raid-and-mitigations

Synthetic end to end. Facts from `docs/0.1.3-plans/14-canonical-story.md` (Program and Design
facts, Supporting evidence: RAID 2026-12-01).

## Input

> Program: order-status self-service, Meridian Outfitters. Program owner: Sam Ortiz (TPM).
> RAID last updated 2026-12-01.
> Roadmap paste: MS-1 Checkout emits order-status events, target 2026-12-04. MS-3 launch,
> target 2026-12-18, before the change freeze from 2026-12-21. DEP-1 status events, owning
> team Checkout, blocks MS-2, in-conversation. DEP-2 email template slot, owning team
> Notifications, blocks MS-3, not-started.
> RAID entries:
> R-1 Checkout slips MS-1 — likelihood M, impact H; mitigation owner Dana Ruiz; signal: no
> event schema agreed by 2026-11-30.
> R-2 DEP-2 not started — likelihood H, impact H; mitigation owner Lee Park; signal: template
> slot not booked by 2026-12-09.
> A-1 migration 0431 is reversible — verified by engineer C on staging, by 2026-12-08. Design
> rollback step 2 is "Reverse migration 0431."
> I-1 Q-1 "Which carriers' tracking links are in scope?" has no owner — next action:
> Rina Shah to assign one by 2026-12-03.
> Design rollback step 3: "Purge the status cache (`[CONFIRM: cache name]`)." No team named
> for the cache.
> Every RAID row is status open as of 2026-12-01.
> No mitigation or fallback text, raised dates or review-by dates recorded.

## Expected artifact

# RAID — order-status self-service

Kit 0.1.3 · Skill tpm/risk-raid-and-mitigations · Schema raid-log@0.1.3

## Risks
| ID | Risk | Likelihood | Impact | Score | Early-warning signal | Mitigation | Fallback | Owner | Status | Raised | Review by |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R-2 | DEP-2 not started; blocks MS-3 (2026-12-18) | H | H | 9 (3 × 3) | Template slot not booked by 2026-12-09 | [CONFIRM: mitigation] | [CONFIRM: fallback] | Lee Park | open | [CONFIRM: date] | [CONFIRM: date] |
| R-1 | Checkout slips MS-1 (2026-12-04) | M | H | 6 (2 × 3) | No event schema agreed by 2026-11-30 | [CONFIRM: mitigation] | [CONFIRM: fallback] | Dana Ruiz | open | [CONFIRM: date] | [CONFIRM: date] |

Sorted by score: R-2 (9) above R-1 (6); no tie, so Review by does not decide the order.

## Assumptions
| ID | Assumption | If wrong | Verifier | Method | By |
|---|---|---|---|---|---|
| A-1 | Migration 0431 is reversible | Rollback step 2, "Reverse migration 0431.", fails | Engineer C | On staging | 2026-12-08 |

## Issues
| ID | Issue | Impact | Owner | Next action | By |
|---|---|---|---|---|---|
| I-1 | Q-1 "Which carriers' tracking links are in scope?" has no owner | No one owns answering Q-1; further impact [CONFIRM: impact] | Rina Shah | Assign an owner to Q-1 | 2026-12-03 |

## Dependencies
| DEP-n (from the roadmap) | Depends on | Owning team | Status |
|---|---|---|---|
| DEP-1 | Status events | Checkout | in-conversation |
| DEP-2 | Email template slot | Notifications | not-started |

Proposed for the roadmap: status cache purge for rollback step 3 — cache [CONFIRM: cache name], owning team [CONFIRM: team], needed by [CONFIRM: date]; unnumbered, `program-roadmap-and-deps` mints its DEP-n.

## Handoff
To: tpm/program-status-review (top risks) · Carries: R-2, DEP-2, R-1, A-1, I-1, DEP-1 · Open: [CONFIRM: mitigation] · [CONFIRM: fallback] · [CONFIRM: date] · [CONFIRM: impact] · [CONFIRM: cache name] · [CONFIRM: team]

## Import target
Confluence — the program RAID page.

## Checks

- [ ] Second line is the stamp: `Kit 0.1.3 · Skill tpm/risk-raid-and-mitigations · Schema raid-log@0.1.3`
- [ ] Four tables (Risks, Assumptions, Issues, Dependencies) plus the "Proposed for the roadmap" line
- [ ] IDs R-1, R-2, A-1, I-1 kept from the RAID entries, never re-numbered
- [ ] A two-nature item split: DEP-2 stays in Dependencies; its slip risk is R-2
- [ ] Scores on H = 3, M = 2, L = 1: R-2 = 3 × 3 = 9; R-1 = 2 × 3 = 6
- [ ] Risks sorted by score descending (R-2, then R-1); ties would go to the earliest Review by
- [ ] Every risk row has likelihood, impact, score, signal, mitigation, fallback, owner, status, raised and review-by (or `[CONFIRM]`)
- [ ] Mitigation and fallback both present on every risk, `[CONFIRM]` where the RAID gave none
- [ ] No rating defended with adjectives
- [ ] Every assumption has what breaks, a verifier, a method and a by-when
- [ ] Every issue has impact, owner, next action and by-when; I-1's impact states only the input fact (Q-1 has no owner), the rest `[CONFIRM: impact]`
- [ ] Status "open" on every risk row, from the input (every RAID row open as of 2026-12-01)
- [ ] DEP-1 and DEP-2 referenced verbatim from the roadmap; the new dependency is a proposal, no DEP-n minted here
- [ ] Owners are people (Lee Park, Dana Ruiz, Engineer C, Rina Shah) or `[CONFIRM: owner]`, never team names or "the team"
- [ ] `## Handoff` sits immediately before the Import target: To names the next skill, Carries lists IDs from the artifact verbatim, Open lists every distinct `[CONFIRM]` item in the artifact verbatim, once each
- [ ] Import target block present, verbatim
- [ ] Every table has a header and alignment row, columns per the Output skeleton
- [ ] Only registered ID prefixes, hyphenated (MS-1, MS-3, DEP-1, DEP-2, R-1, R-2, A-1, I-1, Q-1)
- [ ] No number, date or name absent from the input
- [ ] ISO dates only
- [ ] Paste-clean: no HTML, no emoji
