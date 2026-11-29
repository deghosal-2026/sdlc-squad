# Operational health review — Order-Status squad (Sprint 13), 2026-11-23 to 2026-12-04

Kit 0.1.3 · Skill sdm/operational-health-review · Schema none

## Hotspots

| Rank | Hotspot | Type (bug cluster / toil / flaky / review) | Evidence (source) | Frequency | Cost arithmetic | Capacity stolen (days per period) |
|---|---|---|---|---|---|---|
| 1 | Manual status-cache purge | toil | ops log; cost counted by A | 6 purges | 6 × 2.0 h = 12.0 h; 12.0 h ÷ 8 h per day = 1.5 days | 1.5 days |
| 2 | "Where is my order" escalations | toil (interrupt) | support queue export; cost counted by B | 8 escalations | 8 × 1.0 h = 8.0 h; 8.0 h ÷ 8 h per day = 1.0 day | 1.0 day |
| 3 | `test_status_guest` flaky | flaky | CI run history; cost counted by C; last blocked merge ORD-99, 2026-12-02 | 8 of 40 runs (20%) | 8 failures × 0.5 h = 4.0 h; 4.0 h ÷ 8 h per day = 0.5 day | 0.5 day |
| 4 | Duplicate status emails | bug cluster [CONFIRM: signature] | support queue export; cost not counted | 3 tickets | [CONFIRM: cost input] — no cost per occurrence supplied | [CONFIRM: cost input] |
| 5 | Review turnaround | review | PR history; measured turnaround 26 h, 4 h, 30 h, 8 h (median 17 h = (8 h + 26 h) ÷ 2) | 4 PRs | [CONFIRM: cost input] — no cost per occurrence supplied; threshold [CONFIRM: threshold] | [CONFIRM: cost input] |

Ranking: rows 1–3 are ordered by computed capacity stolen, descending. Rows 4 and 5 have no computable cost and rank last.

## Remediation tickets

| ID | Task | Scope | DoD | Depends on | Serves | Owner |
|---|---|---|---|---|---|---|
| T-1 | Remove the manual status-cache purge | Stop the manual purge step recorded in the ops log. How it is automated is SDE's design (`sde/technical-design-and-breakdown`). | Ops log records zero manual status-cache purges for [CONFIRM: target] consecutive working days. | — | Hotspot #1 | [CONFIRM: owner] (proposed: A) |
| T-2 | Cut "Where is my order" escalations | Find the most frequent cause in the support queue export and scope its fix. Cause not in the paste: [CONFIRM: escalation cause]. | The top cause signature is recorded on this ticket from the support queue export, and its fix is merged. | — | Hotspot #2 | [CONFIRM: owner] |
| T-3 | Stop `test_status_guest` failing intermittently | Find and fix the cause of the intermittent failure, or quarantine the test with a named owner. | `test_status_guest` passes [CONFIRM: target] consecutive CI runs with no quarantine marker. | — | Hotspot #3 | [CONFIRM: owner] (proposed: C) |

No ticket is drafted yet for hotspots 4 and 5. Each needs its cost input (and, for hotspot 5, a threshold) before a ticket can carry a checkable DoD.

## Outcome signals
- T-1: manual status-cache purges (baseline 6 in the period) — watched over [CONFIRM: weeks] weeks — source ops log
- T-2: "Where is my order" escalations (baseline 8 in the period) — watched over [CONFIRM: weeks] weeks — source support queue export
- T-3: `test_status_guest` failures out of CI runs (baseline 8 of 40) — watched over [CONFIRM: weeks] weeks — source CI run history

## Handoff
To: sdm/sprint-planning-and-capacity for the debt buffer (T-1, T-2, T-3) · Carries: T-1, T-2, T-3 · Open: [CONFIRM: cost input] for hotspot 4 (duplicate status emails); [CONFIRM: cost input] for hotspot 5 (review turnaround); [CONFIRM: threshold] for hotspot 5; [CONFIRM: owner] for T-1 (proposed: A), T-2, and T-3 (proposed: C); [CONFIRM: target] for T-1 and T-3 DoD; [CONFIRM: escalation cause] for T-2; [CONFIRM: signature] for hotspot 4; [CONFIRM: weeks] for the three outcome signals

## Import target
Confluence — the team ops-health page.
Also: each `T-n` remediation row becomes a Jira ticket, copied by hand.
