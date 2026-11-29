# Operational health review — Order-Status squad, 2026-11-23 to 2026-12-04

## Hotspots
| Rank | Hotspot | Type (bug cluster / toil / flaky / review) | Evidence (source) | Frequency | Cost arithmetic | Capacity stolen (days per period) |
|---|---|---|---|---|---|---|
| 1 | Manual status-cache purge | toil | ops log; cost counted by A | 6 | 6 × 2.0 h = 12.0 h; 12.0 h ÷ 8 h per day = 1.5 days | 1.5 |
| 2 | "Where is my order" escalations | toil | support queue export; cost counted by B | 8 | 8 × 1.0 h = 8.0 h; 8.0 h ÷ 8 h per day = 1.0 day | 1.0 |
| 3 | `test_status_guest` flaky | flaky | CI run history; cost counted by C; last blocked merge ORD-99, 2026-12-02 | 8 of 40 runs | 8 × 0.5 h = 4.0 h; 4.0 h ÷ 8 h per day = 0.5 days | 0.5 |
| 4 | Duplicate status emails | bug cluster | support queue export | 3 tickets | cost per occurrence not counted — [CONFIRM: cost input] | [CONFIRM: cost input] |
| 5 | Review turnaround | review | PR history | 4 PRs: 26 h, 4 h, 30 h, 8 h | measured turnaround only; no threshold given — [CONFIRM: threshold]; no engineer-hour cost given — [CONFIRM: cost input] | [CONFIRM: cost input] |

## Remediation tickets
| ID | Task | Scope | DoD | Depends on | Serves | Owner |
|---|---|---|---|---|---|---|
| T-1 | Remove the manual status-cache purge | The status-cache purge currently done by hand (6 times in the period, per the ops log); how it is fixed is SDE's design | The purge no longer needs a manual step, checked against the ops log over [CONFIRM: target] | [CONFIRM: dependency] | Hotspot #1 | A |
| T-2 | Reduce "Where is my order" escalations | The escalations in the support queue export (8 in the period); fix approach is SDE's design | Escalation count in the support queue export at or below [CONFIRM: target] over the watch period | [CONFIRM: dependency] | Hotspot #2 | [CONFIRM: owner] |
| T-3 | Stabilise `test_status_guest` | The flaky test in CI (8 of 40 runs failed; last blocked merge ORD-99, 2026-12-02) | [CONFIRM: target] consecutive passing CI runs recorded in CI run history | [CONFIRM: dependency] | Hotspot #3 | C |
| T-4 | Investigate and price duplicate status emails | The 3 duplicate-status-email tickets in the support queue export: confirm whether they share one signature, and count cost per occurrence in engineer-hours | Shared signature confirmed or the tickets split into separate clusters; cost per occurrence recorded with who counted it | [CONFIRM: dependency] | Hotspot #4 | [CONFIRM: owner] |
| T-5 | Set a review-turnaround threshold and track against it | Agree the team's turnaround threshold and record turnaround per PR from PR history (measured: 26 h, 4 h, 30 h, 8 h) | Threshold written on the team ops-health page; turnaround for every PR in the next period reported against it | [CONFIRM: dependency] | Hotspot #5 | [CONFIRM: owner] |

## Outcome signals
- T-1: manual status-cache purge count and hours (baseline 6, 12.0 h) — watched over [CONFIRM: weeks] weeks — source ops log
- T-2: "Where is my order" escalation count and hours (baseline 8, 8.0 h) — watched over [CONFIRM: weeks] weeks — source support queue export
- T-3: `test_status_guest` failure count and blocked merges (baseline 8 of 40 runs) — watched over [CONFIRM: weeks] weeks — source CI run history
- T-4: duplicate-status-email ticket count (baseline 3) — watched over [CONFIRM: weeks] weeks — source support queue export
- T-5: PR turnaround hours and count of PRs over the agreed threshold (baseline 26 h, 4 h, 30 h, 8 h; threshold [CONFIRM: threshold]) — watched over [CONFIRM: weeks] weeks — source PR history

## Import target
Confluence — the team ops-health page.
Also: each `T-n` remediation row becomes a Jira ticket, copied by hand.
