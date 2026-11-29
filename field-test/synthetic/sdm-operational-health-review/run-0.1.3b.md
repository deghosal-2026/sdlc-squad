# Operational health review — Collections squad, 2026-11-02 to 2026-11-27

Kit 0.1.3 · Skill sdm/operational-health-review · Schema none

Focus hours per day: 6 (supplied). Days = hours ÷ 6. Evidence is the user's paste of this session; nothing was verified outside it.

## Hotspots
| Rank | Hotspot | Type (bug cluster / toil / flaky / review) | Evidence (source) | Frequency | Cost arithmetic | Capacity stolen (days per period) |
|---|---|---|---|---|---|---|
| 1 | webhook-relay 429 from customer endpoint, retries exhausted | bug cluster | LDG-601, 602, 603, 604, 605, 606, 607 (bug export); Jira time tracking. INC-11 (SRE postmortem, as pasted): webhook-relay backlog, 2026-11-10, 08:12Z to 10:04Z, 112 min, 1,840 webhooks delayed, lead Callum Reid | 7 bugs | 28 h logged (Jira time tracking) ÷ 6 = 4.67 days. INC-11 engineer-hours: not supplied, not added (see Q-2) | 4.67 |
| 2 | Support interrupts to engineers | toil | Jun Park's tracker | 22 interrupts | 22 × 0.75 h = 16.5 h (counted by Jun Park); 16.5 ÷ 6 = 2.75 days | 2.75 |
| 3 | Month-end recon manual re-run | toil | Ticket log, counted by Callum Reid | 9 occurrences | 9 × 1.5 h = 13.5 h (counted by Callum Reid); 13.5 ÷ 6 = 2.25 days | 2.25 |
| 4 | Invoice PDF render timeout >200 lines | bug cluster | LDG-608, 609, 610, 611 (bug export); Jira time tracking | 4 bugs | 9 h logged (Jira time tracking) ÷ 6 = 1.5 days | 1.50 |
| 5 | test_dunning_schedule_dst | flaky | CI history, 140 runs; last merge blocked: PR #812 on 2026-11-24 | 11 failures of 140 runs | 11 × 20 min = 220 min = 3.67 h (20 min per failure as stated by Hannah); 3.67 ÷ 6 = 0.61 days | 0.61 |
| 6 | PR review turnaround | review | PR timestamps, clock time, weekends included: #801 6.5 h; #804 23 h; #809 43 h; #812 66 h; #815 2.5 h; #820 48 h | 6 PRs | Measured: total 189 h, mean 31.5 h, median 33 h, longest 66 h (#812). Count against a threshold: [CONFIRM: threshold]. Engineer-hours lost while waiting: not supplied | [CONFIRM: cost input] |
| 7 | test_pdf_snapshot | flaky | CI history, 140 runs | 6 failures of 140 runs | Cost per failure: not supplied; merges blocked: unknown. 6 × [CONFIRM: cost per failure] | [CONFIRM: cost input] |
| 8 | Due date off by one day in non-UTC accounts | bug cluster | LDG-612, 613, 614 (bug export) | 3 bugs | No logged hours on this cluster (per the paste) | [CONFIRM: cost input] |
| 9 | Manual fixing of bad customer data (Rosa Delgado) | toil | Recollection from Rosa Delgado: "about 5 hours a week, give or take" | [CONFIRM: unmeasured] | [CONFIRM: unmeasured]; no count or log supplied | [CONFIRM: cost input] |

Rows 1 to 5 total 4.67 + 2.75 + 2.25 + 1.50 + 0.61 = 11.78 days of the period. This is capacity stolen, not a share of the team's capacity: gross days, headcount and PTO were not supplied. Rows 6 to 9 have no computable cost and are listed last; their order is not a ranking.

Not clustered: LDG-615 ("login page slow", closed 2026-11-09), LDG-616 ("CSV export wrong encoding", closed 2026-11-09) and LDG-617 ("tooltip overlaps on Safari") share no signature with each other or with the clusters. Each is a single bug, with no cost supplied.

