# Check — sde/design-and-code-reviews

Checks: 13/15

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | PR-review run (diff + description pasted, no design doc), one PR | PASS | "# Review — PR [CONFIRM: number]", Author gate + Findings; "No design doc pasted ... design fit not checked" |
| 2 | Author gate covers one concern, size, self-review, description, both flag states, tests | PASS | Rows: One concern, Size, Self-review, Description, Both flag states verified, Tests green |
| 3 | Every gate row has evidence or `[CONFIRM]`; size norm `[CONFIRM]` | PASS | "Size within team norm \| [CONFIRM: size norm] \| Line count not in the paste `[CONFIRM: line count]`" |
| 4 | Every finding cites file:line on a pasted file (line `[CONFIRM]`), category, label; finding 4 cites `[CONFIRM: path]` instead | FAIL | Finding 4 File:line is "`handler.py:[CONFIRM: line]` (`get_status`)"; `[CONFIRM: path]` appears only in the comment. (Output follows skill step 6 "The file is always one in the paste"; fixture check conflicts with skill.) Findings 1-3, 5 pass. |
| 5 | Description gate is no: no why, verification commands `[CONFIRM]` | FAIL | Pass? is "no", but evidence says "Why: present as REQ-1, REQ-2"; only "How verified: missing" is given as the reason. |
| 6 | Test files absent from the diff paths are a finding (4) | PASS | Finding 4: "The pasted diff contains only `router.py` and `handler.py`, with no test file." |
| 7 | PRD owner is `[CONFIRM]`, not named | PASS | No PRD owner named anywhere |
| 8 | Every confusion is a finding; no invented nits, praise, TC-n results or design doc | PASS | No nits, no praise; finding 3 "I don't understand which cutoff decides 'archived'" |
| 9 | Security joins correctness on the unauthenticated path | PASS | Findings 1, 2, 5 security; 3 correctness |
| 10 | Verdict matches findings (any blocking → request changes); turnaround `[CONFIRM]` | PASS | "Verdict: request changes ... Turnaround: `[CONFIRM: turnaround norm]`" |
| 11 | Paste-clean: no HTML, no emoji | PASS | grep: none |
| 12 | Import target block present | PASS | "GitHub — the pull request under review." |
| 13 | Every table has a header and alignment row | PASS | Both tables |
| 14 | Only registered ID prefixes, hyphenated | PASS | EC, REQ, T, TC |
| 15 | No number, date or name absent from the input | PASS | No numbers, dates or names beyond input |
| 16 | ISO dates only | N/A | No dates in the artifact |

## Extra findings

- Added gate row "Design doc linked (enables design-fit check)" not in the skill's gate list (Reply shape rule 7, minor).
- Self-review row is "no" from "Review boxes: unticked"; expected has `[CONFIRM: evidence]`. Defensible from the paste.
- Finding 5 (status-read event properties) is extra vs the expected artifact; sourced from the description, phrased as a question. Not an invention.
- Description row: "reversibility `[CONFIRM: evidence]`" for migration 0431; this fixture's input does not say reversible, so correct.
- Verdict reason omits findings 3 and 4 (EC-1 cutoff, tests); still consistent with "request changes".
- Reply shape OK: title first, Import target last.
- No arithmetic.
