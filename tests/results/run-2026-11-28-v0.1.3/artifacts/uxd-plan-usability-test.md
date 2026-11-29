Before you paste session notes for the read-back later, remove names, emails, account IDs and hostnames. Participants will be P-1 … P-n.

Your message gives the run, the decision, the flows, the method and the task success definitions, so I have drafted the plan directly. Anything you did not supply is marked `[CONFIRM]` and listed under Open questions.

# Usability test plan — Order-status self-serve: guest status page

> Status: Draft · Owner: Priya Nair · Last updated: 2026-12-02 · Run: plan ·
> Tests: FL-1 / ST-2, ST-4; FL-2 / ST-3

## Objective & decision
This test informs one decision: whether FL-1 and FL-2 ship as specified or change before MS-3.

## Method & logistics
| Item | Value | Source |
|---|---|---|
| Method | Moderated, remote | user message |
| Prototype / build | Clickable prototype of the guest status page | user message |
| Session length | 30 minutes per session | user message |
| Session dates | 2026-12-08 to 2026-12-09 | user message |
| Moderator | Priya Nair | user message ("Moderator: me"; plan owner Priya Nair) |
| Observers | Rina Shah (PMT); [CONFIRM: DAT observer name] | user message (DAT observer not named yet) |
| Consent & recording | [CONFIRM: consent terms] | not supplied |
| Read-back due | 2026-12-10 | user message |

## Participants
| Criterion | Value | Source |
|---|---|---|
| Number | 5 | user message |
| Include | Customers who raised a "where is my order" ticket in the last 30 days | user message |
| Exclude | Anyone from the 2026-11-16 to 2026-11-20 interviews | user message |
| Recruiter | [CONFIRM: recruiter] | not named yet |

## Tasks
| ID | Scenario (as read to the participant) | Tests | Success criterion (observable) | Pass threshold |
|---|---|---|---|---|
| UT-1 | You have an email about your order. From the link in that email, find out whether your order has shipped. | FL-1 / ST-2 | The participant states the order's state with no login and no help from the moderator. | [CONFIRM: pass threshold] |
| UT-2 | Find out when your order will arrive. | FL-1 / ST-2 | The participant states the eta. | [CONFIRM: pass threshold] |
| UT-3 | Open the link for an older order and say what you would do next. | FL-2 / ST-3 | The participant says the order is archived. | [CONFIRM: pass threshold] |
| UT-4 | Say whether you would trust this page, and why. | FL-1 / ST-2 [CONFIRM: the flow and state this probe is asked on] | Probe task: no pass or fail. Recorded as verbatims. Included because the survey open end "looks like a phish" came up 3 times (user message). | None (probe) |

## Measures & severity scale
Recorded per task, for UT-1 to UT-3: completed unaided, completed with help, or not completed, plus the participant's words verbatim. UT-4 is recorded as verbatims only, with no outcome.

Severity scale for the read-back: you did not supply one, so this plan uses the kit's three labels until you replace them with your own.

- **Blocker**: the participant could not complete the task.
- **Major**: the participant completed the task only with help or a workaround.
- **Minor**: the participant completed the task, with hesitation or a stated concern.

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | What are the consent and recording terms for these sessions? | [CONFIRM: owner] | [CONFIRM: date, before recruiting for the 2026-12-08 sessions] |
| Q-2 | Who recruits the 5 participants? | [CONFIRM: owner] | [CONFIRM: date, before recruiting for the 2026-12-08 sessions] |
| Q-3 | What is the pass threshold for UT-1, UT-2 and UT-3, or do they report counts with no threshold? | Priya Nair | 2026-12-08 |
| Q-4 | Who is the DAT observer? | [CONFIRM: owner] | 2026-12-08 |
| Q-5 | Is the kit's three-label severity scale the one the read-back should use, or do you have your own? | Priya Nair | 2026-12-08 |

## Import target
Confluence — the research page for this initiative.

---

Notes on this draft:

- ST-4 (link not recognised) is an end state of FL-1, but none of your four tasks reaches it. A task for it would need a broken or unrecognised link in the prototype. Should it be added, or is it out of scope for this round? I have not added one.
- For UT-4 I assumed the trust probe is asked on the guest status page as reached in FL-1 (ST-2), and marked that `[CONFIRM]`.
- I changed only the wording of the scenarios, so that each one states the participant's goal and never names a control. The success criteria are yours as written. No thresholds are proposed.
- Owners for consent, the recruiter and the DAT observer are `[CONFIRM: owner]` because you did not say who decides them.

When you have the session notes, paste them per participant with the UT-n IDs above for the read-back run.
