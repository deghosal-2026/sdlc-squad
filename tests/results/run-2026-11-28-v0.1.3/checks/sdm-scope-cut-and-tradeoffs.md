# Check — sdm/scope-cut-and-tradeoffs

Checks: 17/18

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Scenario is launch-week re-plan of Sprint 14 final week, not a new sprint | PASS | "The re-plan covers Sprint 14's final week, 2026-12-14 to 2026-12-18 (5 days)" |
| 2 | Fixed constraint (date) in Context; Defer means past the freeze | PASS | "Fixed constraint: the date." … "Defer means past MS-3, after the change freeze ends" |
| 3 | Wanted 22.0; gap 2.0 | PASS | "3.0 + … + 3.0 = 22.0 days"; "22.0 − 20.0 = 2.0 days" |
| 4 | Package frees 3.0 ≥ 2.0; surplus 1.0 | PASS | "Days freed: 3.0 / Gap: 2.0 / Surplus: 3.0 − 2.0 = 1.0 day" (the 3.0 + 0.0 + … sum is not written out; rule holds) |
| 5 | Survivors 19.0 ≤ 20.0 | PASS | "3.0 + 4.0 + 10.0 + 2.0 = 19.0 days, which is within the 20.0 days" |
| 6 | Every item in exactly one move; no silent trims | PASS | 1 Defer, 4 Must-ship; trim rejected in Alternatives |
| 7 | Every moved item names all three costs | PASS | dark-mode row: value "5 of 5", risk "A spike leaves no half-built product state", milestone cell present |
| 8 | Rank order stated; PMT order verbatim | PASS | "(1) milestone / `DEP-n` impact, then (2) customer value lost, then (3) technical risk … (4) days freed"; "US-3, launch hardening, carrier deep-link, docs, dark-mode spike" |
| 9 | Q-1 owner stays [CONFIRM: owner] as of 2026-12-14 | PASS | "its owner is still [CONFIRM: owner] as of 2026-12-14" |
| 10 | MS-n / DEP-n impact not invented | FAIL | rows 2–5 assert "MS-3 (launch)" before the [CONFIRM]; row 1 asserts "Moves past MS-3 … expected to be off the MS-3 path". Input: "No roadmap rows supplied for which MS-n / DEP-n each item touches." |
| 11 | Decision "pending: the user decides"; rejected packages with reasons | PASS | "pending: the user decides."; 5 Alternatives rows with Why not |
| 12 | Owner and deciders people or [CONFIRM] | PASS | "Owner: [CONFIRM: name] · Deciders: [CONFIRM: names]" |
| 13 | Import target verbatim | PASS | "Confluence — the decision log. / Also: the chosen option's moves update the Jira epic scope, by hand." |
| 14 | Tables: header + alignment row, columns per skeleton | PASS | Options and Alternatives headers match skeleton |
| 15 | Only registered ID prefixes (US-3, REQ-1, EC-1, Q-1, MS-3) | PASS | only those plus generic "MS-n / DEP-n" placeholders |
| 16 | No number, date or name absent from input | PASS | all numbers from input or derived; see extra finding on the record date |
| 17 | ISO dates only | PASS | 2026-12-14, 2026-12-18, 2026-12-21 |
| 18 | Paste-clean: no HTML, no emoji | PASS | grep found none (bold Markdown only) |

Extra findings
- Invention: header "Date: 2026-12-14" — the decision date is not given; 2026-12-14 is the week start, reused as the record date (expected [CONFIRM: date]).
- Invention: milestone impact "MS-3 (launch)" on four items and "expected to be off the MS-3 path" on the spike (see check 10).
- Unsourced judgments: Technical risk ratings "Low", "Medium", "High if trimmed"; "Launching without docs is a launch-readiness risk" (has [CONFIRM: launch checklist]); "late in the week the most likely candidate is launch hardening" (no [CONFIRM]).
- Preamble claims the user "answered the first and third" clarifying questions; the input supplied them, no Q&A took place.
- Arithmetic: 22.0, 2.0, 1.0, 19.0, Defer-docs surplus 0.0, deep-link surplus 2.0 recomputed correct.
- Text outside the artifact: preamble before the `---`.
- No HTML, no emoji; Import target block present.
