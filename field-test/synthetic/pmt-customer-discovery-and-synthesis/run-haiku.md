# Feedback synthesis: late payments and configurable reminders (Collections 2.0)

Kit 0.1.3 · Skill pmt/customer-discovery-and-synthesis · Schema none

Decision this research informs: build configurable payment reminders (Collections 2.0) or not. The decision is the user's. This synthesis gives evidence only and does not recommend either way.

Window: last 90 days from 2026-11-29, so 2026-08-31 to 2026-11-29. Signal: at least 3 independent customers, each describing a concrete past episode, inside the window.

Sources: 5 notes pasted. Interviewees are P-1 to P-5. Org A is the customer company in Notes 1 and 3 (one company, two interviews). Org B is the customer in Note 2. Org C is the customer in Note 4. P-5 is a prospect who has not used the product.

## Themes

| ID | Theme | Underlying need | N of M (by type) | Signal / anecdote | Quote IDs |
|---|---|---|---|---|---|
| TH-1 | Overdue invoices are chased by hand, and the chasing takes recurring staff time | Stop spending staff time on manual overdue follow-up each cycle | 2 of 5 (interview 2); 2 independent customers (org A, org B) | Anecdote: 2 independent customers, below the 3 required | QT-1, QT-3, QT-6, QT-8 |
| TH-2 | Late invoices hurt cash, and some are forgotten until very late | Know about late invoices early enough to keep cash predictable | 2 of 5 (interview 2); 1 independent customer (org A) | Anecdote: 1 independent customer | QT-2, QT-7 |
| TH-3 | No single view of who owes across client accounts | See who owes money without opening each account | 1 of 5 (interview 1) | Anecdote: single source | QT-4 |
| TH-4 | Reminders that all sound the same feel rude | Reminders whose tone fits each client | 1 of 5 (interview 1) | Anecdote: single source | QT-5 |
| TH-5 | An earlier reminder attempt did not hold | Reminders that actually get acted on | 0 of 5 counted; 1 source excluded (Note 4, outside window) | Anecdote: outside window | QT-10 |

Counting notes:

- TH-1: Note 3 (P-3) says "Dana does the chasing." That describes a standing practice, not a concrete past episode of P-3's own, so it is supporting evidence and is not counted.
- TH-2: Note 4 (P-4) describes a lost week of cash, but it is dated 2026-06-14, outside the window, so it is excluded.
- Reading the interview count instead of the customer count (the user's note treats Notes 1 and 3 as two interviews): TH-1 and TH-2 each reach 2. No theme reaches 3 under either reading.
- Sales footer in Note 5: it reports a 6th customer with "the same thing". No notes, no date, and the "same thing" is the hypothetical in QT-11. It is not counted. Counted with it or without it, the label stays anecdote. It would count as a third independent customer only if its notes described a concrete past late-payment episode inside the window. See Q-2.

## Quotes

| ID | Source (P-n, date) | Verbatim | Theme |
|---|---|---|---|
| QT-1 | P-1, 2026-11-12 | Every Monday I export the unpaid list to a sheet and email people one by one. It's about two hours. | TH-1 |
| QT-2 | P-1, 2026-11-12 | Last month I forgot a client and they were 51 days late. | TH-2 |
| QT-3 | P-1, 2026-11-12 | a button to download overdue invoices as CSV | TH-1 (proposed solution, recorded as the speaker's words, not adopted as the need) |
| QT-4 | P-2, 2026-11-05 | I don't want to log into six accounts to see who is overdue. I just want to know who owes me money without opening anything. | TH-3 |
| QT-5 | P-2, 2026-11-05 | feel rude if they all sound the same | TH-4 (quoted fragment in the note) |
| QT-6 | P-2, 2026-11-05 | Last invoice cycle he chased 4 clients by phone. | TH-1 (note narration, not in quotation marks) |
| QT-7 | P-3, 2026-10-20 | Last quarter three invoices ran past 45 days and we had to borrow against the overdraft. | TH-2 |
| QT-8 | P-3, 2026-10-20 | Dana does the chasing. | TH-1 (supporting only, not counted; contains a colleague's first name, see Q-1) |
| QT-9 | P-4, 2026-06-14 | We lost a week of cash because nobody chased a 12k invoice. | Excluded: outside window |
| QT-10 | P-4, 2026-06-14 | We tried a calendar reminder, it didn't stick. | TH-5 (outside window, not counted) |
| QT-11 | P-5, 2026-11-18 | If you had AI write polite reminders in my voice I'd absolutely pay $50 a month extra for that. | None: excluded (prospect, hypothetical, solution-shaped) |

## Signal vs. anecdote, against your definition

- No theme reaches signal. The largest count is 2 independent customers (TH-1), against a bar of 3.
- TH-2 has one independent customer, so it is anecdote even though two interviews mention it.
- TH-3, TH-4 and TH-5 each rest on one source or on an out-of-window source.
- The sales footer and QT-11 do not change the labels (see the counting notes above).

## Open questions

- Q-1: Redact before sharing this artifact outside the team. The paste contains interviewee names and email addresses, customer company names (including the references in Note 1, Note 3 and the Note 5 footer), a colleague's first name inside QT-8, and an account reference in the Note 5 footer. Owner: [CONFIRM: owner]. Needed by: [CONFIRM: date].
- Q-2: Note 5 footer: which customer is the "6th customer", what date was the conversation, and does it describe a concrete past late-payment episode inside the window? Not counted until answered. Source: sales footer, no notes. Date: [CONFIRM: date].
- Q-3: How many customers are in the late-payment segment? Needed to turn counts into a share of the segment. [CONFIRM: segment size]
- Q-4: Ticket or support data on late payments: none supplied. [CONFIRM: ticket data source and window]
- Q-5: For the signal bar, is the unit the independent customer (applied here) or the interview (the reading the user's note suggests for Notes 1 and 3)? No theme reaches 3 under either reading, so the labels do not change, but the rule should be stated. [CONFIRM: unit]
- Q-6: Window boundary: is 2026-08-31 included? [CONFIRM: boundary]

Owners and needed-by dates: [CONFIRM]

Proposed: run the customer guide (the guide run of this skill) with customers outside org A and org B, aimed at late-payment episodes in the window, before deciding. Reason: the signal bar is 3 independent customers and the current maximum is 2.

## Handoff

- To: pmt/draft-prd, problem and context section · Carries: TH-1, TH-2, TH-3, TH-4, TH-5 with QT-1 to QT-10 (QT-11 excluded) · Open: Q-1 (redaction, blocking before any sharing), Q-2 (sales footer, blocking for the segment count), Q-3, Q-4, Q-5, Q-6, owners and needed-by dates [CONFIRM]

## Import target

Confluence — the research page for this initiative.
