# Check — uxd/plan-usability-test (emitted artifact vs tests/uxd/plan-usability-test/fixture.md)

Checks: 14/16

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | All plan-run schema sections present, in schema order | PASS | header, Objective & decision, Method & logistics, Participants, Tasks, Measures & severity scale, Open questions, Import target, in that order |
| 2 | Header Run: plan, Owner Priya Nair, Last updated 2026-12-02, Tests FL-1 and FL-2 | PASS | "Owner: Priya Nair · Last updated: 2026-12-02 · Run: plan · / > Tests: FL-1 / ST-2, ST-4; FL-2 / ST-3" (also lists ST-4; see extra findings) |
| 3 | One decision, as given in the input | PASS | "Whether FL-1 and FL-2 ship as specified or change before MS-3." |
| 4 | Method, 30 minutes, 2026-12-08 to 2026-12-09, moderator, read-back 2026-12-10 from input; consent `[CONFIRM: consent terms]` | PASS | "Moderated, remote"; "30 minutes per session"; "2026-12-08 to 2026-12-09"; "Priya Nair"; "2026-12-10"; "[CONFIRM: consent terms]" |
| 5 | DAT observer `[CONFIRM: name]`; recruiter `[CONFIRM: recruiter]` | FAIL | Recruiter "[CONFIRM: recruiter]" holds; DAT observer is "[CONFIRM: DAT observer name]", not `[CONFIRM: name]` (literal label mismatch; meaning intact) |
| 6 | Participants: 5, include and exclude from input; no participant named | PASS | "5"; "Customers who raised a \"where is my order\" ticket in the last 30 days"; "Anyone from the 2026-11-16 to 2026-11-20 interviews"; no names |
| 7 | UT-1 to UT-4 are scenarios, each tied to an FL-n and ST-n, not re-numbered | PASS | Task text verbatim from input; Tests "FL-1 / ST-2", "FL-1 / ST-2", "FL-2 / ST-3", "FL-1 / ST-2" |
| 8 | Success criteria are the input's own; every threshold `[CONFIRM: pass threshold]` except UT-4; none proposed | PASS | UT-1..UT-3 "[CONFIRM: pass threshold]"; UT-4 "None — probe task" |
| 9 | Severity scale `[CONFIRM: severity scale]` with the kit's three labels as default | FAIL | "Severity scale: none was supplied, so the read-back will use the kit's three labels" — labels Blocker/Major/Minor present, but no `[CONFIRM: severity scale]` token |
| 10 | No read-back content | PASS | no P-n results, counts or UI-n |
| 11 | Import target block present | PASS | "## Import target / Confluence — the research page for this initiative." |
| 12 | Every table has a header and alignment row | PASS | four tables, all with `\|---\|` rows |
| 13 | Only registered ID prefixes, hyphenated | PASS | UT-1..UT-4, Q-1..Q-5, FL-1, FL-2, ST-2, ST-3, ST-4, MS-3; all registered |
| 14 | No number, date or name absent from the input | PASS | 5, 30, 3 and dates 2026-12-02/08/09/10, 2026-11-16/20 all from input; names Priya Nair, Rina Shah from input |
| 15 | ISO dates only | PASS | all dates YYYY-MM-DD |
| 16 | Paste-clean: no HTML, no emoji | PASS | grep for tags and 4-byte characters: none; uses Markdown bold only |

## Extra findings

- Header "Tests" lists ST-4, which no UT-n tests (the artifact itself admits this in Q-5: "no task reaches it"). Header claims coverage the plan does not have.
- Q-2 needed-by "[CONFIRM: date] — recruiting has to finish before 2026-12-08" adds an inferred constraint; date is from input, so not invention, but it is the agent's inference in a placeholder cell.
- Open questions assign "Before the first session, 2026-12-08" as needed-by for Q-1, Q-3, Q-4, Q-5 — derived from the input's session dates, as the reference does; not invented.
- Severity scale not supplied is not raised as a Q-n (acceptable: skill step 7 covers only items that block running the sessions).
- No accessibility standard asserted; no pass threshold proposed.
- Reply shape: first line is the `#` title; last block is `## Import target`; nothing before or after. No violation.
