Before the artifact, a reminder: remove names, emails, account IDs and hostnames before you paste customer material into any chat. Your pile has none, and the company is fictional, so I worked with it as it is.

You gave me the framework (RICE, reach per quarter) and every factor except effort. So I have not asked the clarifying questions again. The draft below marks the gaps as `[CONFIRM]`:

- Who asked and the date: not recorded in the pile, so each one is `[CONFIRM]`.
- Effort: no SDM/SDE estimates yet, so I used the no-effort path. The ranking is a pre-score (R × I × C) and is **pending effort**.
- Dark mode: reach is not known, so I could not compute a pre-score. It goes in the tail and is not ranked.

---

# Ranked ask list: order area (Meridian Outfitters)

> Status: Draft · Owner: [CONFIRM: owner] · Last updated: 2026-11-28 · Framework: RICE (Reach × Impact × Confidence ÷ Effort), reach per quarter · Ranking status: pending effort

## Normalized pile

| ID | Source | Who asked | Verbatim | Date |
|---|---|---|---|---|
| ASK-1 | Support queue (queue export: 412 "where is my order" tickets last month) | [CONFIRM: who asked, not recorded in the pile] | "order-status self-serve" | [CONFIRM: date, not recorded in the pile] |
| ASK-2 | Marketing | [CONFIRM: who asked, not recorded in the pile] | "a chatbot" | [CONFIRM: date, not recorded in the pile] |
| ASK-3 | Support | [CONFIRM: who asked, not recorded in the pile] | "carrier deep-link" | [CONFIRM: date, not recorded in the pile] |
| ASK-4 | Sales | P-1 (1 asker; identity not recorded) | "dark mode" | [CONFIRM: date, not recorded in the pile] |

## Clusters

| Cluster | Asks merged (ASK-n) | Sources |
|---|---|---|
| Order-status self-serve | ASK-1 | Support queue (1 source; 412 tickets last month per the queue export) |
| Chatbot | ASK-2 | Marketing (1 source) |
| Carrier deep-link | ASK-3 | Support (1 source; 10 per month) |
| Dark mode | ASK-4 | Sales (1 source; 1 asker) |

No asks were merged, because the pile has no exact duplicates. ASK-1, ASK-2 and ASK-3 all relate to order status. I kept them apart because each one names a different solution, and the PRD has already parked the chatbot (ASK-2). Whether the carrier deep-link (ASK-3) is part of order-status self-serve (ASK-1) is a scope question for the PRD. It is `[CONFIRM: owner]`, and I have not merged them on my own reading.

## Ranked list

| Rank | Cluster | R | I | C | E | Score | Basis per factor |
|---|---|---|---|---|---|---|---|
| 1 | Order-status self-serve (ASK-1) | 1,236 per quarter | 2 (high) | 80% (medium) | [CONFIRM: SDE/SDM estimate] | Pre-score 1,977.6 (1,236 × 2 × 0.8); final score pending E | R: 412 tickets last month × 3, supplied by you from the queue export. This counts tickets, not people; repeat tickets from the same customer would overstate reach [CONFIRM: unique askers per quarter]. ×3 assumes last month is typical of the quarter [CONFIRM]. I: 2, supplied by you. C: 80%, supplied by you. E: not supplied. |
| 2 | Carrier deep-link (ASK-3) | 30 per quarter | 1 (medium) | 50% (low) | [CONFIRM: SDE/SDM estimate] | Pre-score 15 (30 × 1 × 0.5); final score pending E | R: 10 per month × 3, supplied by you (unit: tickets or requests [CONFIRM]). I: 1, supplied by you. C: 50%, supplied by you. That is the floor, not below it, so this is not a moonshot. E: not supplied. Scope depends on PRD Q-1 (which carriers' tracking links are in scope). |

Out-of-order trade-offs:

- Carrier deep-link (ASK-3) cannot be sized or built until PRD Q-1 (which carriers' tracking links are in scope) is answered. Its 50% confidence reflects that. Answer Q-1 before asking SDE for an estimate. [CONFIRM: Q-1 owner]
- If the PRD treats the carrier deep-link as part of order-status self-serve (for example, the status page links to the carrier's tracking page), then rank 2 is not a separate item. It folds into rank 1 and its effort is counted there. [CONFIRM: owner, PRD scope decision]
- Effort can reorder this list. Rank 1's pre-score is about 130 times rank 2's (1,977.6 vs 15). For effort alone to flip the order, rank 1 would need about 130 times rank 2's effort. That is arithmetic on your inputs, not an estimate.

Ranking status: pending effort. Final rank waits on SDE/SDM estimates in person-months for both ranked clusters.

## Tail

| Cluster | Why not ranked | Next step | Owner |
|---|---|---|---|
| Chatbot (ASK-2) | It is a PRD non-goal this phase. It was parked because the problem is status visibility, not conversation. Not scored, by your decision. | Keep it parked in the PRD's Non-goals. Tell Marketing it was parked and why. Revisit at the next phase's scoping. | [CONFIRM: owner] |
| Dark mode (ASK-4) | Reach is not known, so no pre-score can be computed. The only signal is 1 Sales asker (P-1). Impact 0.5 and confidence 50% were supplied, but the score needs R. | Get reach: how many customers or accounts asked, per quarter. Then score it. If no reach source exists, consider `pmt/customer-discovery-and-synthesis` or a survey item before scoring. | [CONFIRM: owner] |

## Read-back

- Every score is traceable to the factors you supplied. The arithmetic is shown in the Score and Basis columns.
- The verbatim column holds the exact quoted wording from the pile. Nothing is paraphrased.
- No effort was estimated or invented. E is `[CONFIRM: SDE/SDM estimate]` on every ranked row.
- Not verified: the 412-ticket export, the ×3 quarterly extrapolation, and the units of the "10 per month" figure. All come from your paste.
- The only IDs used are ASK-n, P-n and Q-1. Q-1 is the PRD's own open question, referenced as written, not re-numbered.

## Import target

Confluence: the intake / prioritization page for the order area.
Also: each ranked row can seed a Jira candidate ticket, copied by hand.
