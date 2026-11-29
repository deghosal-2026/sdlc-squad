Before the artifact, a reminder: remove customer names, emails, account IDs and hostnames from any export before you paste it into a chat. Your paste has none that I can see. Teammates appear only as A, B and C, so I have kept those labels as written.

You were not available for questions, so I drafted the review from your paste. Anything missing is marked `[CONFIRM]`. Open inputs:

1. The cost per occurrence of the duplicate status emails (it says "not counted"). Until it is counted, that hotspot cannot be ranked by cost.
2. The capacity cost of slow reviews. Your paste gives turnaround times but not engineer-hours lost, so that hotspot also ranks last.
3. Full names for A, B and C, plus owners for the three tickets that have no proposed owner.

# Operational health review — Order-Status squad, 2026-11-23 to 2026-12-04

Period: Sprint 13, 2026-11-23 to 2026-12-04. Day length: 8 focus hours per working day, as supplied. Evidence: ops log, support queue export, CI run history and PR history, all summarised in the user's paste. No SRE postmortems were supplied, so no `INC-n` is cited. All counts and costs below come from the paste. I did not check them against the original exports.

## Hotspots

| Rank | Hotspot | Type (bug cluster / toil / flaky / review) | Evidence (source) | Frequency | Cost arithmetic | Capacity stolen (days per period) |
|---|---|---|---|---|---|---|
| 1 | Manual status-cache purge | toil | ops log; cost counted by A | 6 | 6 × 2.0 h = 12.0 h; 12.0 h ÷ 8 h/day | 1.5 |
| 2 | "Where is my order" escalations | toil | support queue export; cost counted by B | 8 | 8 × 1.0 h = 8.0 h; 8.0 h ÷ 8 h/day | 1.0 |
| 3 | `test_status_guest` flaky | flaky | CI run history; cost counted by C; last blocked merge ORD-99, 2026-12-02 | 8 failures in 40 runs | 8 × 0.5 h = 4.0 h; 4.0 h ÷ 8 h/day | 0.5 |
| 4 | Review turnaround | review | PR history; 4 PRs measured at 26 h, 4 h, 30 h, 8 h | 4 PRs | Turnaround: total 68 h, mean 68 ÷ 4 = 17 h, median (8 + 26) ÷ 2 = 17 h. 2 of 4 PRs waited longer than 24 h. Elapsed waiting is not engineer effort, so no capacity figure can be computed. | [CONFIRM: cost input] |
| 5 | Duplicate status emails | bug cluster | support queue export | 3 tickets | Cost per occurrence not counted | [CONFIRM: cost input] |

Total computable capacity stolen this period: 1.5 + 1.0 + 0.5 = 3.0 days (24.0 h), from hotspots 1 to 3 only.

Notes:
- Hotspot 5 counts as a single cluster only if all three tickets share the same signature (same email, same trigger). Your paste does not show that. `[CONFIRM: same signature across the 3 tickets]`
- I have not assumed that hotspots 1, 2 and 5 share a cause. They might, but nothing in the paste shows it. `[CONFIRM: shared root cause, SDE to assess]`
- Hotspot 3 is a pass rate of 32 out of 40 runs (8 failures). Only the last blocked merge was supplied, so the total number of merges blocked is `[CONFIRM: merges blocked in period]`.

## Remediation tickets

| ID | Task | Scope | DoD | Depends on | Serves | Owner |
|---|---|---|---|---|---|---|
| T-1 | Remove the need for manual status-cache purges | Make the purge unnecessary or automate it. SDE chooses the approach. Covers only the purge recorded in the ops log. | The purge procedure in the ops log is either retired or runs without manual steps. The change is merged and reviewed, and the ops log names the replacement. | — | Hotspot #1 | A `[CONFIRM: full name]` |
| T-2 | Triage "where is my order" escalations and remove the top repeat cause | Group the 8 escalations in the support queue export by cause, then fix or self-serve the most frequent cause. SDE owns the design. | A written breakdown of the 8 escalations by cause is attached to the ticket, and a change addressing the top cause is merged. | — | Hotspot #2 | [CONFIRM: owner] |
| T-3 | Stabilise `test_status_guest` | Find the source of the non-determinism and fix it. Quarantining the test only counts as an interim step with its own follow-up ticket. | The test is not quarantined, the fix is merged, and the fix PR links to a CI history of 40 consecutive runs with no flaky failure. | — | Hotspot #3 | C `[CONFIRM: full name]` |
| T-4 | Agree a review turnaround target and a reviewer cover rota | Write down a turnaround target for the team and a named backup reviewer for each reviewer's absence. Also measure the reviewer effort lost to waiting, so this hotspot can be priced. | The target and the rota are published on the team page, and the measurement method is written in the ticket. | — | Hotspot #4 | [CONFIRM: owner] |
| T-5 | Count and reproduce duplicate status emails | Record the cost per occurrence for each of the 3 tickets, confirm whether they share a signature, and reproduce the issue. The fix is a separate ticket once the cause is known. | A cost per occurrence (hours, with who counted it) and a reproduction or a "no shared signature" finding are attached to the ticket. | — | Hotspot #5 | [CONFIRM: owner] |

These are draft tickets, not commitments. They reach a sprint through the debt-buffer bucket of sprint planning.

## Outcome signals

- T-1: manual status-cache purges per sprint (baseline 6) — watched over [CONFIRM: weeks] weeks — source: ops log
- T-2: "where is my order" escalations per sprint (baseline 8) — watched over [CONFIRM: weeks] weeks — source: support queue export
- T-3: `test_status_guest` failures per 40 CI runs (baseline 8) — watched over [CONFIRM: weeks] weeks — source: CI run history
- T-4: PR review turnaround, median and count over 24 h (baseline median 17 h, 2 of 4 over 24 h) — watched over [CONFIRM: weeks] weeks — source: PR history
- T-5: duplicate status email tickets per sprint (baseline 3) — watched over [CONFIRM: weeks] weeks — source: support queue export

## Import target

Confluence — the team ops-health page.
Also: each `T-n` remediation row becomes a Jira ticket, copied by hand.

---

A final note: if any of these hotspots is visible to other teams (for example, customer-facing "where is my order" volume), hand it to the TPM as a RAID candidate. This review does not create risk IDs.
