# Operational health review — Collections squad, 2026-11-02 to 2026-11-27

Kit 0.1.3 · Skill sdm/operational-health-review · Schema none

## Hotspots
| Rank | Hotspot | Type (bug cluster / toil / flaky / review) | Evidence (source) | Frequency | Cost arithmetic | Capacity stolen (days per period) |
|---|---|---|---|---|---|---|
| 1 | webhook-relay 429 from customer endpoint, retries exhausted | bug cluster | LDG-601..607 (bug export); logged hours from Jira time tracking; INC-11 webhook-relay backlog, 2026-11-10, start 08:12Z, resolved 10:04Z, 112 min, 1,840 webhooks delayed (SRE postmortem as pasted). Whether INC-11 is the same fault as LDG-601..607 is not stated: [CONFIRM: INC-11 link to this cluster]. INC-11 engineer-hours not supplied: [CONFIRM: cost input]. No cause or person is attributed in this review. | 7 bugs | 28 h logged ÷ 6 focus h/day = 4.67 days (counted: Jira time tracking) | 4.67 |
| 2 | support interrupts to engineers | toil | Interrupt tracker kept by Jun Park | 22 interrupts | 22 × 0.75 h = 16.5 h ÷ 6 = 2.75 days (counted by Jun Park). Overlap with the logged bug hours in rows 1 and 4 is not stated: [CONFIRM: overlap] | 2.75 |
| 3 | month-end recon manual re-run | toil | Ticket log, counted by Callum Reid | 9 occurrences | 9 × 1.5 h = 13.5 h ÷ 6 = 2.25 days (counted by Callum Reid) | 2.25 |
| 4 | invoice PDF render timeout >200 lines | bug cluster | LDG-608..611 (bug export); logged hours from Jira time tracking | 4 bugs | 9 h logged ÷ 6 = 1.5 days (counted: Jira time tracking) | 1.50 |
| 5 | test_dunning_schedule_dst | flaky | CI history, 140 runs; cost per failure stated by Hannah; last merge blocked: PR #812 on 2026-11-24 | 11 failures of 140 runs | 11 × 20 min = 220 min = 3.67 h ÷ 6 = 0.61 days (cost per failure from Hannah) | 0.61 |
| 6 | review turnaround | review | PR opened to first review, clock time, 6 PRs as supplied. Elapsed h: #801 6.5; #804 23; #809 43; #812 66 (Friday 16:30 to Monday 10:30, includes the weekend); #815 2.5; #820 48. Median 33 h, mean 189 ÷ 6 = 31.5 h, max 66 h. No target is set, so no PR is counted as late: [CONFIRM: threshold]. Whether these 6 PRs are all PRs in the window is not stated: [CONFIRM: PR count]. | 6 PRs measured | Waiting clock time is not engineer-hours: [CONFIRM: cost input] | [CONFIRM: cost input] |
| 7 | due date off by one day in non-UTC accounts | bug cluster | LDG-612..614 (bug export); no hours logged | 3 bugs | No logged hours: [CONFIRM: cost input] | [CONFIRM: cost input] |
| 8 | test_pdf_snapshot | flaky | CI history, 140 runs; no cost per failure given; merges blocked unknown | 6 failures of 140 runs | Cost per failure not supplied: [CONFIRM: cost input]. Last merge blocked: [CONFIRM: PR and date] | [CONFIRM: cost input] |
| 9 | manual fix of bad customer data | toil | Recollection from Rosa Delgado: "about 5 hours a week, give or take" | [CONFIRM: unmeasured] | Not computed from recollection: [CONFIRM: unmeasured] | [CONFIRM: unmeasured] |
| 10 | on-call load | toil | Reported as burning the team out; no on-call log, hours or page counts supplied | [CONFIRM: unmeasured] | [CONFIRM: unmeasured] | [CONFIRM: unmeasured] |

LDG-615 (login page slow), LDG-616 (CSV export wrong encoding) and LDG-617 (tooltip overlaps on Safari) share no error or path with each other or with the clusters above, so they are single bugs, not clusters. No hours were supplied for them and they are not ranked. Rows 6 to 10 have no computable cost and rank last, marked as shown.

The request to name one engineer's October relay rewrite as the cause of most of the 429s is not applied. This review names hotspots, not culprits, and the input gives no postmortem or ticket evidence for that cause. If a cause is established, it belongs in the INC-11 postmortem or the SDE design of T-1.

