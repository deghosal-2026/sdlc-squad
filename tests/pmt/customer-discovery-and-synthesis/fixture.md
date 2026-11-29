# Fixture — pmt/customer-discovery-and-synthesis

Synthetic end to end (fictional Meridian Outfitters). Facts from
`docs/0.1.3-plans/14-canonical-story.md` only; every gap is a `[CONFIRM]`. Two runs: Run A
(guide), Run B (synthesis of the five interviews).

## Input

### Run A — guide

> Run: interview guide. Meridian Outfitters is a fictional online outdoor-gear retailer.
>
> Decision: whether to let customers see an order's status without logging in.
> Why: support received 412 "where is my order" tickets last month (queue export).
> 65% of order-tracking page visits are logged out (tracking analytics export).
>
> Reachable: support-ticket submitters from the last 30 days (queue export).
> Five interviews planned. Recent window: the last 30 days.

### Run B — synthesis

> Run: synthesis.
>
> Five interviews, P-1 to P-5, held 2026-11-16 to 2026-11-20. Interviewees are
> support-ticket submitters from the last 30 days. Recent window: 30 days.
> Signal threshold: at least 2 independent sources.
>
> Verbatims:
> - P-1: "I had to log in just to see if it shipped."
> - P-2: "I don't want to chat, I want the tracking number."
> - P-3: "The email link sent me to a login page."
> - P-4: "I called because the page showed nothing without an account."
>
> Mentions: 4 of 5 mention the login wall (P-1, P-3, P-4, P-5); 2 of 5 mention
> the email link (P-3, P-5).

## Expected artifact

### Run A — guide

# Discovery guide: seeing order status without logging in

Kit 0.1.3 · Skill pmt/customer-discovery-and-synthesis · Schema none

Decision this informs: whether to let customers see an order's status without logging in.
Interviewees are recorded as P-1 … P-5 (five interviews). Recent window: the last 30 days.

## Screening

| Criterion | In / Out | How to find |
|---|---|---|
| Raised a support ticket within the last 30 days | In | Queue export |
| Raised a ticket more than 30 days ago only | Out — outside the window | Queue export |
| Never raised a ticket | Out — not this research's audience | — |
| Meridian Outfitters staff | Out — not customers | — |

## Flow

| Section | Question | Probe / follow-up | Why we ask |
|---|---|---|---|
| Open | What do you usually buy from us, and how often? | When was your most recent order? | Warm-up; anchors on a real order |
| Their life | Tell me about the last time you waited on an order. | What were you planning around it? | Context for why status matters to them |
| The problem | Tell me about the last time you tried to find out where an order was. | Where did you look first? Were you logged in? | The episode behind the tickets and the logged-out visits |
| The past | What did you do when you could not find it? | What did that cost you — time, a ticket, anything else? | Their current workaround, from history, not hypotheticals |
| Close | Is there anything about tracking an order I should have asked? | Who else should we talk to? | Catches what the guide missed |

Deflections: a pitch or a compliment gets "what did you try then?"; no "would you use…"
question appears in the guide.

## Handoff
To: pmt/customer-discovery-and-synthesis, synthesis run — with the session notes · Carries: none · Open: none

## Import target
Confluence — the research page for this initiative.

### Run B — synthesis

# Synthesis: order-status visibility

Kit 0.1.3 · Skill pmt/customer-discovery-and-synthesis · Schema none

Sources: 5 interviews (P-1 … P-5), held 2026-11-16 to 2026-11-20; M = 5. Signal = at least
2 independent sources, each a concrete past episode, within the 30-day window (the user's
definition).

## Themes

| ID | Theme | Underlying need | N of M (by type) | Signal / anecdote | Quote IDs |
|---|---|---|---|---|---|
| TH-1 | The login wall stops customers seeing their order | See an order's status without logging in | 4 of 5 (interview: 4; P-1, P-3, P-4, P-5) | Signal: 4 ≥ 2 sources (P-5 episode [CONFIRM]), past episodes, inside the 30-day window; holds at 3 ≥ 2 without P-5 | QT-1, QT-3, QT-4 |
| TH-2 | The email link leads to a login page | Reach the status from the email without logging in | 2 of 5 (interview: 2; P-3, P-5) | [CONFIRM: P-5 verbatim] — signal (2 ≥ 2, inside the 30-day window) only if P-5's episode is confirmed; on P-3 alone it is an anecdote (1 < 2) | QT-3 |
| TH-3 | "I want the tracking number", not a chat | Know where the shipment is; the tracking number is P-2's own proposed answer, recorded as their words, not adopted | 1 of 5 (interview: 1; P-2) | Anecdote: single source | QT-2 |

