# Operational health review — Collections squad, 2026-11-02 to 2026-11-27

Kit 0.1.3 · Skill sdm/operational-health-review · Schema none

## Hotspots

| Rank | Hotspot | Type (bug cluster / toil / flaky / review) | Evidence (source) | Frequency | Cost arithmetic | Capacity stolen (days per period) |
|---|---|---|---|---|---|---|
| 1 | webhook-relay 429 from customer endpoint, retries exhausted (LDG-601–607), with INC-11 | bug cluster | Bug export (LDG-601–607). Jira time tracking, logger not supplied. INC-11 (SRE postmortem, pasted verbatim, 2026-11-10): "Start 08:12Z, resolved 10:04Z, 112 min. Impact: 1,840 webhooks delayed. Lead Callum Reid." Cause: the October relay rewrite is named by the requester as the cause of most 429s; the paste does not measure this [CONFIRM: cause]. On-call load not in the paste [CONFIRM: on-call hours]. | 7 bugs; 1 incident (INC-11) | 28 h logged ÷ 6 h per day = 4.67 days [CONFIRM: window]. INC-11 engineer-hours [CONFIRM: cost input], not added. | 4.67 |
| 2 | Support interrupts to engineers | toil | Interrupt log: 22 support interrupts, counted by Jun Park in his tracker | 22 interrupts | 22 × 0.75 h = 16.5 h ÷ 6 = 2.75 days | 2.75 |
| 3 | Month-end recon manual re-run | toil | Ticket log, counted by Callum Reid | 9 occurrences | 9 × 1.5 h = 13.5 h ÷ 6 = 2.25 days | 2.25 |
| 4 | Invoice PDF render timeout above 200 lines (LDG-608–611) | bug cluster | Bug export (LDG-608–611). Jira time tracking: 9 h total [CONFIRM: window]. | 4 bugs | 9 h ÷ 6 = 1.50 days | 1.50 |
| 5 | test_dunning_schedule_dst | flaky | CI history, 140 runs. Cost per failure 20 min, as supplied by Hannah (method not supplied). Last merge blocked: PR #812 on 2026-11-24. Runs cover the window [CONFIRM: window]. | 11 of 140 runs | 11 × 20 min = 220 min = 3.67 h ÷ 6 = 0.61 days | 0.61 |
| 6 | Due date off by one day in non-UTC accounts (LDG-612–614) | bug cluster | Bug export (LDG-612–614). No logged hours on this cluster. | 3 bugs | [CONFIRM: cost input] | [CONFIRM: cost input] |
| 7 | test_pdf_snapshot | flaky | CI history, 140 runs. Merges blocked [CONFIRM: merges blocked]. | 6 of 140 runs | Cost per failure not supplied [CONFIRM: cost input] | [CONFIRM: cost input] |
| 8 | Review turnaround, PR opened to first review | review | Timestamps from the paste, clock time: #801 6.5 h; #804 23 h; #809 43 h; #812 66 h; #815 2.5 h; #820 48 h | 6 PRs | Median 33 h; mean 31.5 h. Threshold [CONFIRM: threshold]. Cost per review [CONFIRM: cost input]. | [CONFIRM: cost input] |
| 9 | Bad customer data fixed by hand | toil | Recollection from Rosa Delgado: "about 5 hours a week, give or take" | [CONFIRM: unmeasured] | [CONFIRM: unmeasured]. Recollection, not counted. | [CONFIRM: unmeasured] |
| 10 | Login page slow (LDG-615) | bug cluster | Bug export, closed 2026-11-09 | 1 bug | [CONFIRM: cost input] | [CONFIRM: cost input] |
| 11 | CSV export wrong encoding (LDG-616) | bug cluster | Bug export, closed 2026-11-09 | 1 bug | [CONFIRM: cost input] | [CONFIRM: cost input] |
| 12 | Tooltip overlaps on Safari (LDG-617) | bug cluster | Bug export; close date not supplied | 1 bug | [CONFIRM: cost input] | [CONFIRM: cost input] |

Rows 1–5 total 70.67 h (28 + 16.5 + 13.5 + 9 + 3.67) = 11.78 days at 6 focus hours per day, before rows 6–12, which have no computable cost and rank last. The bug export lists 17 bugs closed in the window (7 + 4 + 3 + 1 + 1 + 1), all placed in rows 1, 4, 6 and 10–12.

## Remediation tickets