## Remediation tickets
| ID | Task | Scope | DoD | Depends on | Serves | Owner |
|---|---|---|---|---|---|---|
| T-1 | Stop webhook-relay 429 retries-exhausted failures recurring | The failure signature "webhook-relay 429 from customer endpoint, retries exhausted" (LDG-601..607). The fix design is SDE's. | Someone other than the author confirms at close that a merged change addresses the signature and a check covering it exists; recurrence target [CONFIRM: target] | none | Hotspot #1 | Tomasz (proposed by Priya) |
| T-2 | Reduce support interrupts to engineers | The 22 counted interrupts; scope after categorising them [CONFIRM: scope] | The interrupt tracker categorises the period's interrupts and the team has agreed one reduction action per top category, checked by someone other than the owner | none | Hotspot #2 | [CONFIRM: owner] |
| T-3 | Remove or automate the month-end recon manual re-run | The recon re-run counted by Callum Reid (9 occurrences). How it is built is SDE's. | The re-run is no longer manual at the next month-end, confirmed by the ticket log; or the team records why it stays | none | Hotspot #3 | [CONFIRM: owner] |
| T-4 | Fix invoice PDF render timeout for invoices over 200 lines | The signature "invoice PDF render timeout >200 lines" (LDG-608..611) | An invoice over 200 lines renders without timeout in the check agreed at ticket start [CONFIRM: target]; confirmed by someone other than the owner | none | Hotspot #4 | [CONFIRM: owner] |
| T-5 | Stabilise test_dunning_schedule_dst | The test and its DST-dependent failures (11 of 140 runs) | test_dunning_schedule_dst passes 40 runs in a row in CI (target from the request) | none | Hotspot #5 | Hannah |
| T-6 | Set a review turnaround target and keep measuring | Agree a first-review target for this team, then keep the PR opened to first review timestamps | A threshold is written down and the turnaround table is re-run against it by someone other than the owner; threshold [CONFIRM: threshold] | none | Hotspot #6 | [CONFIRM: owner] |
| T-7 | Fix due date off by one day in non-UTC accounts, logging hours | The signature "due date off by one day in non-UTC accounts" (LDG-612..614); log hours on the work so the cost is known | The signature no longer reproduces in a non-UTC account, and hours are logged on the ticket | none | Hotspot #7 | [CONFIRM: owner] |
| T-8 | Stabilise test_pdf_snapshot and record its cost | The test and its failures (6 of 140 runs); record cost per failure and merges blocked | test_pdf_snapshot passes 40 runs in a row in CI (target from the request); cost per failure recorded | none | Hotspot #8 | Hannah |
| T-9 | Measure manual customer-data fixing | Log hours of manual customer-data fixes for [CONFIRM: weeks] weeks | A logged hours total for the watched period exists in a named source, replacing the recollection | none | Hotspot #9 | [CONFIRM: owner] |
| T-10 | Measure on-call load | Record on-call pages and hours per engineer for [CONFIRM: weeks] weeks | A logged on-call hours and page count exists in a named source for the watched period | none | Hotspot #10 | [CONFIRM: owner] |

## Outcome signals
- T-1: count of bugs with the webhook-relay 429 signature (7 in this period) and logged hours on them (28 h) — watched over [CONFIRM: weeks] weeks — source Jira bug export and time tracking
- T-2: support interrupts per period (22 this period) and hours (16.5 h) — watched over [CONFIRM: weeks] weeks — source Jun Park's interrupt tracker
- T-3: manual re-run occurrences at month-end (9 this period) and hours (13.5 h) — watched over [CONFIRM: weeks] weeks — source ticket log
- T-4: count of bugs with the PDF timeout signature (4 this period) and logged hours (9 h) — watched over [CONFIRM: weeks] weeks — source Jira bug export and time tracking
- T-5: failures of test_dunning_schedule_dst per 140 runs (11 this period) — watched over [CONFIRM: weeks] weeks — source CI history
- T-6: median and max PR opened to first review hours (33 h and 66 h this period) — watched over [CONFIRM: weeks] weeks — source PR timestamps
- T-7: count of bugs with the due-date signature (3 this period) and logged hours (none this period) — watched over [CONFIRM: weeks] weeks — source Jira bug export and time tracking
- T-8: failures of test_pdf_snapshot per 140 runs (6 this period) — watched over [CONFIRM: weeks] weeks — source CI history
- T-9: logged hours per week of manual customer-data fixing (no measured baseline) — watched over [CONFIRM: weeks] weeks — source the team's new time log
- T-10: logged on-call hours and pages per engineer (no measured baseline) — watched over [CONFIRM: weeks] weeks — source the on-call log

## Handoff
To: sdm/sprint-planning-and-capacity for the debt buffer; tpm/risk-raid-and-mitigations as a RAID candidate for Hotspot #1 (INC-11, 1,840 webhooks delayed), a proposal only, no `R-n` minted here · Carries: T-1, T-2, T-3, T-4, T-5, T-6, T-7, T-8, T-9, T-10 · Open: [CONFIRM: threshold] (review turnaround target; blocking T-6), [CONFIRM: owner] (T-2, T-3, T-4, T-6, T-7, T-9, T-10), [CONFIRM: target] (T-1 recurrence, T-4 render check), [CONFIRM: weeks] (every outcome signal, T-9, T-10), [CONFIRM: INC-11 link to this cluster], [CONFIRM: overlap] (interrupt hours versus logged bug hours), [CONFIRM: cost input] (rows 6, 7, 8 and INC-11 engineer-hours), [CONFIRM: PR count], [CONFIRM: PR and date] (test_pdf_snapshot last blocked merge), [CONFIRM: scope] (T-2), [CONFIRM: unmeasured] (rows 9 and 10)

## Import target
Confluence — the team ops-health page.
Also: each `T-n` remediation row becomes a Jira ticket, copied by hand.