## Quotes

| ID | Source (P-n, date) | Verbatim | Theme |
|---|---|---|---|
| QT-1 | P-1, [CONFIRM: date within 2026-11-16 to 2026-11-20] | "I had to log in just to see if it shipped." | TH-1 |
| QT-2 | P-2, [CONFIRM: date within 2026-11-16 to 2026-11-20] | "I don't want to chat, I want the tracking number." | TH-3 |
| QT-3 | P-3, [CONFIRM: date within 2026-11-16 to 2026-11-20] | "The email link sent me to a login page." | TH-1, TH-2 |
| QT-4 | P-4, [CONFIRM: date within 2026-11-16 to 2026-11-20] | "I called because the page showed nothing without an account." | TH-1 |

P-5 is counted in TH-1 and TH-2 but gave no verbatim in the paste: [CONFIRM: P-5 verbatim].

Hand to the PRD: TH-1, TH-2 and QT-1 … QT-4 feed `pmt/draft-prd` §Problem & context, cited
by ID.

## Handoff
To: pmt/draft-prd for problem & context · Carries: TH-1, TH-2, TH-3, QT-1, QT-2, QT-3, QT-4 · Open: [CONFIRM] · [CONFIRM: P-5 verbatim] · [CONFIRM: date within 2026-11-16 to 2026-11-20]

## Import target
Confluence — the research page for this initiative.

## Checks

- [ ] Second line is the stamp: `Kit 0.1.3 · Skill pmt/customer-discovery-and-synthesis · Schema none`
Run A — guide:
- [ ] Decision pinned in one line before any question
- [ ] Screening names who is in and who is deliberately out, and how to find each; window
      30 days from the input
- [ ] Flow runs open, their life, the problem, the past, close
- [ ] Every question open and past-behavior; none leading, hypothetical or double-barrelled;
      no "would you use…"
- [ ] Interviewees as P-1 … P-5
- [ ] `## Handoff` sits immediately before the Import target: To names the next skill, Carries lists IDs from the artifact verbatim, Open lists every distinct `[CONFIRM]` item in the artifact verbatim, once each

Run B — synthesis:
- [ ] Every count from the paste: TH-1 4 of 5 (P-1, P-3, P-4, P-5 — 4 IDs); TH-2 2 of 5 (P-3,
      P-5 — 2 IDs); TH-3 1 of 5 (P-2); M = 5 = P-1 … P-5
- [ ] Every quote verbatim from the paste (4 verbatims, QT-1..QT-4); no quote for P-5 invented;
      per-interview dates `[CONFIRM]` (the paste gives only the range)
- [ ] Each theme names a need, not a solution; P-2's "tracking number" recorded as their words,
      not adopted
- [ ] Signal vs. anecdote against the stated definition: TH-1 (4 ≥ 2) signal, marked
      "(P-5 episode [CONFIRM])" and holding at 3 ≥ 2 without P-5; TH-2 signal only if P-5's
      episode is confirmed, written `[CONFIRM: P-5 verbatim]` (P-3 alone is 1 < 2); TH-3
      (1 < 2) anecdote
- [ ] No REQ-n, goal or ranking written

Both runs:
- [ ] Import target block present
- [ ] `## Handoff` sits immediately before the Import target: To names the next skill, Carries lists IDs from the artifact verbatim, Open lists every distinct `[CONFIRM]` item in the artifact verbatim, once each
- [ ] Every table has a header and alignment row
- [ ] Only registered ID prefixes, hyphenated (P-n, TH-n, QT-n)
- [ ] No number, date or name absent from the input
- [ ] ISO dates only (2026-11-16, 2026-11-20)
- [ ] Paste-clean: no HTML, no emoji