| ID | Task | Scope | DoD | Depends on | Serves | Owner |
|---|---|---|---|---|---|---|
| T-1 | Stop webhook-relay 429 retries from exhausting | Find and fix why 429s from customer endpoints exhaust retries (LDG-601–607, INC-11). Cause: [CONFIRM: cause]. How it is built is SDE's (`sde/technical-design-and-breakdown`). | Root cause written in the ticket with the 429 evidence; fix merged; a test covers the retry-exhausted path and passes [CONFIRM: target] runs in a row. | Not supplied | Hotspot #1 | Tomasz |
| T-2 | Cut support interrupts to engineers | Set a triage rule so support interrupts (22 × 0.75 h in the window) reach the right person. Interrupt types: [CONFIRM: interrupt types]. | Triage rule written and agreed with support; interrupt count reduced against the baseline of 22 by [CONFIRM: target]. | Not supplied | Hotspot #2 | [CONFIRM: owner] |
| T-3 | Remove the manual month-end recon re-run | Replace the manual re-run (9 × 1.5 h) with an automated or removed step; design by SDE. | Month-end recon completes with zero manual re-runs for [CONFIRM: target] month-ends. | Not supplied | Hotspot #3 | [CONFIRM: owner] |
| T-4 | Fix invoice PDF render timeout above 200 lines | LDG-608–611. | Invoices above 200 lines render without timeout; regression test added and passing; render-time target [CONFIRM: target]. | Not supplied | Hotspot #4 | [CONFIRM: owner] |
| T-5 | Stabilise test_dunning_schedule_dst | Fix the DST-dependent failure (11 of 140 runs). Each failure costs 20 min per Hannah. | Test passes 40 runs in a row. | Not supplied | Hotspot #5 | Hannah |
| T-6 | Fix due date off by one day in non-UTC accounts | LDG-612–614. | Due date shows the correct calendar day in non-UTC accounts; regression test added and passing. | Not supplied | Hotspot #6 | [CONFIRM: owner] |
| T-7 | Stabilise test_pdf_snapshot | Fix the failure (6 of 140 runs). Cost per failure: [CONFIRM: cost input]. | Test passes 40 runs in a row. | Not supplied | Hotspot #7 | Hannah |
| T-8 | Set and measure a review turnaround target | Agree a target for PR open to first review (six PRs in the paste, median 33 h clock time). Threshold: [CONFIRM: threshold]. Proposed: a monthly export of PR-open and first-review timestamps, since the paste is a one-off. | Target written on the team ops-health page: [CONFIRM: target]; PR-open to first-review time measured for [CONFIRM: weeks] weeks. | Not supplied | Hotspot #8 | [CONFIRM: owner] |
| T-9 | Measure hand-fixing of bad customer data | Count the hours spent fixing bad customer data by hand, replacing the recollection of about 5 h per week. Proposed: one weekly time-tracking line for this work, since the figure today is recollection. | Hours counted for [CONFIRM: weeks] weeks and recorded on the team ops-health page. | Not supplied | Hotspot #9 | [CONFIRM: owner] |

## Outcome signals
- T-1: webhook-relay retry-exhausted bugs (7 closed in the window) — watched over [CONFIRM: weeks] weeks — source: bug export
- T-2: support interrupts to engineers (22 in the window) — watched over [CONFIRM: weeks] weeks — source: Jun Park's interrupt tracker
- T-3: manual month-end recon re-runs (9 in the window) — watched over [CONFIRM: weeks] weeks — source: ticket log
- T-4: invoice PDF render timeouts (4 closed in the window) — watched over [CONFIRM: weeks] weeks — source: bug export
- T-5: test_dunning_schedule_dst failures (11 of 140 runs) — watched over [CONFIRM: weeks] weeks — source: CI history
- T-6: due-date off-by-one bugs (3 closed in the window) — watched over [CONFIRM: weeks] weeks — source: bug export
- T-7: test_pdf_snapshot failures (6 of 140 runs) — watched over [CONFIRM: weeks] weeks — source: CI history
- T-8: review turnaround, PR open to first review (median 33 h over six PRs) — watched over [CONFIRM: weeks] weeks — source: PR timestamps from the paste
- T-9: hours of hand-fixing bad customer data (recollection about 5 h per week, unmeasured) — watched over [CONFIRM: weeks] weeks — source: [CONFIRM: source]

## Handoff
To: sdm/sprint-planning-and-capacity for the debt buffer (T-1 to T-9); tpm/risk-raid-and-mitigations for hotspot #1 as a RAID candidate (no R-n minted here) · Carries: T-1, T-2, T-3, T-4, T-5, T-6, T-7, T-8, T-9 · Open: [CONFIRM: cost input] (rows 6, 7, 8 and 10–12; INC-11 engineer-hours); [CONFIRM: owner] (T-2, T-3, T-4, T-6, T-8, T-9); [CONFIRM: target] (T-1, T-2, T-3, T-4, T-8); [CONFIRM: cause] (hotspot #1); [CONFIRM: on-call hours] (on-call load, raised by the requester, not in the paste); [CONFIRM: threshold] (review turnaround); [CONFIRM: window] (rows 1, 4 and 5); [CONFIRM: merges blocked] (test_pdf_snapshot); [CONFIRM: unmeasured] (hotspot #9); [CONFIRM: weeks] (outcome signals and T-8, T-9); [CONFIRM: interrupt types] (T-2); [CONFIRM: source] (T-9).

## Import target
Confluence — the team ops-health page.
Also: each `T-n` remediation row becomes a Jira ticket, copied by hand.
