# Ranked ask list: Q1 RICE prioritization

Kit 0.1.3 · Skill pmt/prioritize-asks · Schema none

## Normalized pile

| ID | Source | Who asked | Verbatim | Date |
|---|---|---|---|---|
| ASK-1 | Support ticket #4412 | Harbor & Pine (contact [email] masked) | "We have 300 old invoices in a spreadsheet. Need to bulk import them from CSV, we can't type them in." | 2026-11-03 |
| ASK-2 | Sales note | P-1 (AE) | "Three prospects in my pipeline asked for upload invoices via spreadsheet. I'm losing deals without it." | 2026-11-10 |
| ASK-3 | Support, 6 tickets (#4380, #4391, #4402, #4407, #4415, #4420), 6 accounts | [CONFIRM: who asked] (account names not supplied) | "Recurring invoices need an end date, ours keep billing after the contract ends." | 2026-10-14 to 2026-11-20 |
| ASK-4 | Support, 14 tickets, 14 accounts | [CONFIRM: who asked] (account names not supplied) | "Multi-currency totals are off by a cent on the PDF vs the dashboard." | 2026-09-09 to 2026-11-25 |
| ASK-5 | Slack | P-2 (CEO) | "I want dark mode. My eyes. Can we get this in?" | 2026-11-17 |
| ASK-6 | Roadmap workshop | Product council | "AI should auto-categorize expenses from receipts so nobody types them." | 2026-10-29 |
| ASK-7 | Chat | [CONFIRM: who asked] (conference booth, not identified) | "People kept asking if we sync with Xero." | 2026-11-19 |
| ASK-8 | Sales note | P-1 (AE) | "Two enterprise prospects will not sign without SAML SSO. Both said it is a gate in their security review." | 2026-11-12 |

## Clusters

| Cluster | Asks merged (ASK-n) | Sources |
|---|---|---|
| Bulk CSV invoice import | ASK-1, ASK-2 | 1 support ticket; 1 sales note covering 3 prospects |
| Recurring invoice end date | ASK-3 | 6 support tickets, 6 accounts |
| Multi-currency rounding | ASK-4 | 14 support tickets, 14 accounts |
| Dark mode | ASK-5 | 1 Slack message |
| AI expense categorization | ASK-6 | 1 roadmap workshop entry |
| Xero sync | ASK-7 | 1 chat message |
| SAML SSO | ASK-8 | 1 sales note covering 2 enterprise prospects |

## Framework

Framework: RICE (user's choice; no org framework supplied) · Reach: customers or prospects named in the pile, per quarter, window 2026-09-01 to 2026-11-28 · Impact: 3 massive / 2 high / 1 medium / 0.5 low / 0.25 minimal · Confidence: 100% high / 80% medium / 50% low; below 50% is a moonshot · Effort: person-months from P-3, only where P-3 gave one. Impact and Confidence are the user's own ratings, not verified.

## Ranked list

| Rank | Cluster | R | I | C | E | Score | Basis per factor |
|---|---|---|---|---|---|---|---|
| 1 | Multi-currency rounding (ASK-4) | 14 | 1 | 1.0 | 0.5 | 28.0 | R: 14 accounts, one ticket each, in the window. I: 1 (user's call). C: 100% (user's call). E: 0.5 person-months (P-3). 14 × 1 × 1.0 ÷ 0.5 = 28.0 |
| 2 | Recurring invoice end date (ASK-3) | 6 | 1 | 1.0 | 1 | 6.0 | R: 6 accounts, one ticket each. I: 1 (user's call). C: 100% (user's call). E: 1 person-month (P-3). 6 × 1 × 1.0 ÷ 1 = 6.0 |
| 3 | Bulk CSV invoice import (ASK-1, ASK-2) | 4 | 2 | 0.8 | 2 | 3.2 | R: 1 account (ASK-1) + 3 pipeline prospects (ASK-2) = 4. I: 2 (user's call). C: 80% (user's call). E: 2 person-months (P-3). 4 × 2 × 0.8 ÷ 2 = 3.2 |
| 4 | SAML SSO (ASK-8) | 2 | 3 | 0.5 | 3 | 1.0 | R: 2 enterprise prospects. I: 3 (user's call). C: 50% (user's call). E: 3 person-months (P-3). 2 × 3 × 0.5 ÷ 3 = 1.0 |
| 5 | Dark mode (ASK-5) | 0 | 0.5 | 0.8 | [CONFIRM: SDE/SDM estimate] | 0 (pre-score) | R: 0 customers or prospects named; the ask is internal (P-2). I: 0.5 (user's call). C: 80% (user's call). Pre-score 0 × 0.5 × 0.8 = 0. No effort supplied. |

Ranking status: final rank pending effort (dark mode has no effort; its pre-score is 0, so it sits last whatever its effort turns out to be).

Proposed: keep internal asks out of Reach and show them in a separate column, because the stated reach rule counts customers and prospects only. Reason: the rule as written gives dark mode a reach of 0.

## Out-of-order trade-offs

- SAML SSO (rank 4, score 1.0) is a deal gate: two enterprise prospects say they will not sign without it (ASK-8). The score does not show that. It is a candidate to move up; the user decides.
- Bulk CSV import (rank 3): the AE says deals are being lost without it (ASK-2). That is the AE's claim, not checked. Pipeline value is not in the pile, so the score does not show it.
- Recurring invoice end date (rank 2): the verbatim says invoices keep billing after the contract ends, for six accounts. Whether that is a billing defect or a feature gap is [CONFIRM: classification]. If it is a defect, it may belong ahead of its score.
- Collections 2.0 beta (committed, 2026-12-18): no cluster in the pile names it. [CONFIRM: whether any ranked cluster touches Collections 2.0 beta]. Sequencing is the job of tpm/program-roadmap-and-deps, not this list.

## Tail

| Cluster | Why not ranked | Next step | Owner |
|---|---|---|---|
| AI expense categorization (ASK-6) | Moonshot: confidence 40%, under 50%. Labeled "<50% — moonshot"; not scored. Effort not supplied. | Run pmt/customer-discovery-and-synthesis on the ask, with named customers. | [CONFIRM: owner] |
| Xero sync (ASK-7) | Cannot be scored: reach not confirmed (one unnamed asker, not known to be a customer or prospect); effort not supplied. | Confirm the asker's account status; get an SDM/SDE estimate. | [CONFIRM: owner] |

## Open questions

- Q-1: The pasted pile carried a contact email and three personal names. This artifact uses [email] and P-1 (sales AE), P-2 (CEO), P-3 (effort source). Please redact the original paste before sharing, and keep the P-n mapping with you.
- Q-2: The request says "Q1", but the reach window is 2026-09-01 to 2026-11-28. Which quarter does Q1 mean? The window is used as given.
- Q-3: Is P-3 an SDM or an SDE? [CONFIRM: role of P-3]
- Q-4: Effort is not supplied for dark mode, AI expense categorization or Xero. [CONFIRM: SDE/SDM estimate]
- Q-5: Is the reach for Xero one account or zero? [CONFIRM: whether the booth asker is a customer or prospect]
- Q-6: Are the three pipeline prospects in ASK-2 the same as the two enterprise prospects in ASK-8? This artifact counts them separately. [CONFIRM: overlap]
- Q-7: Who asked for ASK-3, ASK-4 and ASK-7? Reach counts come from account counts, not names. [CONFIRM: who asked]

## Handoff

To: pmt/draft-prd for the top cluster (multi-currency rounding, ASK-4); tpm/program-roadmap-and-deps for sequencing against Collections 2.0 beta · Carries: ASK-4, ASK-3, ASK-1, ASK-2, ASK-8, ASK-5 (ranked); ASK-6, ASK-7 (tail) · Open: Q-2 (quarter), Q-1 (redaction), Q-3 (P-3 role), Q-4 (effort for dark mode, ASK-6, ASK-7), Q-5 (Xero reach), Q-6 (prospect overlap), Q-7 (who asked), the internal-reach rule for dark mode, the Collections 2.0 touch, and [CONFIRM: owner] for the tail.

## Import target

Confluence — the intake / prioritization page for this product area.
Also: each ranked row can seed a Jira candidate ticket, copied by hand.
