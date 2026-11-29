# RAID — order-status self-service (Meridian Outfitters)

Kit 0.1.3 · Skill tpm/risk-raid-and-mitigations · Schema raid-log@0.1.3

## Risks
| ID | Risk | Likelihood | Impact | Score | Early-warning signal | Mitigation | Fallback | Owner | Status | Raised | Review by |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R-2 | DEP-2 not started (email template slot, owning team Notifications, blocks MS-3) | H | H | 9 | template slot not booked by 2026-12-09 | [CONFIRM: mitigation] (mitigation owner: Lee Park) | [CONFIRM: fallback] | [CONFIRM: owner] | open | [CONFIRM: date] | [CONFIRM: date] |
| R-1 | Checkout slips MS-1 (order-status events, target 2026-12-04) | M | H | 6 | no event schema agreed by 2026-11-30 | [CONFIRM: mitigation] (mitigation owner: Dana Ruiz) | [CONFIRM: fallback] | [CONFIRM: owner] | open | [CONFIRM: date] | [CONFIRM: date] |

## Assumptions
| ID | Assumption | If wrong | Verifier | Method | By |
|---|---|---|---|---|---|
| A-1 | Migration 0431 is reversible | [CONFIRM: what breaks if wrong] (design rollback step 2 is "Reverse migration 0431") | [CONFIRM: verifier name] (input names "engineer C") | Verified on staging | 2026-12-08 |

## Issues
| ID | Issue | Impact | Owner | Next action | By |
|---|---|---|---|---|---|
| I-1 | Q-1 "Which carriers' tracking links are in scope?" has no owner | [CONFIRM: impact] | [CONFIRM: owner] | Rina Shah to assign an owner for Q-1 | 2026-12-03 |

## Dependencies
| DEP-n (from the roadmap) | Depends on | Owning team | Status |
|---|---|---|---|
| DEP-1 | Checkout emits order-status events (blocks MS-2) | Checkout | in-conversation |
| DEP-2 | Email template slot (blocks MS-3) | Notifications | not-started |

Proposed for the roadmap: owning team for the status cache that design rollback step 3 purges ("Purge the status cache ([CONFIRM: cache name])"); no team is named in the input. Unnumbered; `program-roadmap-and-deps` mints its DEP-n.

## Handoff
To: tpm/program-status-review (top risks) · Carries: R-2, R-1, A-1, I-1, DEP-1, DEP-2 · Open: [CONFIRM: owner] (R-2), [CONFIRM: mitigation] (R-2), [CONFIRM: date] (R-2 review by), [CONFIRM: fallback] (R-2), [CONFIRM: date] (R-2 raised), [CONFIRM: owner] (R-1), [CONFIRM: mitigation] (R-1), [CONFIRM: fallback] (R-1), [CONFIRM: date] (R-1 raised), [CONFIRM: date] (R-1 review by), [CONFIRM: what breaks if wrong] (A-1), [CONFIRM: verifier name] (A-1), [CONFIRM: impact] (I-1), [CONFIRM: owner] (I-1), [CONFIRM: cache name] (roadmap proposal)

## Import target
Confluence — the program RAID page.
