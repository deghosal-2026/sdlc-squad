# Check — uxd/plan-usability-test (emitted: f3/out/uxd-plan-usability-test.md)

Checks: 14/16

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | All plan-run sections present, in schema order | PASS | Header, `## Objective & decision`, `## Method & logistics`, `## Participants`, `## Tasks`, `## Measures & severity scale`, `## Open questions`, `## Import target` (lines 7-60) |
| 2 | Header: Run: plan, Owner Priya Nair, Last updated 2026-12-02, Tests FL-1 and FL-2 | PASS | "Owner: Priya Nair · Last updated: 2026-12-02 · Run: plan · Tests: FL-1 / ST-2, ST-4; FL-2 / ST-3" |
| 3 | One decision, as given in the input | PASS | "whether FL-1 and FL-2 ship as specified or change before MS-3" |
| 4 | Method, 30 minutes, 2026-12-08 to 2026-12-09, moderator, read-back 2026-12-10 from input; consent `[CONFIRM: consent terms]` | PASS | "Moderated, remote", "30 minutes per session", "2026-12-08 to 2026-12-09", "Priya Nair", "2026-12-10", "[CONFIRM: consent terms]" |
| 5 | DAT observer is `[CONFIRM: name]`; recruiter is `[CONFIRM: recruiter]` | FAIL | Recruiter "[CONFIRM: recruiter]" holds, but observer is "[CONFIRM: DAT observer name]", not `[CONFIRM: name]` (tag mismatch only; substance holds) |
| 6 | Participants: 5, include and exclude from input; no participant named | PASS | "5"; "Customers who raised a "where is my order" ticket in the last 30 days"; "Anyone from the 2026-11-16 to 2026-11-20 interviews"; no names |
| 7 | UT-1..UT-4 are scenarios (goal, not control), each tied to an FL-n and ST-n from input, not re-numbered | PASS | UT-1 "find out whether your order has shipped" FL-1 / ST-2; UT-2 FL-1 / ST-2; UT-3 FL-2 / ST-3; UT-4 "FL-1 / ST-2 [CONFIRM: ...]"; numbered 1-4 as input |
| 8 | Success criteria the input's own; every threshold `[CONFIRM: pass threshold]` except UT-4; none proposed | PASS | UT-1..UT-3 "[CONFIRM: pass threshold]"; UT-4 "None (probe)"; criteria match input (UT-1 adds "from the moderator") |
| 9 | Severity scale is `[CONFIRM: severity scale]` with kit's three labels as default | FAIL | No `[CONFIRM: severity scale]` marker: "you did not supply one, so this plan uses the kit's three labels until you replace them". The labels are present (Blocker / Major / Minor) and Q-5 asks about the scale |
| 10 | No read-back content: no P-n results, no counts, no UI-n | PASS | No results, counts or UI-n; P-n mentioned only in the preamble ("Participants will be P-1 … P-n") |
| 11 | Import target block present | PASS | "## Import target / Confluence — the research page for this initiative." |
| 12 | Every table has a header and alignment row | PASS | All 4 tables have `|---|` rows (lines 15, 27, 35, 52) |
| 13 | Only registered ID prefixes, hyphenated | PASS | UT, Q, FL, ST, MS, P all registered; extra IDs vs listed set: ST-4 (from input), Q-5 |
| 14 | No number, date or name absent from the input | PASS | 5, 30, dates 2026-12-02/08/09/10, 2026-11-16/20, 3 ("× 3"), Priya Nair, Rina Shah all in input |
| 15 | ISO dates only | PASS | All dates YYYY-MM-DD |
| 16 | Paste-clean: no HTML, no emoji | PASS | grep for HTML tags and emoji ranges: none |

## Extra findings

- Not one clean artifact: a chat preamble (lines 1-3) precedes the title, and a "Notes on this draft" block follows the Import target (lines 62-71). The artifact does not end with its Import-target block.
- The header "Tests" lists ST-4, but no UT-n tests it. The postscript admits this ("none of your four tasks reaches it").
- Q-3 and Q-5 have the owner "Priya Nair", which is inferred, not given. Q-3, Q-4 and Q-5 have the needed-by date "2026-12-08". That date is from the input, but tying it to these questions is inferred (the fixture does the same for Q-1, Q-2 and Q-4).
- UT-1's success criterion adds "from the moderator" to the input's "no help". The scenario adds "You have an email about your order." These are small changes to the input's wording.
- No accessibility standard asserted, no pass threshold invented, table headers match the skeleton/schema exactly, Import target present, no HTML or emoji.
