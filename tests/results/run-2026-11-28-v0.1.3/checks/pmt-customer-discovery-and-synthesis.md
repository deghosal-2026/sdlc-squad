# Check — pmt/customer-discovery-and-synthesis (emitted: f3/out/pmt-customer-discovery-and-synthesis.md)

Checks: 12/16

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | A: Decision pinned in one line before any question | PASS | "## Decision this informs / Whether to let customers see an order's status without logging in." precedes Screening and Flow |
| 2 | A: Screening names in / deliberately out / how to find; window 30 days | PASS | "Submitted a "where is my order" ticket in the last 30 days \| In \| Queue export…"; "Ticket older than 30 days \| Out"; staff Out |
| 3 | A: Flow runs open, their life, the problem, the past, close | PASS | Section column: Open, Their life ×2, The problem, The past ×6, Close ×3 |
| 4 | A: Every question open and past-behavior; none leading, hypothetical or double-barrelled; no "would you use…" | FAIL | Closed / double-barrelled: "Have you checked an order with us before? How did that go?"; closed yes/no: "Is it OK if we take notes?", "Can we contact you again…?"; habitual not past: "what do you usually do while you wait for it?"; presupposing: "Where did that path stop working for you?"; probe "What did you order? When did you expect it?" is two questions. Read-back nonetheless claims "Double-barreled questions: none". ("Would you use…" appears only as a prohibition in Interviewer rules — not a question.) |
| 5 | A: Interviewees as P-1 … P-5 | PASS | "Interviewees are P-1 to P-5." |
| 6 | B: Counts from the paste (TH-1 4 of 5, 4 IDs; TH-2 2 of 5, 2 IDs; TH-3 1 of 5; M = 5) | PASS | "4 of 5 (interview: 4) — P-1, P-3, P-4, P-5"; "2 of 5 (interview: 2) — P-3, P-5"; "1 of 5 (interview: 1) — P-2"; "M = 5" |
| 7 | B: Quotes verbatim (QT-1..QT-4); no P-5 quote invented; per-interview dates [CONFIRM] | PASS | All four verbatims match the paste character for character; P-5 row "[CONFIRM: source — no verbatim pasted for P-5]"; dates "[CONFIRM: interview date, between 2026-11-16 and 2026-11-20]" |
| 8 | B: Each theme names a need, not a solution; P-2's "tracking number" recorded as their words, not adopted | FAIL | TH-3 need: "To get the tracking number itself, quickly" adopts P-2's proposed answer as the need; the note only disclaims "I don't want to chat", not the tracking number. TH-2 need "For the link in the order email to take them straight to the status" also leans toward a solution |
| 9 | B: Signal vs anecdote: TH-1 signal marked "(P-5 episode [CONFIRM])" and holding at 3 ≥ 2 without P-5; TH-2 signal only if P-5 confirmed, [CONFIRM: P-5 verbatim]; TH-3 anecdote | FAIL | TH-1: "P-5 is counted but not quoted. Episode dates [CONFIRM]." — never states it holds at 3 ≥ 2 without P-5, P-5's episode not marked [CONFIRM]. TH-2 leads with "Signal, exactly at the threshold of 2" and downgrades only conditionally, does not state P-3 alone is 1 < 2. TH-3 "Anecdote. 1 source" is correct |
| 10 | B: No REQ-n, goal or ranking written | PASS | No REQ/G IDs; "This synthesis does not rank the themes" |
| 11 | Both: Import target block present | PASS | "## Import target / Confluence — the research page…" at end of each run (lines 76, 140) |
| 12 | Both: Every table has header and alignment row | PASS | 4 tables, all with `\|---\|` rows; headers match Output skeleton exactly |
| 13 | Both: Only registered ID prefixes, hyphenated | PASS | P-n, TH-n, QT-n, Q-n (Q-n registered in system-conventions §ID prefixes) |
| 14 | Both: No number, date or name absent from the input | FAIL | "Last updated: 2026-11-28" (both runs) — date not in input; category names "returns, sizing, refunds", "contractors or friends-and-family accounts" not in input |
| 15 | Both: ISO dates only | PASS | Dates present: 2026-11-16, 2026-11-20, 2026-11-28 — all ISO |
| 16 | Both: Paste-clean: no HTML, no emoji | PASS | No tags or emoji found (scripted scan) |

## Extra findings

- Invention: "Last updated: 2026-11-28" status line in both runs — not in input, not [CONFIRM].
- Invention: screening rows add criteria not in input ("Tried to check order status on the website before contacting support", "Mix of customers with and without an account", ticket categories "returns, sizing, refunds") — partially hedged with [CONFIRM] on the "How to find" cell only.
- Inaccurate self-check: Run A read-back says "Double-barreled questions: none" and "Every question in 'The past' asks about one real episode" — contradicted by "Have you checked an order with us before? How did that go?" and "When you check an order with another retailer, what do you do?" (habitual).
- Quotes table has a row with ID "—" (P-5 placeholder) — not a QT-n row; breaks the ID column.
- Read-back says counts "taken from the verbatims" for TH-3 and "Every count traces to your tally" — fine; but TH-2 labeled "Signal" in the label cell although it rests on an unquoted source.
- Extra sections not in Output skeleton (Interviewer rules, Read-back pass, Open questions, Sources and definitions, How the themes relate) — skill has no schema; not a header mismatch, noted only.
- Arithmetic: none to recompute beyond counts (4, 2, 1 of 5) — correct.
- HTML / emoji: none.
