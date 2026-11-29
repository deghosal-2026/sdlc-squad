# Check — pmt/prioritize-asks (emitted: f3/out/pmt-prioritize-asks.md)

Checks: 14/17

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | One ASK-n row per raw ask, verbatim; who asked and date [CONFIRM], never invented | FAIL | Four rows, verbatims exact, dates all [CONFIRM]; but ASK-4 "Who asked" = "P-1 (1 asker; identity not recorded)" — a pseudonym minted for an unrecorded asker instead of [CONFIRM: who asked] |
| 2 | Clusters name the ASK-n merged and sources counted (no duplicates) | PASS | "Order-status self-serve \| ASK-1 \| Support queue (1 source; …)" …; "No asks were merged, because the pile has no exact duplicates." |
| 3 | Framework stated with its legend before any score | FAIL | Only the header line "Framework: RICE (Reach × Impact × Confidence ÷ Effort), reach per quarter"; no Impact / Confidence / Effort legend (3 massive / 2 high …; 100/80/50%; person-months). Labels appear only inline in cells ("2 (high)", "80% (medium)") |
| 4 | Every R/I/C/E cell carries its basis or [CONFIRM] | PASS | Basis column: "R: 412 tickets last month × 3, supplied by you … I: 2, supplied by you. C: 80% … E: not supplied"; E cells "[CONFIRM: SDE/SDM estimate]" |
| 5 | Sums 1,236; 30; 1,977.6; 15.0; rank follows pre-score | PASS | "Pre-score 1,977.6 (1,236 × 2 × 0.8)"; "Pre-score 15 (30 × 1 × 0.5)"; recomputed: 1236, 1977.6, 15.0; rank 1 > rank 2 |
| 6 | No effort invented; E [CONFIRM] on every ranked row; pre-score path; "final rank pending effort" | PASS | Both E cells "[CONFIRM: SDE/SDM estimate]"; "Ranking status: pending effort. Final rank waits on SDE/SDM estimates" |
| 7 | No pre-score for dark mode; tail with reason | PASS | Tail: "Reach is not known, so no pre-score can be computed." |
| 8 | Confidence 50% not below 50%, nothing labeled moonshot | PASS | "C: 50% … That is the floor, not below it, so this is not a moonshot." |
| 9 | Out-of-order trade-offs line present (Q-1 and the deep-link) | PASS | "Carrier deep-link (ASK-3) cannot be sized or built until PRD Q-1 … is answered." |
| 10 | Tail with reason, next step, owner; chatbot parked as PRD non-goal | PASS | "Chatbot (ASK-2) \| It is a PRD non-goal this phase … \| Keep it parked … \| [CONFIRM: owner]" |
| 11 | 4 asks = 4 clusters = 2 ranked + 2 tail | PASS | ASK-1..4; 4 cluster rows; ranked: self-serve, deep-link; tail: chatbot, dark mode |
| 12 | Import target block (one destination plus one Also: line) | PASS | "Confluence: the intake / prioritization page for the order area. / Also: each ranked row can seed a Jira candidate ticket, copied by hand." |
| 13 | Every table has header and alignment row | PASS | 4 tables; headers identical to Output skeleton |
| 14 | Only registered ID prefixes, hyphenated (ASK-n, Q-1) | PASS | ASK-1..4, Q-1, plus P-1 (registered prefix; see #1 for why its use is wrong) |
| 15 | No number, date or name absent from the input | FAIL | "Last updated: 2026-11-28" in the status line — not in input, not [CONFIRM]; "P-1" asker identity minted |
| 16 | ISO dates only (none asserted) | PASS | Only date 2026-11-28 is ISO (its presence is counted under #15) |
| 17 | Paste-clean: no HTML, no emoji | PASS | Scripted scan: none |

## Extra findings

- Invention: "Last updated: 2026-11-28" and "Owner: [CONFIRM: owner]" status line not in the skeleton; the date is unsourced.
- Invention: ASK-4 asker labeled "P-1" (not in input).
- Arithmetic approximation: "Rank 1's pre-score is about 130 times rank 2's (1,977.6 vs 15)" — exact ratio 131.84; "about 130" is loose but not wrong in direction.
- No `## Framework` section; the skeleton does not list one, but the fixture check requires the legend before scores.
- Basis column adds "[CONFIRM: unique askers per quarter]" and "×3 assumes last month is typical" caveats — not inventions.
- HTML / emoji: none. Import target present. Table headers match skeleton.
