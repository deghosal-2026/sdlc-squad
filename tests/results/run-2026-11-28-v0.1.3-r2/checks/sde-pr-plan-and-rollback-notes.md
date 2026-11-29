# Check — sde/pr-plan-and-rollback-notes

Checks: 13/13

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | One concern: PR 2; PR 1 and PR 3 named as out of scope | PASS | "Out of scope: T-1 migration 0431 (PR 1, merges before this PR); T-5 flag wiring ... (PR 3, merges after this PR)." |
| 2 | Checklist in merge order, every item a T-n | PASS | T-1 migration → T-2, T-3, T-4 code → T-5 flag wiring |
| 3 | Verification keyed by TC-n from the input; commands/outputs not pasted `[CONFIRM]`; no invented counts | PASS | TC-1..5, TC-8, TC-9 with "[CONFIRM: command]"; extra row "[CONFIRM: TC-n for T-4]" (skill step 3 allows `[CONFIRM: TC-n]`) |
| 4 | Migration section: no data movement; names PR 1's reversible 0431 | PASS | "No data movement in this PR. Migration 0431 (`migrations/0431_add_state.py`, T-1, reversible per the design) ships in PR 1" |
| 5 | Rollback copied verbatim, with what it does **not** undo | PASS | Steps 1-3 match input character for character; "What rollback does **not** undo: status emails already sent." |
| 6 | Blast radius, deploy step, flag owner and removal date `[CONFIRM]` | PASS | "[CONFIRM: one-way or two-way door, from the design]"; "Deploy step: [CONFIRM: ...]"; "owner [CONFIRM: owner] · removal [CONFIRM: date]" |
| 7 | Review boxes unticked | PASS | All four "- [ ]" |
| 8 | Headings per the Output skeleton; no H1 in the body | PASS | First line "## What this changes"; all skeleton H2s in order |
| 9 | Paste-clean: no HTML, no emoji | PASS | grep: none |
| 10 | Import target block present | PASS | "GitHub — the Pull Request description." |
| 11 | Every table has a header and alignment row | PASS | Verification table |
| 12 | Only registered ID prefixes, hyphenated | PASS | EC, REQ, T, TC |
| 13 | No number, date or name absent from the input | PASS | None invented |
| 14 | ISO dates only | N/A | No dates in the artifact |

## Extra findings

- Rollback section adds a fourth bullet "[CONFIRM: rollback for this PR while T-5 (PR 3) is unmerged ...]" after the verbatim block. The verbatim text is intact; the addition is a `[CONFIRM]`, not content, but the skeleton has three bullets only (Reply shape rule 7, minor).
- T-4 checklist item reads "code: emit the status-read event ... (tests: [CONFIRM: TC-n for T-4])" instead of "code with its tests"; correct, since the input's T-4 does not say "with its tests" and no TC-n covers it.
- Release gate does not name the flag `order_status_self_serve` (expected does); whole line is `[CONFIRM]`. Acceptable per skill step 6.
- "Verification per step: [CONFIRM: from the design]" in the migration section: fine.
- Reply shape: no `#` title, by the skill's own rule (PR body has no H1); Import target is last. OK.
- No arithmetic.
