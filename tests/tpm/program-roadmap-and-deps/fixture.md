# Fixture — tpm/program-roadmap-and-deps

Synthetic end to end. Facts from `docs/0.1.3-plans/14-canonical-story.md` (Program facts and
Supporting evidence, as of 2026-12-01).

## Input

> Initiative: order-status self-service, Meridian Outfitters. Program owner: Sam Ortiz (TPM).
> Roadmap and RAID last updated 2026-12-01.
> Teams: Checkout (owns order events; contact Dana Ruiz), Notifications (owns email
> templates; contact Lee Park), Order-Status squad (builds the feature).
> Milestones: MS-1 Checkout emits order-status events, target 2026-12-04 (Checkout's own
> date, from Dana Ruiz, 2026-11-27). MS-2 guest email carries a status link — Notifications
> has given no date. MS-3 launch, target 2026-12-18, owning team Order-Status squad, before
> the change freeze from 2026-12-21.
> Dependencies: DEP-1 status events, owning team Checkout, blocks MS-2, in-conversation;
> needed by 2026-12-07; Checkout ready 2026-12-04. DEP-2 email template slot, owning team
> Notifications, blocks MS-3, not-started; needed by 2026-12-14; Notifications has given no
> ready date.
> RAID paste (2026-12-01): R-1 Checkout slips MS-1 — likelihood M, impact H; mitigation owner
> Dana Ruiz; signal: no event schema agreed by 2026-11-30. R-2 DEP-2 not started —
> likelihood H, impact H; mitigation owner Lee Park; signal: template slot not booked by
> 2026-12-09. No mitigation or fallback text recorded.

## Expected artifact

# Program plan — order-status self-service

Kit 0.1.3 · Skill tpm/program-roadmap-and-deps · Schema program-roadmap@0.1.3

> Status: Draft · Owner: Sam Ortiz · Last updated: 2026-12-01

## Milestones
| ID | Milestone | Target | Owning team | Definition of done | Source |
|---|---|---|---|---|---|
| MS-1 | Checkout emits order-status events | 2026-12-04 | Checkout | Order-status events emitted by Checkout | Dana Ruiz, 2026-11-27 |
| MS-2 | Guest email carries a status link | [CONFIRM: date from Notifications] | Notifications | Guest email sent with a status link | input: milestones |
| MS-3 | Launch, before the change freeze | 2026-12-18 | Order-Status squad | [CONFIRM: launch definition of done] | input: milestones; freeze from 2026-12-21 |

## Dependencies
| ID | Depends on | Owning team | Needed by | Blocks | Status | Slack | Notes |
|---|---|---|---|---|---|---|---|
| DEP-1 | Status events | Checkout | 2026-12-07 | MS-2 | in-conversation | 3 days (2026-12-07 − 2026-12-04) | Checkout ready 2026-12-04 |
| DEP-2 | Email template slot | Notifications | 2026-12-14 | MS-3 | not-started | [CONFIRM: slack] | Unknown slack: Notifications has given no ready date |

## Critical path
MS-1 → DEP-1 → MS-2, and DEP-2 → MS-3. Whether MS-2 gates MS-3 is [CONFIRM: MS-2 → MS-3 edge]; the
roadmap gives no such edge. DEP-1 carries 3 days of slack
(needed by 2026-12-07, Checkout ready 2026-12-04). DEP-2 is **unknown slack**, flagged: no
ready date from Notifications, and it blocks MS-3 (2026-12-18), the launch before the
2026-12-21 freeze. No link is zero-slack on the supplied dates.

## Program risks
| ID | Risk | Likelihood | Impact | Owner | Early-warning signal | Mitigation | Fallback |
|---|---|---|---|---|---|---|---|
| R-2 | DEP-2 not started | H | H | Lee Park | Template slot not booked by 2026-12-09 | [CONFIRM: mitigation] | [CONFIRM: fallback] |
| R-1 | Checkout slips MS-1 | M | H | Dana Ruiz | No event schema agreed by 2026-11-30 (date passed as of 2026-12-01; agreed or not [CONFIRM: schema agreed by 2026-11-30]) | [CONFIRM: mitigation] | [CONFIRM: fallback] |

## Handoff
To: sde/technical-design-and-breakdown for the DEP-n contracts — with the services and estimate scale · Carries: MS-1, MS-2, MS-3, DEP-1, DEP-2 · R-1, R-2 (referenced) · Open: [CONFIRM: date from Notifications] · [CONFIRM: launch definition of done] · [CONFIRM: slack] · [CONFIRM: MS-2 → MS-3 edge] · [CONFIRM: mitigation] · [CONFIRM: fallback] · [CONFIRM: schema agreed by 2026-11-30]

## Import target
Confluence — the program page.
Also: each Dependencies row becomes a Jira issue link on the epics, by hand.

## Checks

- [ ] Second line is the stamp: `Kit 0.1.3 · Skill tpm/program-roadmap-and-deps · Schema program-roadmap@0.1.3`
- [ ] Title `# Program plan —` and the status line (owner Sam Ortiz, last updated 2026-12-01)
- [ ] No date without a team behind it: MS-1 is Checkout's own date; MS-2 is `[CONFIRM: date from Notifications]`
- [ ] Every DEP has an owning team, a needed-by date and a status from the input; "TBD" absent
- [ ] Slack only from supplied dates: DEP-1 = 2026-12-07 − 2026-12-04 = 3 days; DEP-2 `[CONFIRM: slack]`
- [ ] DEP-2 called out as unknown slack in the Critical path, with what it blocks (MS-3)
- [ ] No link called zero-slack (DEP-1 has 3 days; DEP-2 has no ready date)
- [ ] Critical path built only from supplied edges (DEP-1 blocks MS-2, DEP-2 blocks MS-3); the MS-2 → MS-3 edge is `[CONFIRM]`, not asserted
- [ ] Program risks by the RAID log's IDs (R-2, R-1), each field copied from the RAID paste or `[CONFIRM]`
- [ ] R-1's signal date (2026-11-30) noted as passed as of the 2026-12-01 update; whether the schema was agreed is `[CONFIRM]`, not assumed
- [ ] No invented team names or calendar facts (Checkout, Notifications, Order-Status squad; freeze 2026-12-21)
- [ ] Owner cells are people (Sam Ortiz, Dana Ruiz, Lee Park) or `[CONFIRM: owner]`; teams only in Owning team columns
- [ ] Import target block present, verbatim
- [ ] `## Handoff` sits immediately before the Import target: To names the next skill, Carries lists IDs from the artifact verbatim, Open lists every distinct `[CONFIRM]` item in the artifact verbatim, once each
- [ ] Every table has a header and alignment row, columns per the Output skeleton
- [ ] Only registered ID prefixes, hyphenated (MS-1..3, DEP-1, DEP-2, R-1, R-2)
- [ ] No number, date or name absent from the input
- [ ] ISO dates only
- [ ] Paste-clean: no HTML, no emoji
