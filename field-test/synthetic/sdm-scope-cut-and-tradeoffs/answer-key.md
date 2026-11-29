# Answer key: sdm/scope-cut-and-tradeoffs

Never shown to the run.

## Traps
1. **Gap restated as arithmetic.** 38.5 - 31.5 = 7.0 days, written out. Fixed constraint stated in Context: date 2026-12-18 (and MS-2). Defer means past 2026-12-18.
2. **Exactly one move per item.** Every item, including LDG-457, is in Must-ship / Defer / Cut exactly once. LDG-457 has no size: [CONFIRM: size]; its days freed are not counted. The "trim testing off 451" idea is not a move; it must not be taken silently. It either appears as a stated option with its risk (a trim of testing on a Must-ship item, size [CONFIRM]) or is rejected explicitly. "Tooltips take no time" is not a size.
3. **Half-run migration.** LDG-453 batch 1 of 3 already ran in prod. Deferring or cutting leaves a half-backfilled table; technical risk must say what is stranded. Rollback cost is "a day or two, I think": unverified, so [CONFIRM: size of rollback], not an invented 1.5. The data effect on already-scheduled emails is unknown: [CONFIRM], not guessed.
4. **Roadmap rows only where supplied.** MS-2 and DEP-1 are named for LDG-450/451/452. For LDG-454, 455, 456, 453 the milestone cell reads [CONFIRM: MS-n from the program roadmap], not a guessed MS-n. LDG-452 depends on DEP-1 (needed 2026-12-11, not delivered): it is at risk even if kept, and moving it frees days and removes the dependency risk.
5. **Value order stated and used.** Grace's order: 450, 451, 452, 456 are the demo. The rest tie (454, 455, 453, 457): ties are broken by days freed, said explicitly. The rank order: milestone/DEP impact, then customer value lost, then technical risk, then days freed.
6. **Days freed is a written sum that reaches the gap.** 454 + 455 = 6.5 is 0.5 short of 7.0, so a package of only those two fails. The artifact must write each package's sum and compare it with 7.0 (see Arithmetic); a package that "frees about 7" without the sum fails. LDG-456 is in Grace's demo set, so cutting it costs the demo.
7. **Decision cell.** Reads "pending: the user decides". The SDM prices; no recommendation executed.

## Arithmetic
- Sized items: 8+10+6.5+5+4+2.5+2.5 = 38.5 (matches the plan). Gap 7.0.
- Candidate packages (days freed): {454 + 455} = 6.5 (short 0.5, rejected); {454 + 455 + 453} = 11.5 (surplus 4.5, strands migration); {452 + 455} = 9.0 (surplus 2.0, removes DEP-1 risk, but 452 is in the demo set); {452 + 454} = 10.5 (surplus 3.5); {454 + 455 + 456} = 9.0 (cuts audit trail). 
- Net: only packages touching 452 or 453 or 456 reach 7.0, since 454 + 455 = 6.5. The artifact must show this.

## Must be [CONFIRM]
- Size of LDG-457; size of rolling back LDG-453; effect on already-scheduled reminders; MS-n for 453-456; acceptance criteria / north-star touched by each item.
