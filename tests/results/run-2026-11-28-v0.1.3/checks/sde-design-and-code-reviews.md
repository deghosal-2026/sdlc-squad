Checks: 13/16

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | PR-review run (diff + description pasted, no design doc), one PR | PASS | "So this is the default PR-review run"; "Design fit was not checked: no design doc was pasted" |
| 2 | Author gate covers one concern, size, self-review, description, both flag states, tests | PASS | Rows: One concern, Size within team norm, Author self-review done, Description a stranger can follow, Both flag states verified, Tests green (+ CODEOWNERS) |
| 3 | Every gate row has evidence from the paste or `[CONFIRM]`; size norm `[CONFIRM]` | PASS | "Size within team norm | [CONFIRM: size norm] | ... `[CONFIRM: lines changed]`"; every Evidence cell filled |
| 4 | Every finding cites file:line on a pasted file (line `[CONFIRM]`), a category and a label; finding for absent tests cites `[CONFIRM: path]` | FAIL | Finding 5 "PR description, §Rollback" and finding 8 "PR description" are not file:line; finding 7 "[CONFIRM: path:line]" names no pasted file. Tests finding (6) correctly "tests ([CONFIRM: path])" |
| 5 | Description gate is no: no why, verification commands `[CONFIRM]` | FAIL | "Description a stranger can follow | partly | What changes, why (REQ-1, REQ-2, EC-1) ... are all stated" — scores partly and claims a why is present |
| 6 | Test files absent from the diff paths are a finding | PASS | Finding 6: "There are no test-file paths, commands or CI output for TC-1..TC-5, TC-8 and TC-9" (blocking) |
| 7 | PRD owner is `[CONFIRM]`, not named | PASS | "Confirm the cutoff with the requirement owner `[CONFIRM: owner]`" |
| 8 | Every confusion is a finding; no invented nits, praise, TC-n results or design doc | FAIL | Finding 8: "nit | Praise: a clear out-of-scope line ... That is what makes the PR reviewable at all."; finding 5 also "is stated, which is good." |
| 9 | Security joins correctness on the unauthenticated path | PASS | Findings 1-3 category "security" on route, `{state, eta}` limit, `order_ref` enumeration |
| 10 | Verdict matches the findings (any blocking → request changes); turnaround `[CONFIRM]` | PASS | "Verdict: request changes. There are six blocking findings ... Turnaround: [CONFIRM: turnaround norm]" (6 blocking rows counted: 1-6) |
| 11 | Paste-clean: no HTML, no emoji | PASS | Scripted scan: none found |
| 12 | Import target block present | PASS | "GitHub — the pull request under review ([CONFIRM: number])." |
| 13 | Every table has a header and alignment row | PASS | Both tables have alignment rows |
| 14 | Only registered ID prefixes, hyphenated | PASS | EC-1, REQ-1/2, T-2..4, TC-1/5/8/9 |
| 15 | No number, date or name absent from the input | PASS | No new numbers, dates or names; "PR 1 → this PR → PR 3" is from the description |
| 16 | ISO dates only | PASS | No dates in the artifact |

Extra findings
- Self-review gate set to "no" from "Review boxes: unticked"; the expected artifact treats this as `[CONFIRM: evidence]`. An unticked box is not proof the review was not done; this is an inference.
- Import target block carries extra instructions ("Findings 1–7 go in as review comments ..."), but findings 5, 7 and 8 have no file:line to attach to.
- Finding 3 (`order_ref` enumeration, rate limit) is not in the input; it is phrased as a question with `[CONFIRM]`, so not counted as invention.
- Preamble and closing note sit outside the artifact.
- Arithmetic: "six blocking", "Four are on the unauthenticated ... path" both recount correctly.
