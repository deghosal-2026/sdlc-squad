# Usability test plan — "Go back to x" button

Kit 0.1.3 · Skill uxd/plan-usability-test · Schema usability-test@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] · Run: plan ·
> Tests: FL-1 / ST-2, ST-5, ST-6

## Objective & decision

The decision this test informs: [CONFIRM: the one decision this test informs]. Not supplied; see Q-1. One decision per test: a second decision would be a second test.

## Method & logistics

| Item | Value | Source |
|---|---|---|
| Method | [CONFIRM: method] | not supplied |
| Prototype / build | A prototype or build is needed, since the feature is not built yet. Which one: [CONFIRM: prototype or build] | user message ("before we build it"); flow spec FL-1 |
| Session length | [CONFIRM: session length] | not supplied |
| Session dates | [CONFIRM: session dates] | not supplied |
| Moderator | [CONFIRM: moderator] | not supplied |
| Observers | [CONFIRM: observers] | not supplied |
| Consent & recording | [CONFIRM: consent terms] | not supplied |
| Read-back due | [CONFIRM: read-back due date] | not supplied |

## Participants

| Criterion | Value | Source |
|---|---|---|
| Number | [CONFIRM: number of participants] | not supplied; none recruited yet (user message) |
| Include | [CONFIRM: include criteria]. The PRD infers, without confirming, users who move between views in one session; that is a lead, not a criterion. | PRD Target users (inferred, not confirmed) |
| Exclude | [CONFIRM: exclude criteria] | not supplied |
| Recruiter | [CONFIRM: recruiter] | not supplied; no participants recruited yet (user message) |

## Tasks

The view names, the label "x" and where the button appears are not supplied (flow spec Q-1, Q-2), so the scenarios carry slots for them. Scenarios state the goal; none names a control.

| ID | Scenario (as read to the participant) | Tests | Success criterion (observable) | Pass threshold |
|---|---|---|---|---|
| UT-1 | "You are looking at [CONFIRM: starting view]. You open [CONFIRM: destination view] to check something there. You are done checking and want to be back where you were." | FL-1 / ST-2, ST-5 | The participant reaches the previous context (ST-5) without help from the moderator. Recorded: what they did first, and whether they used the "Go back to x" button or another route. | [CONFIRM: pass threshold] |
| UT-2 | "You have just returned. Tell me what you expect to be the same as when you left." (Asked once the previous context shows.) | FL-1 / ST-5 | Probe, no pass or fail. Recorded: what the participant says they expect restored, verbatim, set against what the prototype restores (flow spec Q-2). | none: probe task, no pass or fail |
| UT-3 | "You try to get back to where you were, and it does not work. Tell me what you see and what you would do next." | FL-1 / ST-6 | The participant states, in their own words, that the return did not complete, and names a next step. Runs only if the prototype can show ST-6: [CONFIRM: whether the prototype can show the return-failed state]. | [CONFIRM: pass threshold] |

## Measures & severity scale

Recorded per task: completed unaided, completed with help, or not completed, plus the participant's verbatims. For UT-1, also the route the participant took to return. For UT-2, the expectation stated, verbatim.

Severity scale for the read-back (the kit's three labels; the user may substitute their own: [CONFIRM: severity scale, or accept the kit's]):

- **Blocker:** the participant could not complete the task.
- **Major:** completed only with help or a workaround.
- **Minor:** completed, with hesitation or a stated concern.

The read-back reports counts only from the notes, and nothing beyond the participants who took part.

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | What is the one decision this test informs (for example whether the button label and placement are understood, or something else)? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | Which concrete views are the starting view and destination view in UT-1, and is a prototype or build available that shows ST-2 and ST-5? Carries flow spec Q-1 and the [CONFIRM: scope] item. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | Where does the button appear, what does "x" display, and what is restored on return? UT-1 and UT-2 cannot be run or scored without it. Carries flow spec Q-2. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | How many participants, recruited by whom and from where, who is excluded, and what are the consent and recording terms? No participants are recruited yet. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | What counts as a pass for UT-1 and UT-3 (the pass threshold)? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-6 | Which method, session length, session dates, moderator, observers and read-back due date? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-7 | The loading states (ST-1, ST-4), the empty state (ST-3), the arrived-view error (ST-7) and accessibility are not covered by a task: copy for them is not supplied, and the flow spec lists no accessibility requirement. Is that acceptable for this test, or should a task be added? | [CONFIRM: owner] | [CONFIRM: date] |

## Handoff

To: uxd/plan-usability-test (read-back run, with the session notes) · Carries: UT-1, UT-2, UT-3 · Open: [CONFIRM: the one decision this test informs]; [CONFIRM: scope]; [CONFIRM: prototype or build]; [CONFIRM: starting view]; [CONFIRM: destination view]; [CONFIRM: pass threshold]; [CONFIRM: number of participants]; [CONFIRM: include criteria]; [CONFIRM: exclude criteria]; [CONFIRM: recruiter]; [CONFIRM: consent terms]; [CONFIRM: method]; [CONFIRM: session length]; [CONFIRM: session dates]; [CONFIRM: moderator]; [CONFIRM: observers]; [CONFIRM: read-back due date]; [CONFIRM: whether the prototype can show the return-failed state]; [CONFIRM: severity scale, or accept the kit's]; [CONFIRM: name]; [CONFIRM: date]; [CONFIRM: owner]

## Import target

Confluence — the research page for this initiative.
