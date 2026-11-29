# Check: pmt/customer-discovery-and-synthesis

Checks: 15/16

| # | Check | Result | Evidence |
|---|---|---|---|
| A1 | Decision pinned in one line before any question | PASS | "## Decision this research informs / Whether to let customers see an order's status without logging in." (line 5), before the Flow table |
| A2 | Screening in/out, how to find, 30-day window | PASS | "Submitted a support ticket about an order's status in the last 30 days \| In \| Support queue export..."; "Last ticket older than 30 days \| Out"; staff Out |
| A3 | Flow runs open, their life, problem, past, close | PASS | Section column: Open, Open, Their life, The problem x2, The past x3, Close x2 |
| A4 | Every question open, past-behavior; none leading/hypothetical/double-barrelled; no "would you use" | FAIL | Some questions assume the answer, which skill step 4 forbids: "Walk me through every step you took between placing that order and contacting support." assumes the order the person just described led to a ticket; the probe "How long did it take before you knew where the order was?" assumes they found out; the probe "What had you tried just before that?" assumes they tried something. No "would you use" (pass on that part) |
| A5 | Interviewees as P-1 ... P-5 | PASS | "Interviewees are recorded as P-1 to P-5 in the notes" |
| B1 | Counts: TH-1 4/5, TH-2 2/5, TH-3 1/5, M = 5 | PASS | "With P-5: 4 of 5 (interview: P-1, P-3, P-4, P-5)"; "With P-5: 2 of 5 (interview: P-3, P-5)"; "1 of 5 (interview: P-2)"; "M = 5 interviews" |
| B2 | Quotes verbatim (QT-1..QT-4), no P-5 quote invented, dates [CONFIRM] | PASS | All 4 verbatims match the paste exactly; "P-1, `[CONFIRM: date between 2026-11-16 and 2026-11-20]`"; no QT for P-5 |
| B3 | Themes name needs; P-2's tracking number recorded as their words | PASS | TH-3 need: "To know where the order is without a conversation. The tracking number is the customer's proposed solution, recorded as their words, not adopted as the need" |
| B4 | Signal vs anecdote per stated definition | PASS | TH-1 "Signal with P-5 (4 of 5 meets at least 2). Signal without P-5 (3 of 5...)"; TH-2 "Anecdote without P-5 (1 of 5, single source)"; TH-3 "Anecdote (single source...)". Wording differs from the expected: the literal `[CONFIRM: P-5 verbatim]` is missing from the TH-2 row (P-5 is handled by Q-1 with `[CONFIRM: source]`) |
| B5 | No REQ-n, goal or ranking | PASS | "This synthesis writes no requirements and does not rank the themes." No REQ-/G- found |
| C1 | Import target block present | PASS | Both runs end "## Import target / Confluence — the research page for this initiative." |
| C2 | Every table has header and alignment row | PASS | All 4 tables have a `\|---\|` row |
| C3 | Only registered ID prefixes | PASS | P-n, TH-n, QT-n, Q-n only |
| C4 | No number, date or name absent from input | PASS | Numbers: 412, 65%, 30, five, 2026-11-16/20, all from input; new gaps are [CONFIRM] |
| C5 | ISO dates only | PASS | 2026-11-16, 2026-11-20 only |
| C6 | Paste-clean: no HTML, no emoji | PASS | Scan: no tags, no emoji |

## Extra findings

- Run A screening adds criteria that are not in the input. It narrows "support-ticket submitters" to "about an order's status" and adds a row "Both submitters who have an account and submitters who do not \| In (recruit from both)". Both are marked [CONFIRM], but they are additions under Reply-shape rule 7; a Q-n proposal would fit better.
- Run B adds a TH-1 caveat that is not in the input: "Each quote describes a past episode". QT-2 is labelled as having "no concrete past episode", which is a fair reading.
- Reply shape: first line is the `#` title and the reply ends on the Import target block. Two artifacts in one reply match the two-run fixture.
- Arithmetic: no errors.
