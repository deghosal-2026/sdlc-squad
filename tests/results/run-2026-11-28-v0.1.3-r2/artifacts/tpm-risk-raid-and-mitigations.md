# RAID — order-status self-service

## Risks
| ID | Risk | Likelihood | Impact | Score | Early-warning signal | Mitigation | Fallback | Owner | Status | Raised | Review by |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R-2 | DEP-2 not started | H | H | 9 | Template slot not booked by 2026-12-09 | [CONFIRM: mitigation] | [CONFIRM: fallback] | Lee Park | open | [CONFIRM: date] | [CONFIRM: date] |
| R-1 | Checkout slips MS-1 | M | H | 6 | No event schema agreed by 2026-11-30 [CONFIRM: has this signal fired? Its date is before the 2026-12-01 update] | [CONFIRM: mitigation] | [CONFIRM: fallback] | Dana Ruiz | open | [CONFIRM: date] | [CONFIRM: date] |

## Assumptions
| ID | Assumption | If wrong | Verifier | Method | By |
|---|---|---|---|---|---|
| A-1 | Migration 0431 is reversible | Design rollback step 2, "Reverse migration 0431.", cannot run as written | [CONFIRM: owner — input names "engineer C"] | Verify on staging | 2026-12-08 |

## Issues
| ID | Issue | Impact | Owner | Next action | By |
|---|---|---|---|---|---|
| I-1 | Q-1 "Which carriers' tracking links are in scope?" has no owner | [CONFIRM: impact] | Rina Shah | Assign an owner to Q-1 | 2026-12-03 |

## Dependencies
| DEP-n (from the roadmap) | Depends on | Owning team | Status |
|---|---|---|---|
| DEP-1 | Status events (blocks MS-2) | Checkout | in-conversation |
| DEP-2 | Email template slot (blocks MS-3) | Notifications | not-started |

Proposed for the roadmap: the status cache purged in design rollback step 3 ("Purge the status cache (`[CONFIRM: cache name]`).") has no owning team named — unnumbered; `program-roadmap-and-deps` mints its DEP-n if the cache sits with a team outside the program; owning team [CONFIRM: team]; cache name stays [CONFIRM: cache name] for the design to fill.

## Import target

Confluence — the program RAID page.
