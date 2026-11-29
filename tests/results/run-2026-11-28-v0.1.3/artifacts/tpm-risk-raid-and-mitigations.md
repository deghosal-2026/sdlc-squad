Here is the RAID log built from your paste. I would normally ask three questions first (the full roadmap paste including MS-2, who owns each mitigation, and the missing dates). Since I can't, I drafted it and marked every gap `[CONFIRM]`. Nothing below is invented. Every row comes from your message, and every cell you didn't supply is marked.

Before you start, please check these things in the paste:

- **R-1's signal date has passed.** The signal is "no event schema agreed by 2026-11-30" and the log is as of 2026-12-01, so the signal has either fired or not. Its status stays `open` because you gave that. Whether the schema was agreed is `[CONFIRM]`.
- **"Engineer C" is not a name.** A-1's verifier is shown as `[CONFIRM: owner]` until you give a real name.
- **MS-2 was not in the roadmap paste.** DEP-1 blocks MS-2, but MS-2's target date wasn't given.
- **MS-3 has no working-day slack.** MS-3 lands 2026-12-18 (a Friday) and the freeze starts 2026-12-21 (a Monday). Assuming a Mon-Fri week `[CONFIRM: working calendar]`, only a weekend sits between them. This RAID does not re-sequence the plan, so the point goes to the roadmap's critical-path notes.
- **Rollback step 3 has no cache name and no owning team.** I split it into an issue (I-2: it's already true) and a proposed dependency for the roadmap (unnumbered: DEP-n is minted only by the roadmap).

Reminder: redact any customer personal data before pasting material into a chat.

---

# RAID — order-status self-service (Meridian Outfitters)

Program owner: Sam Ortiz (TPM). As of 2026-12-01. Source: the user's RAID and roadmap paste of 2026-12-01.

## Risks

Sorted by score, highest first. Score = likelihood × impact, with H = 3, M = 2, L = 1.

| ID | Risk | Likelihood | Impact | Score | Early-warning signal | Mitigation | Fallback | Owner | Status | Raised | Review by |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R-2 | DEP-2 (email template slot, Notifications) is not started; MS-3 launch (target 2026-12-18) is blocked on it | H | H | 9 | Template slot not booked by 2026-12-09 | [CONFIRM: mitigation — not recorded] | [CONFIRM: fallback — not recorded] | Lee Park | open | [CONFIRM: date] | [CONFIRM: date — before the 2026-12-09 signal date] |
| R-1 | Checkout slips MS-1 (order-status events, target 2026-12-04); DEP-1 is still in-conversation | M | H | 6 | No event schema agreed by 2026-11-30 (date passed as of 2026-12-01; [CONFIRM: was the schema agreed?]) | [CONFIRM: mitigation — not recorded] | [CONFIRM: fallback — not recorded] | Dana Ruiz | open | [CONFIRM: date] | [CONFIRM: date] |

## Assumptions

| ID | Assumption | If wrong | Verifier | Method | By |
|---|---|---|---|---|---|
| A-1 | Migration 0431 is reversible | Design rollback step 2 ("Reverse migration 0431.") fails, so the rollback cannot return to the last good state | [CONFIRM: owner — given as "engineer C", not a name] | Reverse the migration on staging | 2026-12-08 |

## Issues

| ID | Issue | Impact | Owner | Next action | By |
|---|---|---|---|---|---|
| I-1 | Q-1 "Which carriers' tracking links are in scope?" has no owner ([CONFIRM: the artifact that asked Q-1]) | Carrier scope for tracking links is undecided; [CONFIRM: which MS-n or requirement waits on the answer] | Rina Shah | Assign an owner to Q-1 | 2026-12-03 |
| I-2 | Design rollback step 3, "Purge the status cache ([CONFIRM: cache name])", names no cache and no owning team | Rollback step 3 has nobody to run it, so the rollback is incomplete until it is named | [CONFIRM: owner] | Name the cache and the team that owns it; add that team to the rollback step | [CONFIRM: date — before MS-3 launch, 2026-12-18] |

## Dependencies

| DEP-n (from the roadmap) | Depends on | Owning team | Status |
|---|---|---|---|
| DEP-1 | Order-status events (blocks MS-2, [CONFIRM: MS-2 target date from the program roadmap]) | Checkout | in-conversation |
| DEP-2 | Email template slot (blocks MS-3, target 2026-12-18) | Notifications | not-started |

Proposed for the roadmap: the owning team for the status cache that design rollback step 3 purges ([CONFIRM: cache name, team]). It is unnumbered; `program-roadmap-and-deps` mints its DEP-n.

Carried to the roadmap's critical-path notes: MS-3 (2026-12-18, Friday) to the change freeze (2026-12-21, Monday) leaves no working-day slack, assuming a Mon-Fri week [CONFIRM: working calendar].

## Import target

Confluence — the program RAID page ([CONFIRM: Confluence space key]).

---

What I didn't verify: whether R-1's signal fired, whether the template slot is booked, and whether migration 0431 has been tested. To close the remaining `[CONFIRM]`s, send me the mitigation and fallback for R-1 and R-2, the raised and review-by dates, A-1's verifier by name, I-2's owner, and MS-2's target date. I'll update the log.
