# Ranked ask list: order area (Meridian Outfitters)

> Owner: [CONFIRM: owner] · Last updated: [CONFIRM: date] · Ranking status: pending effort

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
| Order-status self-serve | ASK-1 | 1 (Support queue) |
| Chatbot | ASK-2 | 1 (Marketing) |
| Carrier deep-link | ASK-3 | 1 (Support) |
| Dark mode | ASK-4 | 1 (Sales) |

No duplicates found in the pile: each ask stands as its own cluster.

## Framework

Framework: RICE (per Intercom), as chosen by the user · Reach: people per quarter, from the pile · Impact: per person, 3 massive / 2 high / 1 medium / 0.5 low / 0.25 minimal · Confidence: 100% high / 80% medium / 50% low · Effort: person-months from SDM/SDE

Score = Reach × Impact × Confidence ÷ Effort. Effort is not supplied, so the score below is the pre-score R × I × C.

## Ranked list

| Rank | Cluster | R | I | C | E | Score | Basis per factor |
|---|---|---|---|---|---|---|---|
| 1 | Order-status self-serve | 1,236 | 2 | 80% | [CONFIRM: SDE/SDM estimate] | Pre-score 1,977.6 (1,236 × 2 × 0.8) | Reach: 412 tickets last month from the queue export × 3 = 1,236 per quarter (user-supplied) · Impact: 2 high (user-supplied) · Confidence: 80% medium (user-supplied) · Effort: not supplied |
| 2 | Carrier deep-link | 30 | 1 | 50% | [CONFIRM: SDE/SDM estimate] | Pre-score 15 (30 × 1 × 0.5) | Reach: 10 per month from Support × 3 = 30 per quarter (user-supplied) · Impact: 1 medium (user-supplied) · Confidence: 50% low (user-supplied) · Effort: not supplied |

Out-of-order trade-offs: the pile names no dependencies or table-stakes items. Carrier deep-link scope is open until PRD open question Q-1 ("which carriers' tracking links are in scope?") is answered; its reach and effort may change with that answer. · Ranking status: final rank pending effort

## Tail

| Cluster | Why not ranked | Next step | Owner |
|---|---|---|---|
| Chatbot | Not scored: a PRD non-goal this phase (parked: the problem is status visibility, not conversation) | Revisit when the PRD's non-goals are reviewed for the next phase | [CONFIRM: owner] |
| Dark mode | Reach not known, so no pre-score can be computed (impact 0.5 low, confidence 50% low, user-supplied) | Find how many people ask for it per quarter; route to `pmt/customer-discovery-and-synthesis` if the single Sales asker is the only signal | [CONFIRM: owner] |
| Order-status self-serve, Carrier deep-link | Final rank needs effort | SDM/SDE supply effort in person-months; recompute Score = pre-score ÷ Effort | [CONFIRM: owner] |

## Import target

Confluence — the intake / prioritization page for this product area.
Also: each ranked row can seed a Jira candidate ticket, copied by hand.
