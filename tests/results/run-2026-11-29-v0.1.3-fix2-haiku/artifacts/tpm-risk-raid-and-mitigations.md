# RAID — order-status self-service, Meridian Outfitters

Kit 0.1.3 · Skill tpm/risk-raid-and-mitigations · Schema raid-log@0.1.3

## Risks
| ID | Risk | Likelihood | Impact | Score | Early-warning signal | Mitigation | Fallback | Owner | Status | Raised | Review by |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R-2 | DEP-2 not started | H | H | 9 | template slot not booked by 2026-12-09 | [CONFIRM: mitigation] | [CONFIRM: fallback] | Lee Park | open | [CONFIRM: date] | [CONFIRM: date] |
| R-1 | Checkout slips MS-1 | M | H | 6 | no event schema agreed by 2026-11-30 | [CONFIRM: mitigation] | [CONFIRM: fallback] | Dana Ruiz | open | [CONFIRM: date] | [CONFIRM: date] |

## Assumptions
| ID | Assumption | If wrong | Verifier | Method | By |
|---|---|---|---|---|---|
| A-1 | Migration 0431 is reversible | Design rollback step 2 ("Reverse migration 0431.") does not hold; [CONFIRM: wider impact] | engineer C [CONFIRM: owner name] | verified by engineer C on staging | 2026-12-08 |

## Issues
| ID | Issue | Impact | Owner | Next action | By |
|---|---|---|---|---|---|
| I-1 | Q-1 "Which carriers' tracking links are in scope?" has no owner | [CONFIRM: impact] | Rina Shah | Rina Shah to assign an owner for Q-1 | 2026-12-03 |

## Dependencies
| DEP-n (from the roadmap) | Depends on | Owning team | Status |
|---|---|---|---|
| DEP-1 | Order-status events (blocks MS-2) | Checkout | in-conversation |
| DEP-2 | Email template slot (blocks MS-3) | Notifications | not-started |

Proposed for the roadmap: Purge of the order-status cache (design rollback step 3; cache name [CONFIRM: cache name]; owning team [CONFIRM: owning team]). Unnumbered; `program-roadmap-and-deps` mints its DEP-n.

## Handoff
To: tpm/program-status-review (top risks) · Carries: R-2, R-1, A-1, I-1, DEP-1, DEP-2 · Open: [CONFIRM: R-2 mitigation]; [CONFIRM: R-2 fallback]; [CONFIRM: R-1 mitigation]; [CONFIRM: R-1 fallback]; [CONFIRM: R-1 status of event schema as of 2026-12-01, since its signal date 2026-11-30 has passed]; [CONFIRM: R-1 and R-2 raised dates]; [CONFIRM: R-1 and R-2 review-by dates]; [CONFIRM: A-1 wider impact]; [CONFIRM: A-1 verifier name]; [CONFIRM: I-1 impact]; [CONFIRM: cache name]; [CONFIRM: owning team for the cache purge]

## Import target
Confluence — the program RAID page.
