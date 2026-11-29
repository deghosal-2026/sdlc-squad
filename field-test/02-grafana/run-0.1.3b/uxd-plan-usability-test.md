# Usability test plan — "Go back to x" button for returning to the previous view

Kit 0.1.3 · Skill uxd/plan-usability-test · Schema usability-test@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] · Run: plan ·
> Tests: FL-1 / ST-2 / ST-3 / ST-4 / ST-5

## Objective & decision

Proposed: the one decision this test informs is whether people can return to the previous context through FL-1 without help, so the flow spec can be accepted for the SDE's design. The input names no decision; this is the one the flow spec leaves open (button location, what "x" names and what is restored are all open in the flow spec, Q-1 and Q-2). Accept or replace it.

## Method & logistics

| Item | Value | Source |
|---|---|---|
| Method | Proposed: moderated, task-based sessions, one participant at a time, thinking aloud, with the scenario tasks below read verbatim (reason: the open items are about what people do and expect, which needs observation, not opinion) | Proposed by UXD |
| Prototype / build | [CONFIRM: prototype or build]; it must show ST-1, ST-2, ST-3 and ST-5, and ST-4 if UT-5 is run | not supplied |
| Session length | [CONFIRM: session length] | not supplied |
| Session dates | [CONFIRM: session dates] | not supplied |
| Moderator | [CONFIRM: moderator] | not supplied |
| Observers | [CONFIRM: observers] | not supplied |
| Consent & recording | [CONFIRM: consent terms] | not supplied |
| Read-back due | [CONFIRM: read-back due date] | not supplied |

## Participants

| Criterion | Value | Source |
|---|---|---|
| Number | [CONFIRM: number of participants] | not supplied |
| Include | Proposed: people who move between views (dashboard, panel, Explore, another dashboard) in one session, matching the PRD's inferred target users (reason: the PRD's segment is unconfirmed, so the test recruits to the inference and can say so). Whether any use keyboard only or a screen reader (UT-3): see Q-4 | Proposed by UXD; PRD target users (inferred, not confirmed) |
| Exclude | Proposed: anyone who worked on this feature or its design | Proposed by UXD |
| Recruiter | [CONFIRM: recruiter] | not supplied |

Participants are labeled P-1 to P-n in the read-back. No names are recorded in the plan.

## Tasks

| ID | Scenario (as read to the participant) | Tests | Success criterion (observable) | Pass threshold |
|---|---|---|---|---|
| UT-1 | "You are looking at one view and you open a different one to look more closely. You have finished and want to carry on from where you were before." | FL-1 / ST-2 / ST-5 | The participant reaches the previous context (ST-5) without moderator help. Recorded: which route they use first, and whether they find the on-screen return affordance unaided. | [CONFIRM: pass threshold] |
| UT-2 | "You have just arrived at this view. Before you do anything, tell me where you think you could go from here, and what you expect would happen." | FL-1 / ST-2 | Probe, no pass or fail. Recorded: whether the participant mentions returning, and what they say the return would take them to (what "x" should name; flow spec Q-2). | none: probe, no pass or fail |
| UT-3 | "Same situation as the first task, but you cannot use a mouse or trackpad. You want to carry on from where you were before." | FL-1 / ST-2 / ST-5 (A11Y-1, A11Y-3) | The participant reaches the previous context (ST-5) using the keyboard alone, without moderator help, and then continues tabbing from a defined element of the previous context (focus target: [CONFIRM: focus target]). | [CONFIRM: pass threshold] |
| UT-4 | "A colleague sends you a link and you open this view straight away, without having been anywhere else first. You want to get back to what you were doing before." | FL-1 / ST-3 | Probe unless the PRD's open question is answered (flow spec Q-4). Recorded: what the participant looks for, what they do, and whether they report expecting a return control that is not shown. | none: probe, no pass or fail |
| UT-5 | "You try to carry on from where you were before, and it does not work." (Run only if the prototype can simulate the failed return.) | FL-1 / ST-4 | The participant states in their own words what happened and reaches a next step of their own choosing, without moderator help. What the next step is: [CONFIRM: recovery behavior] (flow spec Q-5). | [CONFIRM: pass threshold] |

## Measures & severity scale

Recorded per task: completed unaided, completed with help, or not completed; the route the participant took first; time is not recorded unless the user asks for it; and the participant's words, verbatim. For UT-3, whether keyboard focus is visible after the return is noted as observed. Probe tasks (UT-2, UT-4) record observations and verbatims only.

Severity scale for the read-back: the kit's three labels, as the user supplied none.

- **Blocker**: the participant could not complete the task.
- **Major**: the participant completed the task only with help or a workaround.
- **Minor**: the participant completed the task, with hesitation or a stated concern.

Not verified by this plan: whether the prototype can show the states above, and whether the recruit reaches the PRD's inferred target users.

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Is the proposed decision (can people return through FL-1 without help) the one this test should inform? | — | — |
| Q-2 | Which prototype or build is used, and does it show ST-1 to ST-5, including a simulated failed return for UT-5? | — | — |
| Q-3 | What are the session length, dates, moderator, observers, number of participants, recruiter and read-back due date? | — | — |
| Q-4 | What consent and recording terms apply, and are keyboard-only or screen-reader participants recruited for UT-3? Which accessibility standard and level does the org hold this to (flow spec Q-3)? | — | — |
| Q-5 | What counts as a pass for UT-1, UT-3 and UT-5 (threshold)? | — | — |
| Q-6 | Flow spec Q-1, Q-2, Q-4 and Q-5 (scope, button label and what "x" names, no-previous-context behavior, failure behavior) are open upstream; UT-2, UT-4 and UT-5 are probes until they are answered. Which of them should be settled before sessions run? | — | — |

Owners and needed-by dates: [CONFIRM]

## Handoff

To: uxd/plan-usability-test (read-back run, with the session notes) · Carries: UT-1, UT-2, UT-3, UT-4, UT-5 · Open: [CONFIRM: prototype or build]; [CONFIRM: session length]; [CONFIRM: session dates]; [CONFIRM: moderator]; [CONFIRM: observers]; [CONFIRM: consent terms]; [CONFIRM: read-back due date]; [CONFIRM: number of participants]; [CONFIRM: recruiter]; [CONFIRM: pass threshold]; [CONFIRM: focus target]; [CONFIRM: recovery behavior]; [CONFIRM: name]; [CONFIRM: date]; [CONFIRM: owner and needed-by dates for Q-1 to Q-6]

## Import target

Confluence — the research page for this initiative.
