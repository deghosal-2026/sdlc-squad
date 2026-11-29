# RAID — order-status self-service (Meridian Outfitters)
Kit 0.1.3 · Skill tpm/risk-raid-and-mitigations · Schema raid-log@0.1.3

## Risks
| ID | Risk | Likelihood | Impact | Score | Early-warning signal | Mitigation | Fallback | Owner | Status | Raised | Review by |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R-2 | DEP-2 not started: email template slot from Notifications, blocks MS-3 | H | H | 9 | Template slot not booked by 2026-12-09 | [CONFIRM: mitigation] | [CONFIRM: fallback] | [CONFIRM: owner] (mitigation owner: Lee Park) | open | [CONFIRM: date] | [CONFIRM: date] |
| R-1 | Checkout slips MS-1 (order-status events, target 2026-12-04) | M | H | 6 | No event schema agreed by 2026-11-30 | [CONFIRM: mitigation] | [CONFIRM: fallback] | [CONFIRM: owner] (mitigation owner: Dana Ruiz) | open | [CONFIRM: date] | [CONFIRM: date] |

## Assumptions
| ID | Assumption | If wrong | Verifier | Method | By |
|---|---|---|---|---|---|
| A-1 | Migration 0431 is reversible | [CONFIRM: impact] (design rollback step 2, "Reverse migration 0431", depends on it) | [CONFIRM: owner] (engineer C, full name not given) | Verified by engineer C on staging | 2026-12-08 |

## Issues
| ID | Issue | Impact | Owner | Next action | By |
|---|---|---|---|---|---|
| I-1 | Q-1 "Which carriers' tracking links are in scope?" has no owner | [CONFIRM: impact] | [CONFIRM: owner] | Rina Shah to assign an owner | 2026-12-03 |

## Dependencies
| DEP-n (from the roadmap) | Depends on | Owning team | Status |
|---|---|---|---|
| DEP-1 | Checkout emits order-status events; blocks MS-2 | Checkout | in-conversation |
| DEP-2 | Email template slot; blocks MS-3 | Notifications | not-started |

Proposed for the roadmap: Owning team for the status-cache purge in design rollback step 3 ("Purge the status cache (`[CONFIRM: cache name]`)"); no team is named for the cache. Unnumbered; `program-roadmap-and-deps` mints its DEP-n.

## Handoff
To: tpm/program-status-review (top risks) · Carries: R-2, R-1, A-1, I-1, DEP-1, DEP-2 · Open: [CONFIRM items, blocking first]: cache name and owning team for rollback step 3; owner for I-1 (Rina Shah to assign by 2026-12-03); owners for R-1, R-2 and A-1; impact for A-1 and I-1; mitigation and fallback for R-1 and R-2; raised and review-by dates for all rows.

## Import target
Confluence — the program RAID page.
