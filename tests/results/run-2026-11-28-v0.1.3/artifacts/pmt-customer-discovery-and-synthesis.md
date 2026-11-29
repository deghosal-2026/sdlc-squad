You sent two runs in one message: Run A (interview guide) and Run B (synthesis). The skill makes one artifact per run, so below are two separate artifacts. Each ends with its own Import-target block.

Before anything else: redact names, emails, account IDs, order numbers and hostnames from any real notes before you paste them into a chat (`docs/EXPORTS.md` §Redaction). Your paste uses P-1 to P-5 and names no one, which is right. Meridian Outfitters is fictional, as you said.

What I did not have, so it is marked `[CONFIRM]` below: owner names, interview dates for Run A, the date of each episode the interviewees described, and a verbatim quote from P-5.

---

# Interview guide: order status without login (Meridian Outfitters)

> Status: Draft · Owner: [CONFIRM: owner] · Last updated: 2026-11-28 · Run: guide

## Decision this informs

Whether to let customers see an order's status without logging in.

Why now, from your figures:
- 412 "where is my order" tickets last month (source: queue export).
- 65% of order-tracking page visits are logged out (source: tracking analytics export).

These figures explain why we are asking. They are not findings of this research.

## Screening

| Criterion | In / Out | How to find |
|---|---|---|
| Submitted a "where is my order" ticket in the last 30 days | In | Queue export, filtered to the last 30 days |
| Tried to check order status on the website before contacting support | In (preferred; ask in the screener, do not assume) | Screener question: "Before you contacted us, what did you do to find out about your order?" |
| Submitted a ticket only about something else (returns, sizing, refunds) | Out. This research is about order status. | Queue export ticket category [CONFIRM: category field exists in the export] |
| Ticket older than 30 days | Out. Outside the recent window. | Queue export ticket date |
| Meridian staff, contractors or friends-and-family accounts | Out | [CONFIRM: how staff accounts are flagged] |
| Mix of customers with and without an account | In. Aim for both in the five. Logged-in-only users would hide the problem. | Screener question: "Do you have an account with us?" [CONFIRM: whether the export shows account status] |

Planned interviews: 5 (from your brief). Interviewees are P-1 to P-5. Interview dates: [CONFIRM: dates]. Interviewer: [CONFIRM: owner]. Note-taker: [CONFIRM: owner].

## Conversation flow

| Section | Question | Probe / follow-up | Why we ask |
|---|---|---|---|
| Open | "Thanks for making time. We're trying to learn how ordering from us actually goes, including the parts that don't go well. There are no right answers. Is it OK if we take notes?" | Confirm consent to notes or recording. | Sets the interview up as learning, not selling. Consent is on record. |
| Their life | "How often do you buy outdoor gear online, from us or anywhere else?" | "When was the last time?" | Context: how ordering fits into their life. |
| Their life | "After you place an order online, what do you usually do while you wait for it?" | "What did you do for your most recent order?" | Their usual habit, in their words, before we mention our site. |
| The problem | "Tell me about the order you contacted us about." | "What did you order? When did you expect it?" | Anchors the rest of the interview on one real episode. |
| The past | "Walk me through what you did to find out where that order was, step by step." | "What did you open first? Then what?" | Their actual path. This is where login, email links or the tracking page show up, if they matter. |
| The past | "Where did that path stop working for you?" | "What did you see on the screen at that point?" | The point where they got stuck, described from what they saw, not from our guesses. |
| The past | "What did you do next?" | "Why that and not something else?" | The workaround they used: ticket, phone, email, waiting. |
| The past | "How long did it take from first checking until you knew where the order was?" | "What else did that hold up for you?" | What it cost them, in their own terms. No number from us. |
| The past | "Have you checked an order with us before? How did that go?" | "Was it the same or different?" | Shows whether this is a pattern or a one-off. |
| The past | "When you check an order with another retailer, what do you do?" | "Tell me about the last time." | How they solve this elsewhere. This is history, not an invitation to describe a feature. |
| Close | "Is there anything about that order we haven't talked about that you think matters?" | — | Catches what the guide missed. |
| Close | "Who else should we talk to who has had a similar experience?" | — | Referrals for more interviews. |
| Close | "Thank you. Can we contact you again if we have a follow-up question?" | — | Permission for follow-ups. |

## Interviewer rules

- Ask about the past, never the pitch. Do not ask "Would you use a page that shows your order without logging in?" Hypothetical questions get flattering answers. What people actually did is the evidence.
- Do not mention the decision, the login wall or any solution. If the interviewee raises one, ask "What happened that made you want that?"
- If they offer a compliment or a feature idea, steer back with "What did you try then?"
- Listen more than you talk. One question at a time.
- Write down the exact words of any important statement in quotation marks, with the P-n and the date. The synthesis run quotes; it does not paraphrase.

## Read-back pass

- Leading questions: none. The guide never names logging in, links or tracking pages before the interviewee does.
- Hypothetical questions: none. Every question in "The past" asks about one real episode.
- Double-barreled questions: none. Each row asks one thing, and probes are separate.
- Can someone who was not in the room run it: yes. The flow, probes and rules are all on the page.
- Numbers: 412 and 65% come from your exports. "5 interviews" and "30 days" come from your brief. No other numbers.
- Dates are ISO. Owners are `[CONFIRM: owner]`. ID prefixes used: P-n only.

