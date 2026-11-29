# Ranked ask list: Q1 asks, RICE

Kit 0.1.3 · Skill pmt/prioritize-asks · Schema none

## Normalized pile

| ID | Source | Who asked | Verbatim | Date |
|---|---|---|---|---|
| ASK-1 | Support ticket #4412 | Harbor & Pine | "We have 300 old invoices in a spreadsheet. Need to bulk import them from CSV, we can't type them in." | 2026-11-03 |
| ASK-2 | Sales note | P-1 (account executive) | "Three prospects in my pipeline asked for upload invoices via spreadsheet. I'm losing deals without it." | 2026-11-10 |
| ASK-3 | Support, 6 tickets (#4380, 4391, 4402, 4407, 4415, 4420) | 6 different accounts (names not supplied) | "Recurring invoices need an end date, ours keep billing after the contract ends." | 2026-10-14 to 2026-11-20 |
| ASK-4 | Support, 14 tickets (IDs not supplied) | 14 different accounts (names not supplied) | "Multi-currency totals are off by a cent on the PDF vs the dashboard." | 2026-09-09 to 2026-11-25 |
| ASK-5 | Slack | P-2 (CEO) | "I want dark mode. My eyes. Can we get this in?" | 2026-11-17 |
| ASK-6 | Roadmap workshop | product council | "AI should auto-categorize expenses from receipts so nobody types them." | 2026-10-29 |
| ASK-7 | Chat, conference booth | [CONFIRM: who asked] | "People kept asking if we sync with Xero." | 2026-11-19 |
| ASK-8 | Sales note | P-1 (account executive) | "Two enterprise prospects will not sign without SAML SSO. Both said it is a gate in their security review." | 2026-11-12 |

## Clusters

| Cluster | Asks merged (ASK-n) | Sources |
|---|---|---|
| Bulk CSV invoice import | ASK-1, ASK-2 | 1 support ticket (1 customer); 1 sales note (3 prospects) |
| Recurring invoice end date | ASK-3 | 6 support tickets (6 accounts) |
| Multi-currency rounding | ASK-4 | 14 support tickets (14 accounts) |
| SAML SSO | ASK-8 | 1 sales note (2 prospects) |
| Dark mode | ASK-5 | 1 Slack message (CEO) |
| AI expense auto-categorization | ASK-6 | 1 roadmap workshop (product council) |
| Xero sync | ASK-7 | 1 conference chat (count of askers not stated) |

ASK-1 and ASK-2 are merged: "bulk import from CSV" and "upload invoices via spreadsheet" are the same ask. Harbor & Pine is a customer and the 3 prospects in ASK-2 are prospects, so they are counted as separate. The pile does not say whether the 2 prospects in ASK-8 overlap the 3 in ASK-2 (names not supplied); each cluster is counted on its own.

## Framework

Framework: RICE (Reach × Impact × Confidence ÷ Effort), per your instruction.
Reach: customers or prospects named in the pile, counted per quarter (2026-09-01 to 2026-11-28). Impact per person: 3 massive / 2 high / 1 medium / 0.5 low / 0.25 minimal. Confidence: 100% high / 80% medium / 50% low; below 50% is labeled "<50% — moonshot" and moved to the tail, not scored. Effort: person-months, as you supplied from P-3, only where P-3 had one.

Impact and Confidence are your calls, as listed in your message. Where Effort was not supplied, the cluster is not ranked on a full score (see the Tail).

## Ranked list

| Rank | Cluster | R | I | C | E | Score | Basis per factor |
|---|---|---|---|---|---|---|---|
| 1 | Multi-currency rounding | 14 | 1 | 100% | 0.5 | 14 × 1 × 1.0 ÷ 0.5 = 28.0 | R: 14 accounts per quarter from ASK-4 (14 tickets, 14 different accounts, 2026-09-09 to 2026-11-25). I: your call, 1 (medium). C: your call, 100% (high). E: 0.5 person-months, supplied by P-3. |
| 2 | Recurring invoice end date | 6 | 1 | 100% | 1 | 6 × 1 × 1.0 ÷ 1 = 6.0 | R: 6 accounts per quarter from ASK-3 (6 tickets, 6 different accounts, 2026-10-14 to 2026-11-20). I: your call, 1 (medium). C: your call, 100% (high). E: 1 person-month, supplied by P-3. |
| 3 | Bulk CSV invoice import | 4 | 2 | 80% | 2 | 4 × 2 × 0.8 ÷ 2 = 3.2 | R: 1 customer (ASK-1, Harbor & Pine) + 3 prospects (ASK-2) = 4 per quarter. I: your call, 2 (high). C: your call, 80% (medium). E: 2 person-months, supplied by P-3. |
| 4 | SAML SSO | 2 | 3 | 50% | 3 | 2 × 3 × 0.5 ÷ 3 = 1.0 | R: 2 prospects per quarter from ASK-8. I: your call, 3 (massive). C: your call, 50% (low; not below 50%, so ranked, not a moonshot). E: 3 person-months, supplied by P-3. |

Out-of-order trade-offs (reasons other than score):

1. SAML SSO ranks 4th on score but ASK-8 reports it as a gate in two enterprise prospects' security reviews. If the AE's report is right, the score understates it: the deal cannot close without it, whatever it ranks. This is the AE's statement; I did not verify it. Whether to move it up is your call.
2. Recurring end date (ASK-3) and multi-currency rounding (ASK-4) read as defects in billing and PDF totals, not new features. Proposed: check whether they belong in bug triage rather than competing with feature asks for the same capacity, because customers report being billed after a contract ends (ASK-3).
3. Collections 2.0 beta is committed for 2026-12-18 and is not in the pile. Anything ranked above competes for the capacity left after it, and the pile does not say whether Collections 2.0 touches recurring invoices, invoice import or currency totals: [CONFIRM: Collections 2.0 beta scope]. See Q-3.
4. Dark mode (ASK-5) comes from the CEO. That carries pressure outside the score; it is not ranked here (see the Tail), and the decision to move it is yours.
5. Bulk import has the revenue claim "losing deals" (ASK-2). The pile gives no deal count or value for it, so none is used in the score.

Ranking status: final for the four ranked clusters on the effort supplied; final rank pending effort for dark mode and Xero sync, which are not ranked.

## Tail

| Cluster | Why not ranked | Next step | Owner |
|---|---|---|---|
| Dark mode (ASK-5) | No effort supplied. Pre-score: R × I × C = 0 × 0.5 × 0.8 = 0, because the only asker (P-2, the CEO) is neither a customer nor a prospect under your Reach definition. Final rank pending effort. | Get an SDE/SDM estimate: [CONFIRM: SDE/SDM estimate]. Decide whether an internal ask counts toward Reach (Q-2). | see Q-1 |
| Xero sync (ASK-7) | The ask does not say how many people asked or who they were, so Reach cannot be counted: [CONFIRM: count of people who asked]. No effort supplied. Confidence is 50% (your call), so it is not a moonshot. The ask is also vague ("People kept asking"). | Capture the count and the askers from whoever staffed the booth. If it stays vague, run `pmt/customer-discovery-and-synthesis`. Get an SDE/SDM estimate: [CONFIRM: SDE/SDM estimate]. | see Q-1 |
| AI expense auto-categorization (ASK-6) | <50% — moonshot (40% confidence, your call). Labeled, not scored. No customer or prospect is named, and no effort was supplied. | Keep on the product council's list; run `pmt/customer-discovery-and-synthesis` with customers to test the need before any estimate is requested. | see Q-1 |

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Who asks for the missing estimates (dark mode, Xero sync) and who runs the follow-up on Xero and AI categorization? | — | — |
| Q-2 | Should an internal asker (the CEO in ASK-5) count toward Reach? Proposed: no, as your definition says "customers or prospects", so dark mode stays at Reach 0 until you say otherwise. | — | — |
| Q-3 | Does the committed Collections 2.0 beta (2026-12-18) touch recurring invoices, invoice import or currency totals, and how much capacity does it leave for Q1? | — | — |
| Q-4 | The paste carried a customer email address (masked here as [email]) and the names of an AE, the CEO and the person who gave effort. I replaced them with P-1, P-2 and P-3. Please remove names, emails, account IDs and hostnames from the paste before sharing it or storing it anywhere. | — | — |

Owners and needed-by dates: [CONFIRM]

## Handoff

To: tpm/program-roadmap-and-deps (to check the ranked asks against the Collections 2.0 beta on 2026-12-18), or pmt/draft-prd for the top cluster · Carries: ASK-4, ASK-3, ASK-1, ASK-2, ASK-8 · Open: [CONFIRM: Collections 2.0 beta scope] (blocking), [CONFIRM: SDE/SDM estimate], [CONFIRM: count of people who asked], [CONFIRM: who asked], Owners and needed-by dates: [CONFIRM]

## Import target

Confluence — the intake / prioritization page for this product area.
Also: each ranked row can seed a Jira candidate ticket, copied by hand.
