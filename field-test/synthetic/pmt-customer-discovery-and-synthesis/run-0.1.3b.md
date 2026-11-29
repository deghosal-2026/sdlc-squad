# Feedback synthesis: late-payment interviews for the Collections 2.0 decision

Kit 0.1.3 · Skill pmt/customer-discovery-and-synthesis · Schema none

Decision this informs: build configurable payment reminders (Collections 2.0), or not. This artifact is evidence only; it makes no build recommendation and writes no requirements.
Window that counts as recent: 2026-08-31 to 2026-11-29 (90 days back from 2026-11-29, as you stated).
Signal definition (yours): at least 3 independent customers, each describing something that actually happened, within the window. Anything else is anecdote.
Sources counted (M = 5): five interview notes, P-1 to P-5 (P-5 is a prospect, not a customer). Ticket data and segment size were not supplied, so these counts say nothing about how common any theme is.

## Themes

| ID | Theme | Underlying need | N of M (by type) | Signal / anecdote | Quote IDs |
|---|---|---|---|---|---|
| TH-1 | Chasing overdue invoices is manual, and invoices slip through | To have overdue invoices chased consistently, without relying on one person remembering to do it by hand | 3 of 5 (interview 3: P-1, P-2, P-3); 2 independent customers, because P-1 and P-3 are the same company (see Q-2). P-2's "chased 4 clients by phone" is the note-taker's line, not a quote. P-3's episode date is [CONFIRM: date of the P-3 "last quarter" episode] (see Q-4). P-4 would add a third customer but is outside the window (see Q-3) | Anecdote: 2 independent customers in the window, 3 needed | QT-1, QT-2, QT-3 (P-1's proposed solution, recorded as their words, not adopted), QT-7 |
| TH-2 | Owners and finance leads cannot see who owes them money without effort | To know who is overdue, early, without logging into each account or waiting for the cash forecast to go off | 2 of 5 (interview 2: P-2, P-3); 2 independent customers | Anecdote: 2 independent customers, 3 needed | QT-4, QT-6 |
| TH-3 | Reminders that all sound the same feel rude; one prospect wants them written in their own voice | To chase without souring the client relationship | 2 of 5 mentions (interview 2: P-2, P-5); 1 qualifies. P-5 is a prospect who has not used the product and speaks hypothetically, so no past episode is described | Anecdote: single qualifying source, no concrete past episode | QT-5, QT-9 |
| TH-4 | Late payment has caused cash shortfalls | To avoid cash gaps caused by unchased invoices | 1 of 5 in the window (P-3; episode date see Q-4). P-4 describes the same thing but is outside the window | Anecdote: 1 customer in the window | QT-7, QT-8 |

Counts are per theme and not additive: P-3 supports TH-1, TH-2 and TH-4.

## Quotes

| ID | Source (P-n, date) | Verbatim | Theme |
|---|---|---|---|
| QT-1 | P-1, 2026-11-12 | "Every Monday I export the unpaid list to a sheet and email people one by one. It's about two hours." | TH-1 |
| QT-2 | P-1, 2026-11-12 | "Last month I forgot a client and they were 51 days late." | TH-1 |
| QT-3 | P-1, 2026-11-12 | "a button to download overdue invoices as CSV" (a proposed solution, said as "it would be great if"; recorded as their words, not adopted as the need) | TH-1 |
| QT-4 | P-2, 2026-11-05 | "I don't want to log into six accounts to see who is overdue. I just want to know who owes me money without opening anything." | TH-2 |
| QT-5 | P-2, 2026-11-05 | "feel rude if they all sound the same" (a fragment from the note; the full sentence is not in the paste) | TH-3 |
| QT-6 | P-3, 2026-10-20 | "I only see it when the cash forecast is off." (the sentence before it names a person, so it is left out here; see Q-1) | TH-2 |
| QT-7 | P-3, 2026-10-20 | "Last quarter three invoices ran past 45 days and we had to borrow against the overdraft." | TH-1, TH-4 |
| QT-8 | P-4, 2026-06-14 (outside the window) | "We lost a week of cash because nobody chased a 12k invoice. We tried a calendar reminder, it didn't stick." | TH-4 |
| QT-9 | P-5, 2026-11-18 (prospect) | "If you had AI write polite reminders in my voice I'd absolutely pay $50 a month extra for that." (hypothetical; a stated willingness, not evidence of what they would pay) | TH-3 |

Unconfirmed source, not counted: the sales footer mentions a "6th customer" who "told me the same thing last week" (the florist on the Pine St account, "I think", no notes). There is no quote, no date, and no stated theme, because "the same thing" could refer to the Note 5 ask or to something else. Counts with and without it:

- Without it (used above): TH-1 has 2 independent customers, so anecdote.
- With it attached to TH-1: 3 independent customers by count. It would still be anecdote, because the source has no quote, no date and no concrete past episode to check against the window. It would earn the signal label only if Sam supplies notes that meet your definition (see Q-5).
- TH-3: the label is anecdote with or without it.

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | The paste carried personal data: two contact names, two email addresses, a prospect name and company names. Please remove names, emails and company names from the source notes before sharing them anywhere. This artifact uses P-1 to P-5 only. | — | — |
| Q-2 | P-1 and P-3 are the same company. Your definition says "3 independent customers", so I counted them as one customer, which gives TH-1 two customers and the label anecdote. Counted as two interviews, TH-1 would have 3 and would be signal. Which do you want? [CONFIRM: whether P-1 and P-3 count as one customer or two] | — | — |
| Q-3 | P-4 (2026-06-14) is 168 days before 2026-11-29, outside your 90-day window, so it is not counted. You say it predates basic reminders. If you widen the window to include it, TH-1 would reach 3 independent customers (P-1/P-3, P-2, P-4) and would earn signal, and TH-4 would have 2. Do you want to keep the window or widen it? [CONFIRM: window] | — | — |
| Q-4 | P-3 describes "last quarter". Relative to 2026-10-20 that is mostly before 2026-08-31, so the episode may fall outside the window even though the note is inside it. What date range did those three invoices run over? [CONFIRM: date of the P-3 "last quarter" episode] If it is outside the window, TH-1 drops to 2 sources and TH-4 to 0 in the window. | — | — |
| Q-5 | Can Sam supply notes, a date and the theme for the "6th customer"? Without them it stays uncounted. [CONFIRM: notes, date and theme for the 6th customer] | — | — |
| Q-6 | Ticket data and segment size were not supplied, so nothing here shows how common these themes are across the segment. [CONFIRM: ticket data on late payments] [CONFIRM: segment size] | — | — |

Owners and needed-by dates: [CONFIRM]

## Handoff

- To: pmt/draft-prd for problem & context (themes and quotes as evidence); uxd/design-flows-and-specs for the tone and wording evidence in TH-3 if the build decision goes ahead · Carries: TH-1, TH-2, TH-3, TH-4, QT-1, QT-2, QT-3, QT-4, QT-5, QT-6, QT-7, QT-8, QT-9 · Open: [CONFIRM: whether P-1 and P-3 count as one customer or two] (blocking: it decides TH-1's label); [CONFIRM: window]; [CONFIRM: date of the P-3 "last quarter" episode]; [CONFIRM: notes, date and theme for the 6th customer]; [CONFIRM: ticket data on late payments]; [CONFIRM: segment size]; [CONFIRM: owner]; Owners and needed-by dates: [CONFIRM]

## Import target

Confluence — the research page for this initiative. Owner: [CONFIRM: owner]
