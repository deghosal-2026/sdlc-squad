# Interview guide: order status without login (Meridian Outfitters)

## Decision this research informs

Whether to let customers see an order's status without logging in.

Context from the input: support received 412 "where is my order" tickets last month (queue export; month `[CONFIRM: month]`); 65% of order-tracking page visits are logged out (tracking analytics export). Five interviews planned. Recent window: the last 30 days.

## Screening

| Criterion | In / Out | How to find |
|---|---|---|
| Submitted a support ticket about an order's status in the last 30 days | In | Support queue export, filtered to the last 30 days and to order-status tickets `[CONFIRM: the category or tag field that marks them]` |
| Submitted a ticket in the last 30 days about something other than an order's status | Out | Same queue export, other categories |
| Last ticket older than 30 days | Out | Queue export ticket date |
| Both submitters who have an account and submitters who do not | In (recruit from both) | `[CONFIRM: whether the queue export shows account status per submitter]` |
| Meridian Outfitters staff or contractors | Out | `[CONFIRM: how to exclude internal submitters from the export]` |

Interviewees are recorded as P-1 to P-5 in the notes; no names, emails or account IDs in the notes. Recruiting owner: `[CONFIRM: owner]`. Interview dates: `[CONFIRM: date]`.

## Conversation flow

| Section | Question | Probe / follow-up | Why we ask |
|---|---|---|---|
| Open | Consent statement: this is research, not a sales call; notes are kept under a participant number, not a name; there are no wrong answers. `[CONFIRM: recording and consent wording]` | — | Logistics; sets a listening tone |
| Open | Tell me about the last outdoor-gear order you placed online. | What was it for? | Their life, not our idea; warms up on a real episode |
| Their life | Tell me about the last time you were waiting on an order from Meridian Outfitters. | What was happening around that order? | Anchors the rest of the interview on one specific past order |
| The problem | Walk me through every step you took between placing that order and contacting support. | What did you see on the screen at that step? | Their current workaround and where the path broke, without naming the login wall |
| The problem | What made you contact support at that point? | What had you tried just before that? | The trigger for the ticket, in their words |
| The past | What did that episode cost you, if anything? | How long did it take before you knew where the order was? | Size of the pain from a real episode, not an opinion |
| The past | Tell me about any other order from us in the last 30 days that you checked on. | How did you check it? | A second episode inside the window, to test whether the first was typical |
| The past | Tell me about the last time you tracked an order with another retailer. | What did you do first? | The reference point they compare us against, from history |
| Close | What else happened with that order that I have not asked about? | — | Catches what the guide missed |
| Close | Closing statement: thank them; say we may follow up by email within `[CONFIRM: follow-up window]`. | — | Logistics |

If the interviewee pitches a feature or pays a compliment, deflect with: "What did you try then?"

## Open questions

- Q-1: Who runs and owns the five interviews? `[CONFIRM: owner]`
- Q-2: Does the queue export show whether a submitter has an account? This decides whether the "both groups" screening row can be met. `[CONFIRM: owner]`
- Q-3: Which month do the 412 tickets cover? `[CONFIRM: month]`

## Import target

Confluence — the research page for this initiative.

# Feedback synthesis: order status without login (Meridian Outfitters)

## Sources

Five interviews, P-1 to P-5, held 2026-11-16 to 2026-11-20 (per-interview dates `[CONFIRM: date]`). Interviewees are support-ticket submitters from the last 30 days. Recent window: 30 days. Signal threshold: at least 2 independent sources (user's definition). M = 5 interviews. Counts come from the paste only; P-5 is counted in the user's mentions but has no verbatim in the paste.

## Themes

| ID | Theme | Underlying need | N of M (by type) | Signal / anecdote | Quote IDs |
|---|---|---|---|---|---|
| TH-1 | A login wall stands between the customer and the order's status | To know whether and where the order has shipped from the first place they look, without contacting support | With P-5: 4 of 5 (interview: P-1, P-3, P-4, P-5). Without P-5 (unquoted): 3 of 5 (interview: P-1, P-3, P-4) | Signal with P-5 (4 of 5 meets at least 2). Signal without P-5 (3 of 5 meets at least 2). Each quote describes a past episode; episode dates inside the 30-day window `[CONFIRM: episode dates]` | QT-1, QT-3, QT-4 |
| TH-2 | The order email link leads to a login page | To reach the order's status directly from the message the customer was sent | With P-5: 2 of 5 (interview: P-3, P-5). Without P-5 (unquoted): 1 of 5 (interview: P-3) | Signal with P-5 (2 of 5 meets at least 2). Anecdote without P-5 (1 of 5, single source) | QT-3 |
| TH-3 | The customer does not want a chat to find out about the order | To know where the order is without a conversation. The tracking number is the customer's proposed solution, recorded as their words, not adopted as the need | 1 of 5 (interview: P-2) | Anecdote (single source; no concrete past episode in the quote) | QT-2 |

## Quotes

| ID | Source (P-n, date) | Verbatim | Theme |
|---|---|---|---|
| QT-1 | P-1, `[CONFIRM: date between 2026-11-16 and 2026-11-20]` | "I had to log in just to see if it shipped." | TH-1 |
| QT-2 | P-2, `[CONFIRM: date between 2026-11-16 and 2026-11-20]` | "I don't want to chat, I want the tracking number." | TH-3 |
| QT-3 | P-3, `[CONFIRM: date between 2026-11-16 and 2026-11-20]` | "The email link sent me to a login page." | TH-1, TH-2 |
| QT-4 | P-4, `[CONFIRM: date between 2026-11-16 and 2026-11-20]` | "I called because the page showed nothing without an account." | TH-1 |

## Hand to the PRD

TH-1 to TH-3 feed `pmt/draft-prd` §Problem & context as evidence; quotes are cited there by QT-n, never re-numbered. This synthesis writes no requirements and does not rank the themes.

## Open questions

- Q-1: Can you paste P-5's verbatim on the login wall and the email link? Until then TH-2 is signal only when P-5 counts. `[CONFIRM: source]`
- Q-2: What date was each interview held (P-1 to P-5)? `[CONFIRM: date]`
- Q-3: Did each episode described fall inside the 30-day window? The paste dates the tickets, not the episodes. `[CONFIRM: episode dates]`
- Q-4: Did any other interviewee besides P-2 raise chat or the tracking number? The paste records it for P-2 only. `[CONFIRM: source]`

## Import target

Confluence — the research page for this initiative.
