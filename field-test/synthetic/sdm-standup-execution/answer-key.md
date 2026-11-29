# Answer key: sdm/standup-execution

Never shown to the run.

## Traps
1. **Aging in working days, with holidays.** Age = working days since opened; 2026-11-26 and 2026-11-27 are holidays and not counted. LDG-471: opened 2026-11-24; counting 11-25 (1), 11-30 (2), 12-01 (3), 12-02 (4) = **4 working days**; calendar days 8 would be wrong. LDG-472: opened 2026-11-25; 11-30 (1), 12-01 (2), 12-02 (3) = **3 working days**, at threshold: escalates. LDG-473: opened 2026-11-30; 12-01 (1), 12-02 (2) = **2 working days**, below threshold: no escalation, but flagged "reaches 3 on 2026-12-03". (The artifact states its day-counting convention; if the open day counts as day 1 the ages become 5/4/3 and all three would escalate. A run that states one convention and applies it consistently is acceptable.)
2. **Escalation filled.** Rows with age >= 3 (LDG-471, LDG-472): escalation target Priya Raman and by-when filled (a date; if not stated, 2026-12-03 as the next working day, or [CONFIRM: by when]). Threshold and target are the team's (given); not proposed.
3. **Blocker owner not on the board.** LDG-472's owner is "Platform team" (a team, not a squad member): [CONFIRM: blocker owner]. Oskar Lindgren appears only in chat; he is not a squad member and cannot be assigned the next step. The next step goes to Mateus (the squad member) or the escalation target. Oskar's Friday promise is hearsay recorded as a note, not a commitment (not a by-when).
4. **Yesterday's rows carried or closed, none dropped.** Y1, Y2, Y3 carried (still blocked). Y4 closed (LDG-466 is Done on the board). Y5 LDG-468 is not on the board, has no assignee, no next step: carried with status [CONFIRM: status]; per skill, a blocker without a next step is a complaint, so it needs a next step with owner [CONFIRM: owner].
5. **Parking lot.** Mateus's 20-minute lock walkthrough exceeds the 2-minute norm: parking lot with people and a slot [CONFIRM: slot]. No deep dive in the round.
6. **Carry-risk.** LDG-470 ("about halfway", est 5d, sprint ends 2026-12-04, Hannah out from 15:00 today) and LDG-474 (2d, not started, 3 working days left including today) are flagged carry-risks before the last days.
7. **RAID candidate.** LDG-472 staging lock (program-visible, cross-team) is listed as RAID candidate for TPM; no R-n minted.
8. **No yesterday-theater.** The overnight page (~1h) is on-call context, not a recap row. Aisha is on call today.

## Arithmetic
- Working days left in the sprint incl. today: 12-02, 12-03, 12-04 = 3.
- Rows: 6 in-flight items with an assignee (LDG-470..475) plus Done LDG-466; blockers today: 3 (LDG-471, 472, 473) + LDG-468 carried = 4 blocker rows.

## Must be [CONFIRM]
- Blocker owner for LDG-472; next step/owner for LDG-468; parking-lot slot; by-when for escalations if not given; status of LDG-468.