## Open questions

- Q-1 Does the queue export include ticket category and account status, so the screening can use them? → [CONFIRM: owner]
- Q-2 Who interviews, who takes notes, and on which dates? → [CONFIRM: owner]

## Import target

Confluence — the research page for this initiative (order status without login).

---

# Feedback synthesis: order status without login (Meridian Outfitters)

> Status: Draft · Owner: [CONFIRM: owner] · Last updated: 2026-11-28 · Run: synthesis

## Sources and definitions

- Sources: 5 interviews, P-1 to P-5, held between 2026-11-16 and 2026-11-20 (from your brief). M = 5, all of type interview.
- Interviewees: support-ticket submitters from the last 30 days (from your brief).
- Recent window: 30 days (from your brief).
- Signal threshold: at least 2 independent sources (your definition), each describing a concrete past episode within the window. Anything else is labeled anecdote.
- Limits of this paste:
  - Four verbatims were pasted (P-1 to P-4). P-5 has no verbatim, so P-5's mentions are counted from your tally and cannot be quoted. → [CONFIRM: P-5 verbatim]
  - The mention counts are your tally. I could not check them against the transcripts because only one line per person was pasted.
  - The episode dates are not stated. I assume they are within the window only because the screening selected ticket submitters from the last 30 days. → [CONFIRM: episode dates]

## Themes

| ID | Theme | Underlying need | N of M (by type) | Signal / anecdote | Quote IDs |
|---|---|---|---|---|---|
| TH-1 | Logging in is required to see an order's status | To learn whether an order has shipped and where it is, without an account step getting in the way | 4 of 5 (interview: 4) — P-1, P-3, P-4, P-5 | Signal. 4 sources against a threshold of 2. Three are quoted and describe past episodes (P-1, P-3, P-4). P-5 is counted but not quoted. Episode dates [CONFIRM]. | QT-1, QT-3, QT-4 |
| TH-2 | The order email link leads to a login page instead of the order status | For the link in the order email to take them straight to the status it promises | 2 of 5 (interview: 2) — P-3, P-5 | Signal, exactly at the threshold of 2. Only P-3 is quoted. If P-5's mention does not hold up, this becomes an anecdote. [CONFIRM: P-5 verbatim] | QT-3 |
| TH-3 | Wants the tracking number directly, not a chat | To get the tracking number itself, quickly | 1 of 5 (interview: 1) — P-2 | Anecdote. 1 source, below the threshold of 2. | QT-2 |

How the themes relate:
- TH-2 is one route into TH-1: P-3's email link ended at the login wall. I kept TH-2 separate because the email link is a distinct entry point, and it may need a separate answer in the PRD.
- P-4 phoned support after hitting the login wall (QT-4). That is one source showing that the login wall pushes people to contact support. It is part of TH-1, not a separate theme.
- P-2 is the only interviewee not counted under TH-1.

On TH-3: "I don't want to chat" is P-2's own wording. I have recorded it as their words. It is not a requirement and not a verdict on any chat proposal.

## Quotes

| ID | Source (P-n, date) | Verbatim | Theme |
|---|---|---|---|
| QT-1 | P-1, [CONFIRM: interview date, between 2026-11-16 and 2026-11-20] | "I had to log in just to see if it shipped." | TH-1 |
| QT-2 | P-2, [CONFIRM: interview date, between 2026-11-16 and 2026-11-20] | "I don't want to chat, I want the tracking number." | TH-3 |
| QT-3 | P-3, [CONFIRM: interview date, between 2026-11-16 and 2026-11-20] | "The email link sent me to a login page." | TH-1, TH-2 |
| QT-4 | P-4, [CONFIRM: interview date, between 2026-11-16 and 2026-11-20] | "I called because the page showed nothing without an account." | TH-1 |
| — | P-5, [CONFIRM: interview date] | [CONFIRM: source — no verbatim pasted for P-5] | TH-1, TH-2 |

## Hand to the PRD

`pmt/draft-prd` can use TH-1 and TH-2 as evidence in §Problem & context and cite QT-1, QT-3 and QT-4 inline by ID, without renumbering them. TH-3 is an anecdote. Use it as context only, not as evidence. This synthesis does not rank the themes (that is `pmt/prioritize-asks`), and it writes no requirements or solutions.

## Read-back pass

- Every quote is copied verbatim from the paste. Nothing is paraphrased as evidence.
- Every count traces to your tally: TH-1 = P-1, P-3, P-4, P-5; TH-2 = P-3, P-5; TH-3 = P-2, taken from the verbatims.
- Every theme is labeled signal or anecdote against your threshold of 2 sources.
- Gaps: P-5 has no verbatim, and episode dates and per-interview dates are not stated. All are marked `[CONFIRM]`.
- No numbers beyond your paste. Dates are ISO. The owner is `[CONFIRM: owner]`. ID prefixes used: TH-n, QT-n, P-n, Q-n.

## Open questions

- Q-1 What exactly did P-5 say about the login wall and the email link? TH-2 meets the threshold only because of P-5. → [CONFIRM: owner]
- Q-2 On which date did each interview happen, and when did each episode described take place? → [CONFIRM: owner]
- Q-3 Do the full transcripts support the 4 of 5 and 2 of 5 tallies? → [CONFIRM: owner]

## Import target

Confluence — the research page for this initiative (order status without login).
