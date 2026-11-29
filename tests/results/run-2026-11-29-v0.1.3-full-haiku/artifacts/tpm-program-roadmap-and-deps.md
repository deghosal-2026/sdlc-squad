# Program plan — order-status self-service
Kit 0.1.3 · Skill tpm/program-roadmap-and-deps · Schema program-roadmap@0.1.3

> Status: Draft · Owner: Sam Ortiz · Last updated: 2026-12-01

## Milestones
| ID | Milestone | Target | Owning team | Definition of done | Source |
|---|---|---|---|---|---|
| MS-1 | Checkout emits order-status events | 2026-12-04 | Checkout | [CONFIRM: definition of done] | Input paste 2026-12-01; date from Dana Ruiz, 2026-11-27 |
| MS-2 | Guest email carries a status link | [CONFIRM: date from Notifications] | [CONFIRM: owning team] | [CONFIRM: definition of done] | Input paste 2026-12-01; no date given |
| MS-3 | Launch (before change freeze from 2026-12-21) | 2026-12-18 | Order-Status squad | [CONFIRM: definition of done] | Input paste 2026-12-01 |

## Dependencies
| ID | Depends on | Owning team | Needed by | Blocks | Status | Slack | Notes |
|---|---|---|---|---|---|---|---|
| DEP-1 | Order-status events (Checkout) | Checkout | 2026-12-07 | MS-2 | in-conversation | 3 days (needed 2026-12-07 − Checkout ready 2026-12-04) | Checkout ready date from Dana Ruiz, 2026-11-27 |
| DEP-2 | Email template slot | Notifications | 2026-12-14 | MS-3 | not-started | [CONFIRM: slack] (no Notifications ready date) | Notifications contact Lee Park. Input names MS-3 as blocked; the email work is MS-2 scope. [CONFIRM: DEP-2 blocks MS-2 or MS-3] |

## Critical path
Edges the input supplies: DEP-1 blocks MS-2; DEP-2 blocks MS-3.
Chain: [CONFIRM: edge MS-1 → DEP-1] → DEP-1 → MS-2 → [CONFIRM: edge MS-2 → MS-3] → MS-3.

- Zero-slack links: none from supplied dates. DEP-1 has 3 days of slack.
- Unknown-slack links: DEP-2 → MS-3 (no Notifications ready date, so slack is [CONFIRM: slack]). Everything downstream of MS-2 is unknown slack, because MS-2 has no target date.
- Slack to freeze: MS-3 target 2026-12-18 sits 3 days before the change freeze on 2026-12-21, computed from supplied dates. A slip in MS-3 past 2026-12-21 misses the freeze.

## Program risks
| ID | Risk | Likelihood | Impact | Owner | Early-warning signal | Mitigation | Fallback |
|---|---|---|---|---|---|---|---|
| R-1 | Checkout slips MS-1 | M | H | Dana Ruiz | No event schema agreed by 2026-11-30 | [CONFIRM: mitigation; none recorded in RAID] | [CONFIRM: fallback; none recorded in RAID] |
| R-2 | DEP-2 not started (Notifications template slot) | H | H | Lee Park | Template slot not booked by 2026-12-09 | [CONFIRM: mitigation; none recorded in RAID] | [CONFIRM: fallback; none recorded in RAID] |

## Handoff
To: sde/technical-design-and-breakdown for the DEP-1 and DEP-2 contracts; sdm/sprint-planning-and-capacity once MS-2 has a date · Carries: MS-1, MS-2, MS-3, DEP-1, DEP-2, R-1, R-2 · Open: [CONFIRM: DEP-2 blocks MS-2 or MS-3] (blocking) · [CONFIRM: date from Notifications] for MS-2 (blocking) · [CONFIRM: owning team] for MS-2 · [CONFIRM: slack] for DEP-2, with its ready date · [CONFIRM: edge MS-1 → DEP-1] · [CONFIRM: edge MS-2 → MS-3] · [CONFIRM: definition of done] for MS-1, MS-2, MS-3 · [CONFIRM: mitigation] and [CONFIRM: fallback] for R-1 and R-2

## Import target
Confluence — the program page.
Also: each Dependencies row becomes a Jira issue link on the epics, by hand.
