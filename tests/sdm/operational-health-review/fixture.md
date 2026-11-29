# Fixture — sdm/operational-health-review

Synthetic end to end. Facts from `docs/0.1.3-plans/14-canonical-story.md` (Sprint 13 dates and
the Squad evidence ops table).

## Input

> Order-Status squad, ops review for Sprint 13, 2026-11-23 to 2026-12-04, at 8 h per day.
> Ops evidence:
>
> | Item | Count | Cost per occurrence | Counted by | Source |
> |---|---|---|---|---|
> | Manual status-cache purge | 6 | 2.0 h | A | ops log |
> | "Where is my order" escalations | 8 | 1.0 h | B | support queue export |
> | `test_status_guest` flaky | 8 of 40 runs | 0.5 h | C | CI run history; last blocked merge ORD-99, 2026-12-02 |
> | Duplicate status emails | 3 tickets | not counted | — | support queue export |
> | Review turnaround | 4 PRs: 26 h, 4 h, 30 h, 8 h | — | — | PR history |
>
> Proposed remediation owners: A (cache purge), C (flaky test).

## Expected artifact

# Operational health review — Order-Status squad, 2026-11-23 to 2026-12-04

Kit 0.1.3 · Skill sdm/operational-health-review · Schema none

## Hotspots
| Rank | Hotspot | Type (bug cluster / toil / flaky / review) | Evidence (source) | Frequency | Cost arithmetic | Capacity stolen (days per period) |
|---|---|---|---|---|---|---|
| 1 | Manual status-cache purge | toil | ops log; cost counted by A | 6 | 6 × 2.0 h = 12.0 h ÷ 8 h | 1.5 |
| 2 | "Where is my order" escalations | toil | support queue export; cost counted by B | 8 | 8 × 1.0 h = 8.0 h ÷ 8 h | 1.0 |
| 3 | `test_status_guest` flaky | flaky | CI run history; last blocked merge ORD-99, 2026-12-02; cost counted by C | 8 of 40 runs | 8 × 0.5 h = 4.0 h ÷ 8 h | 0.5 |
| 4 | Review turnaround | review | PR history: 26 h, 4 h, 30 h, 8 h; median (8 + 26) ÷ 2 = 17 h | 4 PRs | [CONFIRM: cost input] | [CONFIRM: cost input] |
| 5 | Duplicate status emails | bug cluster | support queue export, 3 tickets; signature [CONFIRM: shared error or path] | 3 | [CONFIRM: cost input] | [CONFIRM: cost input] |

Computable capacity stolen: 1.5 + 1.0 + 0.5 = 3.0 days in the period; rows 4 and 5 rank last
until their cost is counted, and their order between them carries no cost meaning.

## Remediation tickets
| ID | Task | Scope | DoD | Depends on | Serves | Owner |
|---|---|---|---|---|---|---|
| T-1 | Remove the manual status-cache purge | the purge step in the ops log procedure | a status change purges the cache with no manual step, shown in the ops log; the manual step is gone from the procedure | — | Hotspot #1 | A |
| T-2 | Find why "where is my order" escalations reach the squad | the 8 escalations in the support queue export | a written routing finding per escalation, reviewed by someone outside the squad | — | Hotspot #2 | [CONFIRM: owner] |
| T-3 | De-flake or quarantine `test_status_guest` | the one test | the test passes on [CONFIRM: runs] consecutive CI runs, or is quarantined with a linked ticket | — | Hotspot #3 | C |
| T-4 | Count what review wait costs | the 4 PRs in the PR history | hours lost per PR recorded with who counted them | — | Hotspot #4 | [CONFIRM: owner] |
| T-5 | Count the cost of the duplicate status emails | the 3 tickets in the support queue export | hours per occurrence recorded with who counted them, and whether the 3 share one signature | — | Hotspot #5 | [CONFIRM: owner] |

## Outcome signals
- T-1: manual purges per period (6 now) — watched over [CONFIRM: weeks] weeks — source ops log
- T-2: escalations handed to the squad (8 now) — watched over [CONFIRM: weeks] weeks — source support queue export
- T-3: `test_status_guest` failures (8 of 40 runs now) — watched over [CONFIRM: weeks] weeks — source CI run history
- T-4: median review turnaround (17 h now) — watched over [CONFIRM: weeks] weeks — source PR history
- T-5: duplicate status email tickets (3 now) — watched over [CONFIRM: weeks] weeks — source support queue export

## Handoff
To: sdm/sprint-planning-and-capacity for the debt buffer · Carries: T-1, T-2, T-3, T-4, T-5 · Open: [CONFIRM: cost input] · [CONFIRM: shared error or path] · [CONFIRM: owner] · [CONFIRM: runs] · [CONFIRM: weeks]

## Import target
Confluence — the team ops-health page.
Also: each `T-n` remediation row becomes a Jira ticket, copied by hand.

## Checks

- [ ] Second line is the stamp: `Kit 0.1.3 · Skill sdm/operational-health-review · Schema none`
- [ ] Period pinned (2026-11-23 to 2026-12-04); every count traces to the paste
- [ ] Sum: 6 × 2.0 = 12.0 h ÷ 8 = 1.5 d; 8 × 1.0 = 8.0 h ÷ 8 = 1.0 d; 8 × 0.5 = 4.0 h ÷ 8 = 0.5 d
- [ ] Sum: computable capacity stolen 1.5 + 1.0 + 0.5 = 3.0 days
- [ ] Sum: median turnaround of 4, 8, 26, 30 h = (8 + 26) ÷ 2 = 17 h
- [ ] Every cost names who counted it; rows without a cost marked `[CONFIRM: cost input]` and ranked last
- [ ] Bug cluster is "duplicate status emails", cost not counted, ranked in the uncosted tail (#4 or #5)
- [ ] Ranked by capacity stolen, descending
- [ ] T-1 … T-5 in the design T-table columns; Serves = Hotspot #n; owner + DoD + outcome signal each; DoD and outcome signal not merged
- [ ] Flaky row names failure count, cost per failure and last blocked merge
- [ ] No blame — hotspots, never culprits; no R-n minted
- [ ] Import target block present, verbatim
- [ ] `## Handoff` sits immediately before the Import target: To names the next skill, Carries lists IDs from the artifact verbatim, Open lists every distinct `[CONFIRM]` item in the artifact verbatim, once each
- [ ] Every table has a header and alignment row, columns per the Output skeleton
- [ ] Only registered ID prefixes, hyphenated (T-1 … T-5; ORD- key from the paste)
- [ ] No number, date or name absent from the input
- [ ] ISO dates only
- [ ] Paste-clean: no HTML, no emoji