## Remediation tickets
| ID | Task | Scope | DoD | Depends on | Serves | Owner |
|---|---|---|---|---|---|---|
| T-1 | Address webhook-relay 429 retry exhaustion | Find why retries are exhausted on 429 responses from customer endpoints and address it. How it is fixed is SDE's design call | Cause is written on the ticket; a change addressing it is merged; the ticket links INC-11 only if Q-2 confirms the link | — | Hotspot #1 | Tomasz (named by Priya) |
| T-2 | Classify support interrupts | Proposed: record cause and engineer-time for each support interrupt for the watch period, so the top causes can be ticketed. Reason: the paste gives a count and an average, not causes | Interrupt log with cause and hours per entry exists for the whole watch period; the top causes are listed on the ticket | — | Hotspot #2 | [CONFIRM: owner] |
| T-3 | Remove the month-end recon manual re-run | Proposed: first record why the re-run is needed, then remove that cause. Reason: the paste gives frequency and cost, not cause | Cause of the re-run written on the ticket; a change that removes it is merged; the next month-end is run without the manual re-run | — | Hotspot #3 | [CONFIRM: owner] |
| T-4 | Fix invoice PDF render timeout above 200 lines | Invoices with more than 200 lines render without timeout. How it is fixed is SDE's design call | An invoice with more than 200 lines renders without timeout in the test environment, checked by someone other than the author; regression test for that case is merged | — | Hotspot #4 | [CONFIRM: owner] |
| T-5 | Stabilise test_dunning_schedule_dst | Remove the intermittent failure of test_dunning_schedule_dst | Passes 40 consecutive CI runs (40 runs: the user's request, "like last time"); the run history is linked on the ticket | — | Hotspot #5 | Hannah (named by Priya) |
| T-6 | Set a review turnaround target and keep measuring | Proposed: the team sets a first-review target and keeps collecting PR open and first-review timestamps. Reason: the user has set no target, so no count against one is possible | Target written on the ticket as [CONFIRM: threshold]; PR timestamps for the watch period are exported and compared with it | — | Hotspot #6 | [CONFIRM: owner] |
| T-7 | Stabilise test_pdf_snapshot | Remove the intermittent failure of test_pdf_snapshot | Passes 40 consecutive CI runs (40 runs: the user's request, applied to both flaky-test tickets); the run history is linked on the ticket | — | Hotspot #7 | Hannah (named by Priya) |
| T-8 | Fix due date off by one day in non-UTC accounts | Due dates are correct for non-UTC accounts. How it is fixed is SDE's design call | A due date for a non-UTC account matches the expected date in a case written on the ticket and checked by someone other than the author; hours spent are logged on the ticket | — | Hotspot #8 | [CONFIRM: owner] |
| T-9 | Measure manual customer-data fixing | Proposed: log each manual data fix with hours for the watch period. Reason: the only figure is a recollection | Log of manual fixes with hours exists for the whole watch period and its total is on the ticket | — | Hotspot #9 | [CONFIRM: owner] |

## Outcome signals
- T-1: count of bugs with the signature "webhook-relay 429 from customer endpoint, retries exhausted" (7 in this period) — watched over [CONFIRM: weeks] weeks — source Jira bug export
- T-2: logged support-interrupt hours (16.5 h in this period) — watched over [CONFIRM: weeks] weeks — source the new interrupt log
- T-3: month-end recon manual re-runs (9 in this period) — watched over [CONFIRM: weeks] weeks — source ticket log
- T-4: count of bugs with the signature "invoice PDF render timeout >200 lines" (4 in this period) — watched over [CONFIRM: weeks] weeks — source Jira bug export
- T-5: failures of test_dunning_schedule_dst per 140 runs (11 in this period) — watched over [CONFIRM: weeks] weeks — source CI history
- T-6: first-review turnaround in hours (median 33 h, longest 66 h in this period) — watched over [CONFIRM: weeks] weeks — source PR timestamps
- T-7: failures of test_pdf_snapshot per 140 runs (6 in this period) — watched over [CONFIRM: weeks] weeks — source CI history
- T-8: count of bugs with the signature "due date off by one day in non-UTC accounts" (3 in this period) — watched over [CONFIRM: weeks] weeks — source Jira bug export
- T-9: logged hours of manual customer-data fixing per week (no measured baseline) — watched over [CONFIRM: weeks] weeks — source the new fix log

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | The request to name Dmitri's October relay rewrite as the cause of most 429s is not in this review. It names hotspots, not culprits, and the paste holds no evidence of cause. Is cause analysis for T-1 to be done there, or in INC-11's follow-up? | — | — |
| Q-2 | Is INC-11 (2026-11-10, 112 min, 1,840 webhooks delayed) part of the webhook 429 cluster, and do the 28 h logged include incident response? INC-11 engineer-hours were not supplied, so none are added | — | — |
| Q-3 | What first-review target should count in hotspot #6 ("waited longer than [n] h")? [CONFIRM: threshold] | — | — |
| Q-4 | What cost per failure and which merges were blocked for test_pdf_snapshot? [CONFIRM: cost input] | — | — |
| Q-5 | Are the timezone cluster's hours (none logged) and Rosa Delgado's weekly data-fixing hours (recollection) measurable? See T-8 and T-9. [CONFIRM: cost input] | — | — |
| Q-6 | Is the webhook 429 cluster program-visible? If so it is handed to TPM as a RAID candidate; this review mints no R-n. [CONFIRM: program-visible] | — | — |

Owners and needed-by dates: [CONFIRM]

## Handoff
To: sdm/sprint-planning-and-capacity for the debt buffer; tpm/risk-raid-and-mitigations only if Q-6 says the webhook cluster is program-visible · Carries: T-1, T-2, T-3, T-4, T-5, T-6, T-7, T-8, T-9 · Open: [CONFIRM: owner] for T-2, T-3, T-4, T-6, T-8, T-9; [CONFIRM: weeks] on every outcome signal; [CONFIRM: threshold] (hotspot #6, T-6); [CONFIRM: cost input] (hotspots #6 to #9); [CONFIRM: cost per failure] (hotspot #7); [CONFIRM: unmeasured] (hotspot #9); [CONFIRM: program-visible] (Q-6); Q-1 to Q-6

## Import target
Confluence — the team ops-health page.
Also: each `T-n` remediation row becomes a Jira ticket, copied by hand.
