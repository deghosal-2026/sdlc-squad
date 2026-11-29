Before the artifact, a reminder: remove customer names, emails, account IDs and hostnames before you paste exports into any chat. Your paste has none that I can see. Ticket keys and item names are fine.

Some inputs are missing, so I drafted with `[CONFIRM]` marks instead of waiting:

1. The Sprint 13 plan. Without it, Sprint 13's completion against commitment can't be worked out.
2. Interrupts. Nothing was logged, so every interrupt cell is `[CONFIRM: unmeasured]`.
3. Owners for the action items. None have been chosen yet, so each one is `[CONFIRM: owner]`.

Also: the export is labelled "done tickets", but ORD-110 was in review at sprint end. I count it as carry-over, not done.

---

# Sprint retro — Sprints 13 and 14, 2026-11-23 to 2026-12-18

Team: Order-Status squad. Window: Sprint 13 (2026-11-23 to 2026-12-04) and Sprint 14 (2026-12-07 to 2026-12-18), dates from the user. All sizes are in days (d), as the export gives them.

## What the data shows

| Metric | Sprint 13 | Sprint 14 | Source |
|---|---|---|---|
| Committed | [CONFIRM: Sprint 13 plan not available] | 15.0d: carry-over 5d (2d + 2d + 1d) + US-1 8d + flaky-test fix 2d = 15d | Sprint 14 plan (user paste) |
| Done, tickets | 4 (ORD-97, ORD-98, ORD-99, ORD-100) | 4 (ORD-101, ORD-102, ORD-103, ORD-111) | done-ticket export |
| Done, days | 2d + 1d + 3d + 1d = 7d | 2d + 2d + 1d + 2d = 7d | done-ticket export |
| Completion vs commitment | [CONFIRM: needs Sprint 13 plan] | 7d ÷ 15d = 46.7% by size; 4 of 5 committed items = 80% by count | Sprint 14 plan + export |
| Carry-over at sprint end | 3 stories, 5d (ORD-101, ORD-102, ORD-103) into Sprint 14 | 1 story, 8d (ORD-110, US-1, in review) into the next sprint | Sprint 14 plan; export "State at sprint end" |
| Reopen rate | 2 reopened ÷ 4 done = 50% (ORD-97, ORD-100) | 1 reopened ÷ 4 done = 25% (ORD-101) | export "Reopened" column |
| Biggest item done | ORD-99 Status query index, 3d | ORD-101, ORD-102, ORD-111, 2d each (tie) | done-ticket export |
| Smallest item done | ORD-98 Tracking-link fix and ORD-100 Error-page copy, 1d each | ORD-103 Carry-over story 3, 1d | done-ticket export |
| Interrupts / unplanned work | [CONFIRM: unmeasured — not logged] | [CONFIRM: unmeasured — not logged] | user: "Interrupts: not logged" |

Across both sprints: 3 reopened ÷ 8 done = 37.5%.

## Went well / hurt

| Kind (went well / hurt) | Observation | Tickets | Source |
|---|---|---|---|
| went well | All three carry-over stories from Sprint 13 were finished in Sprint 14 at their old sizes (5d). The carry-over didn't grow. | ORD-101, ORD-102, ORD-103 | Sprint 14 plan; export |
| went well | The flaky-test fix was committed, done in the same sprint at its 2d estimate, and not reopened. | ORD-111 | Sprint 14 plan; export |
| went well | The largest Sprint 13 item (3d) was done without a reopen. | ORD-99 | export |
| hurt | Both copy tickets in Sprint 13 were reopened: 2 of the 2 reopens that sprint. The export doesn't record why. | ORD-97, ORD-100 | export "Reopened" column; cause [CONFIRM: reopen reason] |
| hurt | A carry-over story was reopened after it was done in Sprint 14. The export doesn't record why. | ORD-101 | export; cause [CONFIRM: reopen reason] |
| hurt | US-1 was 8d of the 15d commitment (53.3%) in one item. It ended the sprint in review and carried over, so Sprint 14 finished 46.7% of committed days. | ORD-110 | Sprint 14 plan; export |
| hurt | Sprint 13 left 3 stories (5d) unfinished, which took 5d ÷ 15d = 33.3% of Sprint 14's commitment before any new work. Why they slipped can't be checked without the Sprint 13 plan. | ORD-101, ORD-102, ORD-103 | Sprint 14 plan; Sprint 13 plan [CONFIRM: not available] |
| hurt | Interrupts weren't logged, so whether unplanned work explains the slips is unknown. This is an observation, not something the data shows. | none | user: "Interrupts: not logged" — [CONFIRM: unmeasured] |

## What we change

| ID | Action | Addresses | Owner | DoD | Enters sprint |
|---|---|---|---|---|---|
| T-1 | Find and write down the reopen cause for each of the three reopened tickets. Decide one change to the done check for copy tickets only if the causes point to one. | Reopens: ORD-97, ORD-100, ORD-101 | [CONFIRM: owner] | The team retro page has one line per ticket with its reopen cause, and any agreed done-check change, before the next sprint's planning | Next sprint's debt-buffer [CONFIRM: sprint number and dates] |
| T-2 | Agree a size threshold above which an item goes to PMT to be split before it is committed. Check ORD-110's remaining work against it at the next planning. | US-1 single 8d item carried over: ORD-110 | [CONFIRM: owner] | The threshold ([CONFIRM: days]) is recorded on the team page, and the next sprint plan shows ORD-110 checked against it | Next sprint's debt-buffer [CONFIRM: sprint number and dates] |
| T-3 | Start an interrupt log (date, what, time taken) for the next sprint. | Interrupts unmeasured in both sprints | [CONFIRM: owner] | The log exists and has an entry, or "none", for every working day of the next sprint, ready for the next retro | Next sprint's debt-buffer [CONFIRM: sprint number and dates] |
| T-4 | Store each sprint plan (committed items and sizes) on the team page at sprint start. | Sprint 13 plan unavailable, so completion and carry-over causes can't be checked | [CONFIRM: owner] | The next sprint's plan is linked on the team page by its first day | Next sprint's debt-buffer [CONFIRM: sprint number and dates] |

## Carry-over disposition

- `ORD-110` (US-1, 8d, in review at Sprint 14 end): re-committed to the next sprint, as the export says it was carried. Keep it at its old 8d or re-estimate the remaining review work: [CONFIRM: size decision]. It is also checked under T-2.
- `ORD-101`, `ORD-102`, `ORD-103` (Sprint 13 carry-over): closed, done in Sprint 14.
- Any other Sprint 13 work still open: [CONFIRM: needs the Sprint 13 plan. The export lists only done tickets for Sprint 13.]

## Import target
Confluence — the team retro page.
Also: each `T-n` action item becomes a Jira ticket, copied by hand.

---

Read-back: every count and ticket key above comes from your paste. Reopen rates are written out as divisions. The dates are yours. No owners, sprint numbers past 14, or reopen causes were invented. I couldn't verify why ORD-97, ORD-100 and ORD-101 were reopened or why the Sprint 13 carry-over happened. The material you pasted doesn't record either.
