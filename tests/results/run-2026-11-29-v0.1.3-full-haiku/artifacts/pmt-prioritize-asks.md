# Ranked ask list: order area intake (RICE, reach per quarter)
Kit 0.1.3 · Skill pmt/prioritize-asks · Schema none

## Normalized pile

| ID | Source | Who asked | Verbatim | Date |
|---|---|---|---|---|
| ASK-1 | Support queue (queue export: 412 "where is my order" tickets last month) | [CONFIRM: who asked] | "order-status self-serve" | [CONFIRM: date] |
| ASK-2 | Marketing | [CONFIRM: who asked] | "a chatbot" | [CONFIRM: date] |
| ASK-3 | Support (10 per month) | [CONFIRM: who asked] | "carrier deep-link" | [CONFIRM: date] |
| ASK-4 | Sales (1 asker) | [CONFIRM: who asked] | "dark mode" | [CONFIRM: date] |

## Clusters

| Cluster | Asks merged (ASK-n) | Sources |
|---|---|---|
| Order-status self-serve | ASK-1 | Support queue export |
| Chatbot | ASK-2 | Marketing |
| Carrier deep-link | ASK-3 | Support |
| Dark mode | ASK-4 | Sales |

No two asks overlap, so no merges were made.

## Framework

Framework: RICE (user's choice) · Reach: units per quarter, as supplied (the pile counts tickets; people behind them [CONFIRM: distinct people behind the 412 tickets]) · Impact: 3 massive / 2 high / 1 medium / 0.5 low / 0.25 minimal (per person) · Confidence: 100% high / 80% medium / 50% low · Effort: person-months from SDM/SDE, [CONFIRM: SDE/SDM estimate]

## Ranked list

| Rank | Cluster | R | I | C | E | Score | Basis per factor |
|---|---|---|---|---|---|---|---|
| 1 | Order-status self-serve | 1,236 per quarter | 2 (high) | 80% (medium) | [CONFIRM: SDE/SDM estimate] | 1,977.6 pre-score (1,236 × 2 × 0.8) | R: 1,236 per quarter as supplied, = 412 × 3 (412 "where is my order" tickets last month, queue export). Counts tickets, not people. I: 2 (high), user-supplied. C: 80% (medium), user-supplied. E: not supplied. |
| 2 | Carrier deep-link | 30 per quarter | 1 (medium) | 50% (low) | [CONFIRM: SDE/SDM estimate] | 15 pre-score (30 × 1 × 0.5) | R: 30 per quarter as supplied, = 10 per month × 3 (Support, "10 per month"). I: 1 (medium), user-supplied. C: 50% (low), user-supplied; at the 50% floor, so not labeled a moonshot. E: not supplied. |

Out-of-order trade-offs: none stated in the pile. Carrier deep-link's reach depends on PRD open question Q-1 (which carriers' tracking links are in scope); if that scope changes, its reach and rank change. · Ranking status: pending effort

Scores are pre-scores (R × I × C) because no effort was supplied. The order is provisional until SDE/SDM effort arrives.

## Tail

| Cluster | Why not ranked | Next step | Owner |
|---|---|---|---|
| Chatbot | Not scored. A PRD non-goal this phase, parked: the problem is status visibility, not conversation. | Keep parked as a non-goal for this phase. | [CONFIRM: owner] |
| Dark mode | Reach not supplied, so no score can be computed. Impact (0.5) and confidence (50%) are supplied; "1 asker" is not a reach figure. | Sales to supply reach per quarter, with its basis (users or accounts affected). | [CONFIRM: owner] |

## Handoff

To: pmt/draft-prd for the top cluster (order-status self-serve, ASK-1) · Carries: ASK-1 · Open: [CONFIRM: SDE/SDM estimate] for ASK-1 and ASK-3 (blocking: no final rank without it); [CONFIRM: reach per quarter] for ASK-4 (blocking: no score without it); [CONFIRM: distinct people behind the 412 tickets] (reach basis, ASK-1); [CONFIRM: who asked] and [CONFIRM: date] for ASK-1 to ASK-4; [CONFIRM: owner] for both tail rows; ASK-3 reach depends on PRD open question Q-1 (which carriers' tracking links are in scope), not yet answered.

## Import target

Confluence — the intake / prioritization page for this product area.
Also: each ranked row can seed a Jira candidate ticket, copied by hand.
