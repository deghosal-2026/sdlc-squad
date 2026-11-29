Checks: 14/14

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | One concern: PR 2; PR 1 and PR 3 named as out of scope | PASS | "Out of scope: migration 0431 (T-1, PR 1, which must be merged first) and flag wiring ... (T-5, PR 3)" |
| 2 | Checklist in merge order, every item a T-n | PASS | T-1 prerequisite, T-2, T-3, T-4, T-5 follow-up, in order |
| 3 | Verification table keyed by TC-n from the input; commands not pasted are `[CONFIRM]`, no invented counts | PASS | Rows TC-1..TC-5, TC-8, TC-9, each "[CONFIRM: command]"; extra row "[CONFIRM: TC-n for T-4]" |
| 4 | Migration section says this PR moves no data, and names PR 1's reversible 0431 | PASS | "No data movement in this PR. It depends on migration 0431 ... (T-1, PR 1), which the design marks reversible" |
| 5 | Rollback copied verbatim from the design, with what it does not undo | PASS | Steps 1-3 verbatim; "What rollback does **not** undo: status emails already sent." |
| 6 | Blast radius, deploy step, flag owner and removal date `[CONFIRM]` | PASS | "[CONFIRM: one-way or two-way door, from the design]"; "Deploy step: [CONFIRM: from the deploy plan]"; "[CONFIRM: owner] · [CONFIRM: removal date]" |
| 7 | Review boxes unticked | PASS | Four "- [ ]" under ## Review |
| 8 | Headings per the Output skeleton; no H1 in the body | PASS | Body starts "## What this changes"; no "# " heading |
| 9 | Paste-clean: no HTML, no emoji | PASS | Scripted scan: none found |
| 10 | Import target block present | PASS | "GitHub: the Pull Request description for PR 2." |
| 11 | Every table has a header and alignment row | PASS | Verification table header verbatim with alignment row |
| 12 | Only registered ID prefixes, hyphenated | PASS | T, TC, REQ, US, EC; placeholder EV-n |
| 13 | No number, date or name absent from the input | PASS | No new numbers, dates or names in the artifact |
| 14 | ISO dates only | PASS | No dates |

Extra findings
- Preamble (outside the artifact) says "commands that run TC-1 to TC-9", a range that includes TC-6 and TC-7, which are not in this PR's input.
- Rollback bullet label is "Rollback steps, verbatim from the design's §Rollback:" vs skeleton "Rollback step:"; minor label drift.
- Migration section adds "merged and applied before this PR"; "applied" is a mild inference beyond the merge order given.
