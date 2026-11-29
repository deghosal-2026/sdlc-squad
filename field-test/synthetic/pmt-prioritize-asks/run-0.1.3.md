# Ranked ask list: Q1 RICE prioritization

Kit 0.1.3 · Skill pmt/prioritize-asks · Schema none

## Normalized pile

| ID | Source | Who asked | Verbatim | Date |
|---|---|---|---|---|
| ASK-1 | Support ticket #4412 | Harbor & Pine (harbor.ops@harborpine.example) | "We have 300 old invoices in a spreadsheet. Need to bulk import them from CSV, we can't type them in." | 2026-11-03 |
| ASK-2 | Sales note | Marcus Hale (AE) | "Three prospects in my pipeline asked for upload invoices via spreadsheet. I'm losing deals without it." | 2026-11-10 |
| ASK-3 | Support x6 tickets (#4380, 4391, 4402, 4407, 4415, 4420) | 6 different accounts | "Recurring invoices need an end date, ours keep billing after the contract ends." | 2026-10-14 to 2026-11-20 |
| ASK-4 | Support x14 tickets [CONFIRM: ticket IDs] | 14 different accounts | "Multi-currency totals are off by a cent on the PDF vs the dashboard." | 2026-09-09 to 2026-11-25 |
| ASK-5 | Slack | CEO (Ines Marlow) | "I want dark mode. My eyes. Can we get this in?" | 2026-11-17 |
| ASK-6 | Roadmap workshop | product council | "AI should auto-categorize expenses from receipts so nobody types them." | 2026-10-29 |
| ASK-7 | Chat (someone at the conference booth) | [CONFIRM: who asked] | "People kept asking if we sync with Xero." | 2026-11-19 |
| ASK-8 | Sales note | Marcus Hale (AE) | "Two enterprise prospects will not sign without SAML SSO. Both said it is a gate in their security review." | 2026-11-12 |

## Clusters

| Cluster | Asks merged (ASK-n) | Sources |
|---|---|---|
| Bulk invoice import from CSV / spreadsheet | ASK-1, ASK-2 | 1 support ticket (#4412), 1 sales note |
| Recurring invoice end date | ASK-3 | 6 support tickets, 6 accounts |
| Multi-currency rounding mismatch (PDF vs dashboard) | ASK-4 | 14 support tickets, 14 accounts |
| SAML SSO | ASK-8 | 1 sales note |
| Dark mode | ASK-5 | 1 Slack message |
| AI expense categorization from receipts | ASK-6 | 1 roadmap workshop |
| Xero sync | ASK-7 | 1 conference booth chat |

## Framework

Framework: RICE (per Intercom): Reach × Impact × Confidence ÷ Effort · Reach: customers or prospects named in the pile, counted per quarter (2026-09-01 to 2026-11-28) · Impact: 3 massive / 2 high / 1 medium / 0.5 low / 0.25 minimal · Confidence: 100% high / 80% medium / 50% low; below 50% is labeled "<50% — moonshot" and moved to the tail · Effort: person-months, as supplied by Priya Raman

Impact and Confidence are the requester's own calls, as listed in the input. Effort is as Priya Raman gave it, only where she had one.

## Ranked list

| Rank | Cluster | R | I | C | E | Score | Basis per factor |
|---|---|---|---|---|---|---|---|
| 1 | Multi-currency rounding mismatch | 14 | 1 | 100% | 0.5 | 28 | R: 14 accounts in ASK-4, all dated within 2026-09-01 to 2026-11-28. I: 1, requester's call. C: 100%, requester's call. E: 0.5 person-months, Priya Raman. 14 × 1 × 1.0 ÷ 0.5 = 28 |
| 2 | Recurring invoice end date | 6 | 1 | 100% | 1 | 6 | R: 6 accounts in ASK-3, all dated within the period. I: 1, requester's call. C: 100%, requester's call. E: 1 person-month, Priya Raman. 6 × 1 × 1.0 ÷ 1 = 6 |
| 3 | Bulk invoice import from CSV | 4 | 2 | 80% | 2 | 3.2 | R: 1 customer (ASK-1, Harbor & Pine) + 3 prospects (ASK-2) = 4, both dated within the period. I: 2, requester's call. C: 80%, requester's call. E: 2 person-months, Priya Raman. 4 × 2 × 0.8 ÷ 2 = 3.2 |
| 4 | SAML SSO | 2 | 3 | 50% | 3 | 1 | R: 2 enterprise prospects in ASK-8, dated within the period. I: 3, requester's call. C: 50%, requester's call (at the threshold, not below it, so not a moonshot). E: 3 person-months, Priya Raman. 2 × 3 × 0.5 ÷ 3 = 1 |

Out-of-order trade-offs:

- SAML SSO ranks 4 on score, but ASK-8 says both prospects "will not sign without" it and call it "a gate in their security review". A gate is table-stakes for those two deals, not a preference, and the score does not capture that. Whether it moves ahead of ranks 1 to 3 is the user's call; this list does not move it.
- "Collections 2.0 beta" on 2026-12-18 is committed on the roadmap and sits ahead of every row above regardless of score. Its effort and the capacity left after it are not supplied: [CONFIRM: Collections 2.0 beta effort and remaining capacity]. Which ranked clusters fit around it is not determinable from this input. Sequencing is `tpm/program-roadmap-and-deps`.
- The 2026-12-18 date is the only locked item the input names; nothing else is stated as locked, so no other order constraint is applied.
- RICE ranks, it does not commit. Rank 1 is driven by the 0.5 effort figure; if that estimate moves, the order moves with it.

Ranking status: final for the four ranked clusters (effort supplied for each); final rank pending effort for the three tail clusters, whose position against the ranked four is not computed.

## Tail

| Cluster | Why not ranked | Next step | Owner |
|---|---|---|---|
| Dark mode (ASK-5) | No effort supplied: E is [CONFIRM: SDE/SDM estimate]. Pre-score R × I × C = 0 × 0.5 × 80% = 0, because the pile names no customer or prospect for it (the asker is the CEO, an internal requester): [CONFIRM: whether an internal ask counts as reach]. Final rank pending effort. | Get an SDE/SDM effort estimate; decide whether an exec ask counts as reach (Q-3) | [CONFIRM: owner] |
| Xero sync (ASK-7) | No effort supplied: E is [CONFIRM: SDE/SDM estimate]. Reach is [CONFIRM: reach] because the booth chat names no customer or prospect, so the pre-score [CONFIRM: reach] × 2 × 50% cannot be computed. Confidence 50% is at the threshold, not a moonshot. Final rank pending effort. | Identify who asked and how many; get an SDE/SDM effort estimate | [CONFIRM: owner] |
| AI expense categorization from receipts (ASK-6) | Confidence 40%: "<50% — moonshot". Labeled, not scored, not ranked (I: 3, requester's call). No effort supplied: [CONFIRM: SDE/SDM estimate]. Reach not in the pile: [CONFIRM: reach]. | Hold in the tail; revisit if evidence moves confidence to 50% or above, with an effort estimate and a named reach | [CONFIRM: owner] |

## Open questions

- Q-1: The paste carries personal data (an email address, the names of an AE and the CEO, account names). Please remove names, emails, account IDs and hostnames before sharing this page, per `docs/EXPORTS.md` §Redaction, and replace people with P-1 … P-n. This artifact reproduces the input as given.
- Q-2: ASK-1 (customer, "bulk import them from CSV") and ASK-2 ("upload invoices via spreadsheet") were merged as one cluster. Is that right, and is Harbor & Pine separate from the three prospects, so that R = 4 and not 3? If they overlap, R is [CONFIRM: reach].
- Q-3: Does an internal ask (ASK-5, from the CEO) count toward Reach under "customers or prospects named in the pile"? As written it counts 0.
- Q-4: The ticket IDs for ASK-4 were not supplied: [CONFIRM: ticket IDs].
- Q-5: Start and end dates of Q1 were not supplied: [CONFIRM: Q1 start and end dates].

## Handoff

To: tpm/program-roadmap-and-deps (conflicts with "Collections 2.0 beta" on 2026-12-18), or pmt/draft-prd for the top cluster (ASK-4) · Carries: ASK-1, ASK-2, ASK-3, ASK-4, ASK-5, ASK-6, ASK-7, ASK-8 · Open: [CONFIRM: Collections 2.0 beta effort and remaining capacity]; [CONFIRM: SDE/SDM estimate] (dark mode, Xero sync, AI categorization); [CONFIRM: reach] (Xero sync, AI categorization); [CONFIRM: whether an internal ask counts as reach]; [CONFIRM: who asked] (ASK-7); [CONFIRM: ticket IDs] (ASK-4); [CONFIRM: Q1 start and end dates]; [CONFIRM: owner] (three tail rows)

## Import target

Confluence — the intake / prioritization page for this product area.
Also: each ranked row can seed a Jira candidate ticket, copied by hand.
