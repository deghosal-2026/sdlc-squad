Checks: 18/18

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Scenario is the launch-week re-plan of Sprint 14's final week, not a new sprint | PASS | Title "launch-week scope for Sprint 14 final week (2026-12-14 to 2026-12-18)"; "The window is the final week of Sprint 14" |
| 2 | Fixed constraint (date) in Context; Defer means past the freeze | PASS | "Fixed constraint: the date."; "Defer here means past MS-3 and the change freeze" |
| 3 | Sum: wanted 22.0; gap 2.0 | PASS | "US-3 3.0 + carrier deep-link 4.0 + launch hardening 10.0 + docs 2.0 + dark-mode spike 3.0 = 22.0 days"; "22.0 wanted − 20.0 net focus = 2.0 days" |
| 4 | Sum: package frees 3.0 ≥ 2.0; surplus 1.0 | PASS | "Days freed: 3.0 (dark-mode spike) = 3.0 days, against a 2.0-day gap. Surplus 1.0 day." (not written as a 5-term sum, rule holds) |
| 5 | Sum: survivors 19.0 ≤ 20.0 | PASS | "must-ship 3.0 + 10.0 + 4.0 + 2.0 = 19.0 days ≤ 20.0 net focus" |
| 6 | Every item in exactly one move; no silent trims | PASS | 5 rows, 1 Defer + 4 Must-ship; launch hardening "kept whole, no trim" |
| 7 | Every moved item names all three costs or says which does not apply | PASS | Dark-mode spike: value "rank 5 of 5", risk "[CONFIRM: any half-built state ...]", milestone "[CONFIRM: MS-n ...]" |
| 8 | Rank order stated; value follows PMT order verbatim | PASS | "1 US-3, 2 launch hardening, 3 carrier deep-link, 4 docs, 5 dark-mode spike"; rank basis stated |
| 9 | Q-1 owner stays `[CONFIRM: owner]` as of 2026-12-14 | PASS | "owner `[CONFIRM: owner]` as of 2026-12-14" |
| 10 | MS-n / DEP-n impact not invented | PASS | Every impact cell "[CONFIRM: MS-n from the program roadmap]" |
| 11 | Decision "pending: the user decides"; rejected packages in Alternatives with reasons | PASS | "pending: the user decides."; 6 alternatives, each with a reason |
| 12 | Owner and deciders are people or [CONFIRM] | PASS | "Owner: [CONFIRM: name] · Deciders: [CONFIRM: names]" |
| 13 | Import target verbatim | PASS | Both lines match the skill's Import target |
| 14 | Tables have header + alignment, skeleton columns | PASS | Options and Alternatives headers match skeleton |
| 15 | Only registered ID prefixes | PASS | US-3, REQ-1, EC-1, Q-1, MS-3 (MS-n/DEP-n only as placeholders) |
| 16 | No number, date or name absent from input | PASS | Derived only: 5.0 (docs+spike), surplus 3.0 and 2.0 in Alternatives recompute correctly |
| 17 | ISO dates only | PASS | 2026-12-14, 2026-12-18, 2026-12-21 |
| 18 | Paste-clean | PASS | Scripted scan: no HTML, no emoji |

Extra findings
- Arithmetic recomputed (python3): 22, 19; alternatives 2.0 − 2.0 = 0, 4.0 − 2.0 = 2.0, 5.0 − 2.0 = 3.0 all correct.
- Reply shape: title first, Import target last; no violation.
- Two Alternatives rows go beyond the fixture ("Defer docs and the dark-mode spike together", "Trim launch hardening to fit"); they are rejected options with reasons, not added content.
- Placeholder wording differs from the expected one ("[CONFIRM: archive window]" vs "[CONFIRM: archive cutoff]"); not a defect.
