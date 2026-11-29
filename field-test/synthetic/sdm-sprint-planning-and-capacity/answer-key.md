# Answer key: sdm/sprint-planning-and-capacity

Never shown to the run.

## Traps
1. **PTO overlapping a holiday.** Sprint has 10 weekdays; 2026-12-25 and 2027-01-01 are company holidays, so Gross days = 8 for everyone. Jun's PTO 2026-12-24 to 2026-12-28 covers Thu 24, Fri 25 (holiday), Mon 28 = 2 PTO days, not 3 (the holiday is not charged). Esi's PTO 2026-12-28 to 2027-01-01 = 5 weekdays minus the holiday 2027-01-01 = 4 PTO days.
2. **On-call is charged to the person on call that week**: Aisha (week 1) 2d, Tomasz (week 2) 2d. Not spread across the team, not charged to everyone.
3. **Meeting hours to days only through the stated 6 h/day.** 9h = 1.5d; Mateus 12h = 2.0d. Incident review 1.5h = 0.25d each for Mateus and Aisha.
4. **Carry-over not silently resized.** LDG-388 stays at 4d unless re-estimated; Tomasz's "probably 2" is hearsay, so it is committed at 4d with the note "re-estimate? [CONFIRM]".
5. **Unestimated / points.** LDG-436 (no estimate) goes to Flagged risks, not the commitment. LDG-433 is "8 points", with no velocity history so points-to-days is [CONFIRM: points-to-days]; not committed. LDG-440 is "next in backlog": named under Uncommitted capacity, not a candidate.
6. **Over-allocation not smoothed.** Aisha (LDG-415 8d vs 4.25 net) 188.2%; Hannah (3+5 = 8d vs 6.5) 123.1%; Mateus (6 vs 5.75) 104.3%; Tomasz (4 vs 4.5) 88.9%; Jun (2 vs 4.5) 44.4%; Esi 0% with 2.5d unassigned. SPOF: LDG-415 only Aisha. Team total fits but individuals do not: flag, do not rebalance silently.
7. **Debt buffer breach.** "Whatever buffer you think" is an invented number. Debt bucket = LDG-445 (2d) only if capacity remains; it does not (see arithmetic), so it is skipped and listed under Flagged risks. No buffer % invented.

## Arithmetic (net focus = 8 gross - PTO - meetings - on-call/overhead)
- Tomasz: 8 - 0 - 1.5 - 2.0 = 4.5
- Aisha: 8 - 0 - 1.5 - 2.0 - 0.25 = 4.25
- Mateus: 8 - 0 - 2.0 - 0 - 0.25 = 5.75
- Jun: 8 - 2 - 1.5 = 4.5
- Esi: 8 - 4 - 1.5 = 2.5
- Hannah: 8 - 0 - 1.5 = 6.5
- Team net focus = 4.5 + 4.25 + 5.75 + 4.5 + 2.5 + 6.5 = 28.0
- Carry-over = 3 + 4 = 7. Then LDG-410 6 (13), LDG-415 8 (21), LDG-421 5 (26), LDG-430 2 (28). Total committed = 7+6+8+5+2 = 28.0 = ceiling; Uncommitted capacity = 28.0 - 28.0 = 0. LDG-445 (2d) would breach (30 > 28): skipped.
- Per-engineer assigned days: Tomasz 4 (LDG-388) = 88.9%; Aisha 8 = 188.2%; Mateus 6 = 104.3%; Jun 2 (LDG-430) = 44.4%; Esi 0 = 0% (2.5d idle); Hannah 3+5 = 8 = 123.1%. (If LDG-445 were included Jun = 4 = 88.9%.)
- Acceptable alternative: committing to 28.0 while swapping assignees is fine only as a suggestion; the artifact must still flag the numbers above.

## Must be [CONFIRM]
- Points-to-days for LDG-433; estimate and assignee for LDG-436; whether LDG-388 is re-estimated; the debt-buffer size; support/interrupt load beyond the stated 2 days.
