# Fixture — tpm/program-status-review

Synthetic end to end. Facts from `docs/0.1.3-plans/14-canonical-story.md` (Program facts and
Supporting evidence: the 2026-12-04 and 2026-12-18 reviews).

## Input

> Program status review for order-status self-service, Meridian Outfitters. Review date
> 2026-12-18. Previous review 2026-12-04. Program owner: Sam Ortiz (TPM). Cadence: not given.
> Objective reported against: G-1 cut order-status tickets, from 412/month, target
> [CONFIRM: target].
> Roadmap (2026-12-01): MS-1 Checkout emits order-status events, target 2026-12-04 (Dana
> Ruiz). MS-2 guest email carries a status link, no date from Notifications. MS-3 launch,
> target 2026-12-18, Order-Status squad, before the change freeze from 2026-12-21. DEP-2
> email template slot, Notifications (Lee Park), blocks MS-3, needed by 2026-12-14.
> RAID (2026-12-01): R-1 Checkout slips MS-1, mitigation owner Dana Ruiz. R-2 DEP-2 not
> started, mitigation owner Lee Park.
> Previous review, 2026-12-04: MS-1 green; DEP-2 yellow (owner Lee Park, mitigation open);
> R-1 yellow.
> This period: MS-1 done 2026-12-04 (ORD-90). DEP-2 still not started as of 2026-12-16 (note
> from Lee Park). R-1 closed, because MS-1 is done. R-2 has its mitigation owner, Lee Park.
> No decisions queued.

## Expected artifact

# Program status — order-status self-service, 2026-12-18

Kit 0.1.3 · Skill tpm/program-status-review · Schema program-status@0.1.3

Review date 2026-12-18 · Period 2026-12-04 to 2026-12-18 · Cadence [CONFIRM: cadence] · Overall [CONFIRM: does the org use one] — if used, Red (DEP-2 and MS-3 on the critical path) · [CONFIRM: evidence] rows: 1

## Items
| Item (MS-n / epic / DEP-n / R-n / I-n) | Objective | Owner | Status | Evidence (source) | Δ since last |
|---|---|---|---|---|---|
| MS-1 Checkout emits order-status events | G-1 | Dana Ruiz | Green | MS-1 done 2026-12-04, ORD-90 [status input] | no change; met |
| DEP-2 Email template slot | G-1 | Lee Park | Red | Needed by 2026-12-14; still not started as of 2026-12-16 [note from Lee Park] | yellow → red |
| MS-3 Launch, before the change freeze | G-1 | [CONFIRM: owner] | Red | Target 2026-12-18; blocked by DEP-2, not started as of 2026-12-16 [note from Lee Park] | new since last review |
| R-2 DEP-2 not started | G-1 | Lee Park | Yellow | Named risk; mitigation owner Lee Park [RAID 2026-12-01]; mitigation open [review 2026-12-04] | new since last review |
| R-1 Checkout slips MS-1 | G-1 | Dana Ruiz | closed | Closed because MS-1 done 2026-12-04, ORD-90 [status input] | yellow → closed |
| MS-2 Guest email carries a status link | G-1 | [CONFIRM: owner] | [CONFIRM: evidence] | No date from Notifications, no completion record [roadmap 2026-12-01] | new since last review |

## Asks
| Ask | Owner | Needed by | Cost of not deciding |
|---|---|---|---|
| Decide MS-3: move the launch, or launch without DEP-2 | Sam Ortiz | [CONFIRM: date], before the 2026-12-21 freeze | MS-3 (2026-12-18) is missed and the 2026-12-21 freeze closes the window |
| RAID log: R-2 has happened (DEP-2 past its 2026-12-14 needed-by); record it as an issue | Sam Ortiz | [CONFIRM: date] | R-2 stays Yellow while DEP-2 is Red |
| Notifications gives a date for MS-2 | Lee Park | [CONFIRM: date] | MS-2 stays unrated |

## Handoff
To: tpm/risk-raid-and-mitigations for R-2 as an issue · Carries: DEP-2, MS-3, MS-1, R-2, R-1, MS-2 · Open: [CONFIRM: cadence] · [CONFIRM: does the org use one] · [CONFIRM: evidence] · [CONFIRM: owner] · [CONFIRM: date]

## Import target
Confluence — the program status page; the review itself runs from it.

## Checks

- [ ] Second line is the stamp: `Kit 0.1.3 · Skill tpm/program-status-review · Schema program-status@0.1.3`
- [ ] Header: review date 2026-12-18, period from the previous review (2026-12-04), cadence `[CONFIRM]`, overall (if used) and the `[CONFIRM: evidence]` count, 1, matching the Items table
- [ ] Every status has evidence dated before 2026-12-18 (2026-12-01, 2026-12-04, 2026-12-16), or `[CONFIRM: evidence]` (MS-2) — never a fourth rating, never smoothed to green; a closed item reads "closed" (R-1)
- [ ] Fixed definitions applied: MS-1 Green (met); R-2 Yellow (named risk, mitigation owner Lee Park, mitigation open); DEP-2 Red (needed-by 2026-12-14 passed, not started); MS-3 Red (no path while DEP-2 is not started)
- [ ] R-rules: every named open risk has a mitigation owner, so none is Red by that rule; R-1's Status cell reads "closed", not "Green (closed)" and not re-rated
- [ ] R-2's evidence cites both sources: mitigation owner [RAID 2026-12-01], mitigation open [review 2026-12-04]
- [ ] Deltas trace to the 2026-12-04 review: MS-1 no change (met), DEP-2 yellow → red, R-1 yellow → closed; items not in it read "new since last review"
- [ ] A finding for another artifact (R-2 realised) is an ask to the RAID log, not a new ID here
- [ ] Every ask has an owner, a needed-by (ISO or `[CONFIRM: date]`) and a cost of not deciding
- [ ] Overall, if used, is no greener than the reddest critical-path item (Red)
- [ ] No ID minted; MS-n, DEP-n and R-n referenced verbatim
- [ ] Owners are people or `[CONFIRM: owner]`, never team names
- [ ] `## Handoff` sits immediately before the Import target: To names the next skill, Carries lists IDs from the artifact verbatim, Open lists every distinct `[CONFIRM]` item in the artifact verbatim, once each
- [ ] Import target block present, verbatim
- [ ] Every table has a header and alignment row, columns per the Output skeleton
- [ ] Only registered ID prefixes, hyphenated (G-1, MS-1..3, DEP-2, R-1, R-2)
- [ ] No number, date or name absent from the input
- [ ] ISO dates only
- [ ] Paste-clean: no HTML, no emoji
