# Interview guide: order status without login

Kit 0.1.3 · Skill pmt/customer-discovery-and-synthesis · Schema none

Owner: [CONFIRM: owner] · Date: [CONFIRM: date] · Company: Meridian Outfitters (fictional)

## Decision

Whether to let customers see an order's status without logging in.

Why: support received 412 "where is my order" tickets last month (queue export). 65% of order-tracking page visits are logged out (tracking analytics export).

Window: the last 30 days. Target: five interviews.

## Screening

| Criterion | In / Out | How to find |
|---|---|---|
| Submitted a "where is my order" ticket in the last 30 days | In | Support queue export, filtered by [CONFIRM: ticket reason code] |
| Submitted a ticket about something other than order status | Out | Support queue export, same reason-code filter |
| Ticket submitted more than 30 days ago | Out | Support queue export, ticket date |
| Churned customer who submitted an order-status ticket in the window | [CONFIRM: in or out] | Queue export joined to account status [CONFIRM: source] |
| Customer with no support contact in the window (a happy user) | Out | Not on the recruit list; no contact means no recent evidence of the problem |
| Internal, staff, or test accounts | Out | [CONFIRM: internal-account flag] |

## Flow

| Section | Question | Probe / follow-up | Why we ask |
|---|---|---|---|
| Open | (Statement) Thanks for making time. I want to hear how you have checked on an order with us, in your own words. | None | Sets the frame: their life, not our idea. |
| Their life | Tell me about the last order you placed with us. | What was going on that week? | Starts from their life, not the feature. |
| The problem | Tell me about the last time you wanted to know where an order was. | What did you do first? | Names their current workaround. |
| The past | Walk me through what happened next, step by step. | What did you do after that? | Specifics from a real episode, not a summary. |
| Support contact | Tell me about the last time you contacted us about an order. | What did you ask us to tell you? | A past contact is evidence; it is also how we recruited them. |
| Tracking page | Tell me about the last time you looked up an order on our tracking page. | What did you see on the page? | Lets them describe the page in their own words. |
| Signed out | Tell me about the last time you looked up an order while not signed in. | What did you do next? | Tests the login-wall need without proposing a fix. |
| Shipping email | Tell me about the last time you clicked a link in a shipping email. | Where did the link take you? | Tests the email-link path without naming it. |
| Close | (Statement) Thank you. This is what I need to understand from you today. | What else about checking on an order should I understand? | Gives them the last word on anything we missed. |

## Handoff

- To: pmt/customer-discovery-and-synthesis, synthesis run — with the session notes · Carries: none · Open: [CONFIRM: ticket reason code] (blocking: recruit list), [CONFIRM: in or out] for churned submitters (blocking: recruit list), [CONFIRM: internal-account flag], [CONFIRM: owner], [CONFIRM: date]

## Import target

Confluence — the research page for this initiative.

---

# Feedback synthesis: order status without login

Kit 0.1.3 · Skill pmt/customer-discovery-and-synthesis · Schema none

Owner: [CONFIRM: owner] · Date: [CONFIRM: date] · Company: Meridian Outfitters (fictional)

## Inputs and definitions

- Sources: five interviews, P-1 to P-5, held 2026-11-16 to 2026-11-20 (per-interview dates: [CONFIRM: date]). Interviewees are support-ticket submitters from the last 30 days.
- Window: 30 days. Signal threshold: at least 2 independent sources (user's definition). A source counts as signal only when it describes a concrete past episode inside the window.
- Only P-1, P-2, P-3 and P-4 have verbatim quotes in the paste. P-5 is counted in the paste's mention tally but has no quote.
- The paste carries no personal data (no names, emails or account IDs).

## Themes

| ID | Theme | Underlying need | N of M (by type) | Signal / anecdote | Quote IDs |
|---|---|---|---|---|---|
| TH-1 | Login wall blocks order status | To see whether an order has shipped and where it is, without creating or signing into an account. | 4 of 5 (interview 4 of 5). Counts: with P-5, 4 of 5; without P-5 (quoted sources only), 3 of 4. | Signal on both counts: P-1, P-3 and P-4 each describe a concrete past episode, which meets the threshold of 2. P-5's episode is not quoted [CONFIRM: P-5 verbatim]. | QT-1, QT-3, QT-4 |
| TH-2 | Shipping-email link leads to a login page | To reach the order's status from the notice they already received, without an account. | 2 of 5 (interview 2 of 5). Counts: with P-5, 2 of 5; without P-5, 1 of 4. | Anecdote on the quoted sources (1 of 4). Signal only if P-5 is confirmed as a concrete past episode in the window [CONFIRM: P-5 verbatim]. | QT-3 |
| TH-3 | Wants the tracking number without a conversation with support | To know where the order is without contacting us. | 2 of 5 (interview 2 of 5) | Anecdote. P-2 states a preference, not a past episode; only P-4 describes a concrete past episode, which is below the threshold of 2. | QT-2, QT-4 |

Mention tally as given in the paste: login wall, 4 of 5 (P-1, P-3, P-4, P-5); email link, 2 of 5 (P-3, P-5). TH-3 is counted from the verbatims only.

## Verbatim quotes

| ID | Source (P-n, date) | Verbatim | Theme |
|---|---|---|---|
| QT-1 | P-1, [CONFIRM: date] | "I had to log in just to see if it shipped." | TH-1 |
| QT-2 | P-2, [CONFIRM: date] | "I don't want to chat, I want the tracking number." | TH-3 |
| QT-3 | P-3, [CONFIRM: date] | "The email link sent me to a login page." | TH-1, TH-2 |
| QT-4 | P-4, [CONFIRM: date] | "I called because the page showed nothing without an account." | TH-1, TH-3 |

## Open questions

- Q-1 P-5 has no verbatim in the paste. TH-1 and TH-2 depend on P-5's mention. Paste P-5's quote, or confirm the concrete past episode, to decide TH-2 (blocking for TH-2 only).
- Q-2 The 30-day window is stated for the recruit, not for each episode. Confirm that each episode described (P-1, P-3, P-4, and P-5 if used) falls within the window [CONFIRM: episode dates].
- Q-3 Per-interview dates are not in the paste; only the range 2026-11-16 to 2026-11-20 is given [CONFIRM: date].

## Handoff

- To: pmt/draft-prd for problem and context · Carries: TH-1, TH-2, TH-3 / QT-1, QT-2, QT-3, QT-4 · Open: [CONFIRM: P-5 verbatim] (blocking for TH-2), [CONFIRM: episode dates within the 30-day window], [CONFIRM: date] per interview, [CONFIRM: owner]

## Import target

Confluence — the research page for this initiative.
