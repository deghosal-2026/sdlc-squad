# Usability test plan — Order-status self-serve: guest status page

> Status: Draft · Owner: Priya Nair · Last updated: 2026-12-02 · Run: plan ·
> Tests: FL-1 / ST-2, ST-4; FL-2 / ST-3

## Objective & decision
Whether FL-1 and FL-2 ship as specified or change before MS-3.

## Method & logistics
| Item | Value | Source |
|---|---|---|
| Method | Moderated, remote | User message |
| Prototype / build | Clickable prototype of the guest status page | User message |
| Session length | 30 minutes per session | User message |
| Session dates | 2026-12-08 to 2026-12-09 | User message |
| Moderator | Priya Nair | User message ("Moderator: me"; plan owner Priya Nair) |
| Observers | Rina Shah (PMT); [CONFIRM: DAT observer name] | User message |
| Consent & recording | [CONFIRM: consent terms] | Not supplied |
| Read-back due | 2026-12-10 | User message |

## Participants
| Criterion | Value | Source |
|---|---|---|
| Number | 5 | User message |
| Include | Customers who raised a "where is my order" ticket in the last 30 days | User message |
| Exclude | Anyone from the 2026-11-16 to 2026-11-20 interviews | User message |
| Recruiter | [CONFIRM: recruiter] | Not supplied |

## Tasks
| ID | Scenario (as read to the participant) | Tests | Success criterion (observable) | Pass threshold |
|---|---|---|---|---|
| UT-1 | From the email link, find out whether your order has shipped. | FL-1 / ST-2 | The participant states the order's state with no login and no help. | [CONFIRM: pass threshold] |
| UT-2 | Find out when it will arrive. | FL-1 / ST-2 | The participant states the eta. | [CONFIRM: pass threshold] |
| UT-3 | Open the link for an older order and say what you would do next. | FL-2 / ST-3 | The participant says the order is archived. | [CONFIRM: pass threshold] |
| UT-4 | Say whether you would trust this page, and why. | FL-1 / ST-2 | Probe task: no pass or fail; answers recorded as verbatims. Asked because the survey open end "looks like a phish" came up 3 times (user message). | None — probe task |

## Measures & severity scale
Recorded per task for UT-1 to UT-3: completed unaided, completed with help, or not completed, against the task's success criterion, plus the participant's verbatims. UT-4 records verbatims only.

Severity scale: none was supplied, so the read-back will use the kit's three labels:

- **Blocker** — the participant could not complete the task.
- **Major** — completed only with help or a workaround.
- **Minor** — completed, with hesitation or a stated concern.

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | What are the consent and recording terms for these sessions? | [CONFIRM: owner] | Before the first session, 2026-12-08 |
| Q-2 | Who recruits the 5 participants? | [CONFIRM: owner] | [CONFIRM: date] — recruiting has to finish before 2026-12-08 |
| Q-3 | Who is the DAT observer? | [CONFIRM: owner] | Before the first session, 2026-12-08 |
| Q-4 | What is the pass threshold for UT-1, UT-2 and UT-3? The user says none is set; the read-back can report counts without one, but cannot call a task passed or failed. | [CONFIRM: owner] | Before the first session, 2026-12-08 |
| Q-5 | ST-4 (link not recognised) ends FL-1, but no task reaches it. Should a task cover ST-4, or does it stay out of this test? (Proposal only, not added as a task.) | [CONFIRM: owner] | Before the first session, 2026-12-08 |

## Import target
Confluence — the research page for this initiative.
