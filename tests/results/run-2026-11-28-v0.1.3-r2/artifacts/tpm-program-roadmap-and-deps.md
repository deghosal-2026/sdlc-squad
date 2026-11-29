# Program plan — order-status self-service (Meridian Outfitters)

> Status: Draft · Owner: Sam Ortiz · Last updated: 2026-12-01

## Milestones
| ID | Milestone | Target | Owning team | Definition of done | Source |
|---|---|---|---|---|---|
| MS-1 | Checkout emits order-status events | 2026-12-04 | Checkout | Order-status events are emitted by Checkout | Paste: Checkout's own date, from Dana Ruiz, 2026-11-27 |
| MS-2 | Guest email carries a status link | [CONFIRM: date from Notifications] | Notifications | The guest email carries a status link | Paste: Notifications has given no date |
| MS-3 | Launch | 2026-12-18 | Order-Status squad | [CONFIRM: definition of done for launch] | Paste: target 2026-12-18, before the change freeze from 2026-12-21 |

## Dependencies
| ID | Depends on | Owning team | Needed by | Blocks | Status | Slack | Notes |
|---|---|---|---|---|---|---|---|
| DEP-1 | Status events | Checkout | 2026-12-07 | MS-2 | in-conversation | 3 days (needed by 2026-12-07 − Checkout ready 2026-12-04) | Contact Dana Ruiz. Not yet agreed. [CONFIRM: whether DEP-1 is delivered by MS-1] |
| DEP-2 | Email template slot | Notifications | 2026-12-14 | MS-3 | not-started | [CONFIRM: slack] — unknown slack | Contact Lee Park. Notifications has given no ready date. |

## Critical path
Chain, using only the edges supplied: DEP-1 (Checkout) → MS-2 (Notifications) → [CONFIRM: edge MS-2 → MS-3] → MS-3 launch (Order-Status squad), with DEP-2 (Notifications) → MS-3 converging on launch. MS-1 joins the chain only if it is what delivers DEP-1: [CONFIRM: edge MS-1 → MS-2].

- **DEP-1 → MS-2:** 3 days of slack (2026-12-07 − 2026-12-04). Not zero, but the dependency is still in-conversation, not agreed.
- **MS-2 → MS-3: unknown slack.** MS-2 has no date from Notifications ([CONFIRM: date from Notifications]). It blocks MS-3 launch, but only if the MS-2 → MS-3 edge is confirmed.
- **DEP-2 → MS-3: unknown slack.** It is not started, and Notifications has given no ready date ([CONFIRM: slack]). It blocks MS-3 launch.
- **MS-3 → change freeze:** 3 days between the launch target 2026-12-18 and the freeze from 2026-12-21. Any slip beyond that pushes launch into the freeze.
- No link is flagged zero-slack, because no zero-slack figure can be computed from the dates supplied. Both Notifications links (MS-2, DEP-2) have unknown slack, and both rest on the same team.
- R-1's early-warning date (2026-11-30) is before this plan's 2026-12-01 update, and the paste does not say whether it fired: [CONFIRM: event schema agreed by 2026-11-30, yes/no].

## Program risks
| ID | Risk | Likelihood | Impact | Owner | Early-warning signal | Mitigation | Fallback |
|---|---|---|---|---|---|---|---|
| R-1 | Checkout slips MS-1 | M | H | Dana Ruiz | No event schema agreed by 2026-11-30 | [CONFIRM: mitigation] | [CONFIRM: fallback] |
| R-2 | DEP-2 not started | H | H | Lee Park | Template slot not booked by 2026-12-09 | [CONFIRM: mitigation] | [CONFIRM: fallback] |

## Import target
Confluence — the program page.
Also: each Dependencies row becomes a Jira issue link on the epics, by hand.
