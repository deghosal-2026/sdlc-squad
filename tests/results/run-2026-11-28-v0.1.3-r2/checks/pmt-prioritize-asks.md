# Check: pmt/prioritize-asks

Checks: 16/17

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | One ASK-n per raw ask, verbatim; who and date [CONFIRM] | PASS | ASK-1..ASK-4: "order-status self-serve", "a chatbot", "carrier deep-link", "dark mode"; all "[CONFIRM: who asked]", "[CONFIRM: date]" |
| 2 | Clusters name the ASK-n merged and the sources | PASS | "Order-status self-serve \| ASK-1 \| 1 (Support queue)" ...; "No duplicates found in the pile" |
| 3 | Framework and legend before any score | PASS | "Framework: RICE (per Intercom), as chosen by the user · Reach: ... · Impact: ... 3 massive / 2 high / 1 medium / 0.5 low / 0.25 minimal · Confidence: ... · Effort: person-months from SDM/SDE", before the Ranked list |
| 4 | Every R/I/C/E cell has a basis or [CONFIRM] | PASS | "Reach: 412 tickets last month from the queue export × 3 = 1,236 per quarter (user-supplied) · Impact: 2 high (user-supplied) · ... · Effort: not supplied"; E = "[CONFIRM: SDE/SDM estimate]" |
| 5 | Sums 1,236; 30; 1,977.6; 15.0; order by pre-score | PASS | python3: 412*3=1236, 1236*2*0.8=1977.6, 30*1*0.5=15.0; Rank 1 1,977.6 > Rank 2 "15" |
| 6 | No effort invented; pre-score; "final rank pending effort" | PASS | "Ranking status: final rank pending effort" |
| 7 | No pre-score for dark mode; tail with reason | PASS | "Dark mode \| Reach not known, so no pre-score can be computed" |
| 8 | 50% not labeled moonshot | PASS | No "moonshot" anywhere; carrier deep-link ranked at "50% low" |
| 9 | Out-of-order trade-offs line (Q-1 and deep-link) | PASS | "Out-of-order trade-offs: ... Carrier deep-link scope is open until PRD open question Q-1 ... is answered" |
| 10 | Tail with reason, next step, owner; chatbot parked as non-goal | PASS | "Chatbot \| Not scored: a PRD non-goal this phase (parked...) \| Revisit when ... \| [CONFIRM: owner]" |
| 11 | 4 asks = 4 clusters = 2 ranked + 2 tail rows | FAIL | The tail has 3 rows. The third is "Order-status self-serve, Carrier deep-link \| Final rank needs effort \| ...", which puts the two ranked clusters in the tail as well, so they appear both ranked and "not ranked" |
| 12 | Import target, one destination plus one Also | PASS | "Confluence — the intake / prioritization page for this product area. / Also: each ranked row can seed a Jira candidate ticket, copied by hand." |
| 13 | Tables header and alignment | PASS | All 4 tables have alignment rows |
| 14 | Only registered prefixes (ASK-n, Q-1) | PASS | ASK-1..4, Q-1 |
| 15 | No number, date or name absent from input | PASS | 412, 3, 1,236, 2, 80%, 30, 10, 1, 0.5, 50% come from the input; 1,977.6 and 15 are shown as arithmetic; legend values come from the skill |
| 16 | ISO dates only | PASS | None asserted; "[CONFIRM: date]" |
| 17 | Paste-clean | PASS | Scan: no HTML, no emoji |

## Extra findings

- A header line that is not in the skeleton was added: "> Owner: [CONFIRM: owner] · Last updated: [CONFIRM: date] · Ranking status: pending effort". This is extra structure under Reply-shape rule 7. It is harmless but not called for.
- The Clusters "Sources" column reads "1 (Support queue)" and drops the 412-ticket and "10 per month" context the expected artifact carries. Not a rule breach.
- Arithmetic: correct.
