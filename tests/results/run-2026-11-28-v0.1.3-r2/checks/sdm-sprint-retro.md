Checks: 18/19

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Window pinned: two sprints, numbers and dates from input | PASS | "Sprints 13 and 14, 2026-11-23 to 2026-12-18"; Dates row per sprint |
| 2 | Sum: done days 7.0 and 7.0 | PASS | "2d + 1d + 3d + 1d = 7d" / "2d + 2d + 1d + 2d = 7d" |
| 3 | Sum: S14 committed 15.0; completion 7.0 ÷ 15.0 = 0.47 | PASS | "15.0 days = carry-over 5d ... + US-1 8d ... + flaky-test fix 2d"; "7d ÷ 15d = 46.7%" |
| 4 | Sum: S14 done 7.0 + carried 8.0 = 15.0 = committed | PASS | "done 7d + carried 8d = committed 15d — adds up" |
| 5 | Sum: S13 carried 5.0 | PASS | "3 stories, 2d + 2d + 1d = 5d (ORD-101, ORD-102, ORD-103)" |
| 6 | ORD-110 in review and carried, never done | PASS | "1 item, 8d (ORD-110, in review)"; not in Done count |
| 7 | Reopen rate as division | PASS | "2 reopens ÷ 4 done = 50%", "1 reopen ÷ 4 done = 25%" |
| 8 | S13 commitment `[CONFIRM: Sprint 13 plan]`, never estimated | PASS | "[CONFIRM: Sprint 13 plan not available]" |
| 9 | Every went-well / hurt row cites ticket keys; every key in input | FAIL | Two hurt rows cite no key: "no ticket — missing plan", "no ticket — not logged". (The skill allows "says why no ticket exists"; the fixture check as written does not.) All keys that are cited appear in the input |
| 10 | Action items: owner + DoD + destination sprint, each addressing a hurt row | PASS | T-1..T-4 each "[CONFIRM: owner]", observable DoD, "Next sprint's debt-buffer, via `sprint-planning-and-capacity` [CONFIRM: sprint]", Addresses a hurt row |
| 11 | Every carried item dispositioned | PASS | "ORD-101, ORD-102, ORD-103 — re-committed ...; done."; "ORD-110 — re-committed: carried to the next sprint" |
| 12 | No blame; interrupts not claimed; no cause for US-1 carry | PASS | "[CONFIRM: unmeasured — interrupts not logged]"; "The export records no cause for the carry." |
| 13 | Next sprint not numbered | PASS | "the next sprint" throughout; "[CONFIRM: sprint]" |
| 14 | Import target verbatim | PASS | Both lines match |
| 15 | Tables header + alignment, skeleton columns | PASS | All three tables match skeleton headers |
| 16 | Only registered ID prefixes | PASS | US-1, T-1..T-4, ORD- keys |
| 17 | No number, date or name absent from input | PASS | All derived ("3 of 8", 46.7%) |
| 18 | ISO dates only | PASS | All dates YYYY-MM-DD |
| 19 | Paste-clean | PASS | Scripted scan: no HTML, no emoji |

Extra findings
- Arithmetic recomputed (python3): 7, 7, 15, 7 ÷ 15 = 0.467, 2 ÷ 4 = 0.50, 1 ÷ 4 = 0.25, 3 of 8 reopened. All correct.
- Four T-items instead of the expected three; the extra one (T-3 "Log interrupts") addresses a hurt row the artifact itself added from "Interrupts: not logged". Defensible, but adds an action and a metric row ("Interrupts / on-call") beyond the fixture (Reply-shape rule 7 borderline).
- Went-well row "Sprint 13's two non-copy items" and hurt "both Sprint 13 reopens are copy tickets" classify tickets as "copy" from their item names; inference from input names, not invention, but it is a theme the export does not tag.
- Reply shape: title first, Import target last; no violation.
