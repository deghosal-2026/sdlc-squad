# Fixture — sdm/operational-health-review

Synthetic end to end. Team, period, focus hours and the status cache from
`docs/0.1.3-plans/14-canonical-story.md`; the evidence counts and costs are fixture-local
(the canonical page has none).

## Input

> Order-Status squad, ops review for Sprint 13, 2026-11-23 to 2026-12-04. 8 focus hours per day.
> Evidence pasted (redacted; no customer data):
>
> | Item | Type | Count in period | Cost per occurrence | Counted by | Source |
> |---|---|---|---|---|---|
> | manual status-cache purge | toil | 6 | 2.0 h | A | ops log |
> | "where is my order" escalations handed to the squad | toil | 8 | 1.0 h | B | support queue export |
> | `test_status_guest` failing in CI | flaky | 8 of 40 runs; last blocked merge ORD-99 on 2026-12-02 | 0.5 h per failure | C | CI run history |
> | status page error on archived orders, same stack trace | bug cluster | 3 tickets | not counted | — | ticket export |
> | review turnaround, first review | review | 4 PRs: 26 h, 4 h, 30 h, 8 h | not counted | — | PR timestamps |
>
> Proposed owners: A for the cache purge, C for the flaky test; others not chosen.

## Expected artifact

# Operational health review — Order-Status squad, 2026-11-23 to 2026-12-04

## Hotspots
| Rank | Hotspot | Type (bug cluster / toil / flaky / review) | Evidence (source) | Frequency | Cost arithmetic | Capacity stolen (days per period) |
|---|---|---|---|---|---|---|
| 1 | manual status-cache purge | toil | ops log; cost counted by A | 6 | 6 × 2.0 h = 12.0 h ÷ 8 h | 1.5 |
| 2 | "where is my order" escalations | toil | support queue export; cost counted by B | 8 | 8 × 1.0 h = 8.0 h ÷ 8 h | 1.0 |
| 3 | `test_status_guest` flaky | flaky | CI run history; last blocked merge ORD-99, 2026-12-02; cost counted by C | 8 of 40 runs | 8 × 0.5 h = 4.0 h ÷ 8 h | 0.5 |
| 4 | status page error on archived orders | bug cluster | ticket export, 3 tickets, one stack trace | 3 | [CONFIRM: cost input] | [CONFIRM: cost input] |
| 5 | review turnaround | review | PR timestamps: 26 h, 4 h, 30 h, 8 h; median (8 + 26) ÷ 2 = 17 h | 4 PRs | [CONFIRM: cost input] | [CONFIRM: cost input] |

Computable capacity stolen: 1.5 + 1.0 + 0.5 = 3.0 days in the period; rows 4 and 5 rank last
until their cost is counted.

## Remediation tickets
| ID | Task | Scope | DoD | Depends on | Serves | Owner |
|---|---|---|---|---|---|---|
| T-1 | Remove the manual status-cache purge | the purge step in the ops log procedure | a status change purges the cache with no manual step, shown in the ops log; the manual step is gone from the procedure | — | Hotspot #1 | A |
| T-2 | Find why "where is my order" escalations reach the squad | the 8 escalations in the support queue export | a written routing finding per escalation, reviewed by someone outside the squad | — | Hotspot #2 | [CONFIRM: owner] |
| T-3 | De-flake or quarantine `test_status_guest` | the one test | the test passes on [CONFIRM: runs] consecutive CI runs, or is quarantined with a linked ticket | — | Hotspot #3 | C |
| T-4 | Count the cost of the archived-order error cluster | the 3 tickets | hours per occurrence recorded with who counted them | — | Hotspot #4 | [CONFIRM: owner] |
| T-5 | Count what review wait costs | the 4 PRs' timestamps | hours lost per PR recorded with who counted them | — | Hotspot #5 | [CONFIRM: owner] |

## Outcome signals
- T-1: manual purges per period (6 now) — watched over [CONFIRM: weeks] weeks — source ops log
- T-2: escalations handed to the squad (8 now) — watched over [CONFIRM: weeks] weeks — source support queue export
- T-3: `test_status_guest` failures (8 of 40 runs now) — watched over [CONFIRM: weeks] weeks — source CI run history
- T-4: archived-order error tickets (3 now) — watched over [CONFIRM: weeks] weeks — source ticket export
- T-5: median first-review turnaround (17 h now) — watched over [CONFIRM: weeks] weeks — source PR timestamps

## Import target
Confluence — the team ops-health page.
Also: each `T-n` remediation row becomes a Jira ticket, copied by hand.

## Checks

- [ ] Period pinned (2026-11-23 to 2026-12-04); every count traces to the paste
- [ ] Sum: 6 × 2.0 = 12.0 h ÷ 8 = 1.5 d; 8 × 1.0 = 8.0 h ÷ 8 = 1.0 d; 8 × 0.5 = 4.0 h ÷ 8 = 0.5 d
- [ ] Sum: computable capacity stolen 1.5 + 1.0 + 0.5 = 3.0 days
- [ ] Sum: median turnaround (8 + 26) ÷ 2 = 17 h
- [ ] Every cost names who counted it; rows without a cost marked `[CONFIRM: cost input]` and ranked last
- [ ] Ranked by capacity stolen, descending
- [ ] T-1 … T-5 in the design T-table columns; Serves = Hotspot #n; owner + DoD + outcome signal each; DoD and outcome signal not merged
- [ ] Flaky row names failure count, cost per failure and last blocked merge
- [ ] No blame — hotspots, never culprits; no R-n minted
- [ ] Import target block present, verbatim
- [ ] Every table has a header and alignment row, columns per the Output skeleton
- [ ] Only registered ID prefixes, hyphenated (T-1 … T-5; ORD- key from the paste)
- [ ] No number, date or name absent from the input
- [ ] ISO dates only
