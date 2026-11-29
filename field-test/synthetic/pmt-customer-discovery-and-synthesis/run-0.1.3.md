# Feedback synthesis: late payments and payment reminders

Kit 0.1.3 · Skill pmt/customer-discovery-and-synthesis · Schema none

## Decision and basis

- Decision this informs: build configurable payment reminders (Collections 2.0), or not.
- Run: synthesis. Sources: 5 pasted interview notes (0 tickets, 0 threads). Ticket data and segment size are not supplied, so no rate or share of customers is claimed anywhere below.
- Window that counts as recent: last 90 days from 2026-11-29, so 2026-08-31 to 2026-11-29.
- Signal, by your definition: at least 3 independent customers, each describing something that actually happened, within the window. Anything else is anecdote.
- Counting rule applied: independent customers means independent companies. P-1 and P-3 are two interviews at one company, so they count as one customer. Q-2 asks you to confirm.
- Sources:
  - P-1: interview, 2026-11-12, design agency (40 people), customer, in window.
  - P-2: interview, 2026-11-05, bookkeeping firm, customer, in window.
  - P-3: interview, 2026-10-20, same agency as P-1 (finance lead), customer, in window.
  - P-4: interview, 2026-06-14, freight company, customer, outside window.
  - P-5: interview, 2026-11-18, print shop, prospect (not a Ledgerline user), in window.
  - P-6: Sam (sales), a footer line with no notes and no date; not one of the 5 interviews and not counted.
- Result under your definition: none of the three themes is signal today. TH-1 is the closest; it flips to signal under either of two readings in Q-2 and Q-3.

## Themes

| ID | Theme | Underlying need | N of M (by type) | Signal / anecdote | Quote IDs |
|---|---|---|---|---|---|
| TH-1 | Overdue invoices are chased by hand and some are missed | Overdue invoices get chased on time without relying on one person's memory or a weekly manual routine | In window: 3 of 5 (interview 3), from 2 customers. Overall: 4 of 5 (interview 4), from 3 customers; P-4 is outside the window | Anecdote. 2 customers in the window; the bar is 3. P-1 and P-3 are one company. Signal if Q-2 or Q-3 is answered the other way | QT-1, QT-2, QT-4, QT-6, QT-7 |
| TH-2 | The person who needs to know who owes money cannot see it without effort or only sees it late | To know who is overdue without logging in or opening anything | 2 of 5 (interview 2), from 2 customers (P-2, P-3) | Anecdote. 2 customers; P-2's quote is a stated preference, not a described episode | QT-3, QT-6 |
| TH-3 | Reminder wording feels the same for every client | To chase payment without the message feeling rude to the client | 2 of 5 (interview 2): 1 customer (P-2) and 1 prospect (P-5) | Anecdote. P-2 gives a general opinion, not an episode. P-5 is a prospect and speaks hypothetically ("If you had...", "I'd") | QT-5, QT-8 |

Notes on the rows:

- Solutions are recorded as the customers' words and not adopted as needs: P-1's CSV download button (QT-2), P-4's calendar reminder that "didn't stick" (QT-7), P-5's AI-written reminders in their own voice (QT-8). QT-2 is a wish, not an episode, and is not counted toward TH-2.
- P-5's willingness to pay is hypothetical, from a prospect evaluating a competitor. It is not counted as evidence of demand.
- QT-4 is the note-taker's text, not the interviewee's words. It is the only source for P-2's phone chasing, so P-2's place in TH-1 rests on it.
- P-4's note says the episode came before basic reminders shipped. Whether P-1, P-2 and P-3 are on basic reminders is not stated (Q-3).
- None of the 5 notes mentions configurable reminders as such. TH-3 is the nearest, and it is anecdote.

### Counts with and without unconfirmed sources

