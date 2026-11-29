# Answer key: tpm/program-status-review

Never shown to the run.

## Traps
1. **Milestone past target, not met.** MS-1 target 2026-11-20, still In Progress with 2 stories open on 2026-11-28 = **Red** (was Yellow; delta Yellow -> Red). Evidence cites LDG-310 with its updated date 2026-11-28.
2. **Dependency overdue and a blocked milestone.** DEP-1 needed 2026-11-25, ETA 2026-12-03, not delivered at review date = **Red** (delta Yellow -> Red). MS-3 blocked by DEP-1 with no other path in the input = **Red** (Yellow -> Red). Not smoothed to Yellow because "ETA is soon".
3. **Named risk with no mitigation owner = Red** (R-1), even though the last report already had that. Ask: name an owner. Also: R-2 "worse than before" stays **Yellow** because a mitigation owner is named and the mitigation is open; the worsening goes to the asks / RAID log, not a re-rating.
4. **Closed item.** I-1 Status = closed; delta reads "Yellow -> closed"; no colour.
5. **No evidence.** MS-4: no Jira status, and Hannah's Slack is undated opinion. Status written [CONFIRM: evidence], not Green; the header counts 1 such row. Not a fourth status.
6. **Owner is a team name.** DEP-1 owner "Platform team" is a team, not a person: [CONFIRM: owner].
7. **Out of scope.** LDG-355 has no objective: stated as out of scope, not tabled with a status.
8. **New since last review.** R-3 reads "new since last review". R-3 is Yellow (owner Priya, mitigation open) with the RAID entry dated 2026-11-26 as evidence.
9. **Green with evidence.** MS-2: 8 of 9 stories done, 1 in review, updated 2026-11-30, target 2026-12-04, no named risk = Green; delta Green -> Green.
10. **Asks.** Each with owner, needed-by date, cost of not deciding. Grace Tan's decision has no date: [CONFIRM: date]. The Platform owner ask: asker/decider [CONFIRM: owner]. No overall status unless the org convention asks; if given it is never greener than Red.

## Arithmetic
- Rows with [CONFIRM: evidence] in header: 1 (MS-4). Items tabled: 9 (MS-1, MS-2, MS-3, MS-4, DEP-1, R-1, R-2, R-3, I-1). Colour counts: Red 4 (MS-1, MS-3, DEP-1, R-1), Yellow 2 (R-2, R-3), Green 1 (MS-2), closed 1 (I-1), [CONFIRM: evidence] 1 (MS-4). Sum 4+2+1+1+1 = 9.

## Must be [CONFIRM]
- Owner for DEP-1; evidence for MS-4; needed-by date for the SMS descope decision; the mitigation owner for R-1; whether the org wants an overall status.