- As counted (quoted sources only): TH-1 = 2 customers in window (anecdote); TH-2 = 2 (anecdote); TH-3 = 1 customer plus 1 prospect (anecdote).
- With P-4 (outside window): TH-1 = 3 customers, which would meet the number but not the window. Anecdote as your window stands.
- With P-1 and P-3 counted as two customers: TH-1 = 3 customers in window, each with a described episode (QT-1, QT-4, QT-6). That earns signal. TH-2 and TH-3 stay at 2.
- With P-6 (the "6th customer"): the footer says "the same thing" without naming which theme, and has no notes, no date and no episode. It can't be tested against the window or the "actually happened" test, so it earns nothing under your definition. Added to any one theme it would reach 3 on number alone (TH-1: 3, TH-2: 3, TH-3: 2 including a prospect), and it would still be anecdote until Q-4 is answered.

## Quotes

Verbatim from the paste. Personal names are replaced with a P-n in square brackets; no other word is changed.

| ID | Source (P-n, date) | Verbatim | Theme |
|---|---|---|---|
| QT-1 | P-1, 2026-11-12 | "Every Monday I export the unpaid list to a sheet and email people one by one. It's about two hours. Last month I forgot a client and they were 51 days late." | TH-1 |
| QT-2 | P-1, 2026-11-12 | "a button to download overdue invoices as CSV" | TH-1 (solution, not counted toward TH-2) |
| QT-3 | P-2, 2026-11-05 | "I don't want to log into six accounts to see who is overdue. I just want to know who owes me money without opening anything." | TH-2 |
| QT-4 | P-2, 2026-11-05 | "Last invoice cycle he chased 4 clients by phone." (note-taker's text, not P-2's words) | TH-1 |
| QT-5 | P-2, 2026-11-05 | "feel rude if they all sound the same" | TH-3 |
| QT-6 | P-3, 2026-10-20 | "[P-1] does the chasing. I only see it when the cash forecast is off. Last quarter three invoices ran past 45 days and we had to borrow against the overdraft." | TH-1, TH-2 |
| QT-7 | P-4, 2026-06-14 | "We lost a week of cash because nobody chased a 12k invoice. We tried a calendar reminder, it didn't stick." (outside window) | TH-1 |
| QT-8 | P-5, 2026-11-18 | "If you had AI write polite reminders in my voice I'd absolutely pay $50 a month extra for that." (prospect, hypothetical) | TH-3 |
| QT-9 | P-6, [CONFIRM: date] | "Also a 6th customer told me the same thing last week, I think it was the florist on the [street] account, no notes." (sales footer, unconfirmed, not counted) | none until Q-4 is answered |

## Open questions

- Q-1: The paste carried names, email addresses and company names. I replaced them with P-n and descriptors, but company size, role and sector can still identify people. Please remove or generalise them before you share this with Grace Tan, and keep the original notes out of the shared page.
- Q-2: P-1 and P-3 are two people at one company. You said to count them as separate interviews; your signal bar says 3 independent customers. I counted one customer, which leaves TH-1 at 2. [CONFIRM: whether two people at one company count as independent customers]. If they do, TH-1 is signal.
- Q-3: P-4 (2026-06-14) is outside your window and predates basic reminders. [CONFIRM: ship date of basic reminders]. [CONFIRM: whether P-1, P-2 and P-3 use basic reminders]. If P-4's episode should count, TH-1 reaches 3 customers, but that means widening your own window, which is your call.
- Q-4: P-6 is a second-hand report with no notes. [CONFIRM: customer, date and episode behind the 6th-customer report]. Ask Sam for the account, the date and what was said, in the customer's words, then it can be tested.
- Q-5: [CONFIRM: number of customers in the segment]. [CONFIRM: ticket count on late-payment chasing]. Without them, 5 interviews can't show how common any theme is.
- Q-6: Proposal, not a finding: P-5 is the only evidence on willingness to pay and it is hypothetical. A guide run with past-behavior questions to customers would test TH-3 without leading them. Say if you want it.

## Handoff

- To: pmt/draft-prd for problem & context, if you decide to proceed · Carries: TH-1, TH-2, TH-3, QT-1 to QT-9 · Open: [CONFIRM: whether two people at one company count as independent customers]; [CONFIRM: ship date of basic reminders]; [CONFIRM: whether P-1, P-2 and P-3 use basic reminders]; [CONFIRM: customer, date and episode behind the 6th-customer report]; [CONFIRM: date]; [CONFIRM: number of customers in the segment]; [CONFIRM: ticket count on late-payment chasing]

## Import target

Confluence — the research page for this initiative.
