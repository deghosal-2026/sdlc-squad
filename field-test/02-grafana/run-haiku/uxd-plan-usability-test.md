# Usability test plan — "Go back to x" button for returning to the previous view

Kit 0.1.3 · Skill uxd/plan-usability-test · Schema usability-test@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] · Run: plan · Tests: FL-1; ST-2, ST-3, ST-4, ST-5; A11Y-1, A11Y-2, A11Y-3

## Objective & decision

Proposed: the decision this test informs is whether a user who has just moved from one view to another can find the "Go back to x" button and use it to return to the previous view, and whether a user with no return point, or a failed return, is told so. Proposed reason: the flow spec leaves button location, the label and both failure states open (flow spec Q-2, Q-4, Q-5), and only observed sessions can show whether they work.

Not tested here: what is restored on return (PRD Q-2; flow spec ST-5) and which view-to-view moves the button covers (PRD Q-1). The sessions record what participants see and do, not a score on either.

ST-1 (loading) and ST-6 (the existing previous view) are not tested by these tasks.

## Method & logistics

| Item | Value | Source |
|---|---|---|
| Method | Proposed: moderated, task-based sessions, one participant at a time. The moderator reads each UT-n scenario, records what the participant does and says, and does not name a control. Proposed reason: the decision needs observed behavior, not opinion. | Proposed by UXD |
| Prototype / build | [CONFIRM: prototype or build]. The feature is not built yet. The flow spec covers ST-1 to ST-5, so the prototype must show those states (see Q-1). | User: "before we build it"; flow spec |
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
| Include | Proposed: people who move between views (dashboard, panel, Explore, another dashboard) within one session. Proposed reason: this is the PRD's target segment, which is inferred and unconfirmed ([CONFIRM: source for the target segment]). | PRD Target users |
| Exclude | Proposed: people who wrote the PRD or the flow spec, because they already know what the button is meant to do. | Proposed by UXD |
| Recruiter | [CONFIRM: recruiter]. No participants are recruited yet. | User |

## Tasks

| ID | Scenario (as read to the participant) | Tests | Success criterion (observable) | Pass threshold |
|---|---|---|---|---|
| UT-1 | You are on a dashboard and want to look more closely at one panel. Do that, then get back to the dashboard you were on. | FL-1, ST-2, ST-5 | Participant returns to the previous view by activating the "Go back to x" button, and the previous view appears. Recorded: any other route the participant takes, and their words. | [CONFIRM: pass threshold] |
| UT-2 | You have moved to this view from another one and want to go back. Tell me where you would look for a way back, and what you expect it to take you to. | FL-1, ST-2, A11Y-2 | Participant locates the button without a moderator hint and says, in their own words, what it returns them to. The verbatim is recorded. | [CONFIRM: pass threshold] |
| UT-3 | You opened this view directly from a saved link, not from another view. Show me what you would do to get to where you were before. | ST-3 (hiding the button is proposed, flow spec Q-4) | Probe: no pass or fail. Recorded: whether the participant looks for a return control, where they look, and what they say. | None: probe task, no pass or fail |
| UT-4 | You tried to go back to a view and it did not come back. Show me what you would do next. | ST-4 | Participant recognises from the screen that the return did not complete, not just that the view looks different, and says what they would do next. No moderator hint. | [CONFIRM: pass threshold] |
| UT-5 | You cannot use a mouse for this. Get back to the previous view from this one. | FL-1, ST-2, A11Y-1, A11Y-3 | Participant reaches the button by keyboard alone, activates it by keyboard, and keyboard focus lands on [CONFIRM: focus target] in the previous view (A11Y-3). Recorded: each point where the participant stops or asks for help. | [CONFIRM: pass threshold] |

## Measures & severity scale

Recorded per task: completed unaided, completed with help, not completed, and the participant's verbatims, with the participant named P-n.

Severity scale for the read-back. The user has not supplied one, so the kit's three labels apply unless the user supplies their own: [CONFIRM: severity scale].

- **Blocker:** the participant could not complete the task.
- **Major:** the participant completed the task only with help or a workaround.
- **Minor:** the participant completed the task with hesitation or a stated concern.

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Is the prototype clickable or static screens, and can it show states ST-1 to ST-5, ST-4 in particular? | — | — |
| Q-2 | How many participants, and who recruits them? | — | — |
| Q-3 | What are the session length, session dates, moderator and observers? | — | — |
| Q-4 | What are the pass thresholds for UT-1, UT-2, UT-4 and UT-5? (UT-3 is a probe with no pass or fail.) | — | — |
| Q-5 | What are the consent and recording terms? | — | — |
| Q-6 | Which accessibility standard and level does the org hold this product to, and are A11Y-1 to A11Y-3 accepted for UT-2 and UT-5? (Also flow spec Q-3.) | — | — |
| Q-7 | Should a screen-reader user run UT-4 to test A11Y-4 (a failed return announced to assistive technology)? These tasks do not test A11Y-4. | — | — |
| Q-8 | Which severity scale applies, if not the kit's three labels? | — | — |

Owners and needed-by dates: [CONFIRM]

## Handoff

To: uxd/plan-usability-test (read-back run), with the session notes · Carries: UT-1, UT-2, UT-3, UT-4, UT-5 · Open: [CONFIRM: prototype or build]; [CONFIRM: number of participants]; [CONFIRM: recruiter]; [CONFIRM: session length]; [CONFIRM: session dates]; [CONFIRM: moderator]; [CONFIRM: observers]; [CONFIRM: consent terms]; [CONFIRM: read-back due date]; [CONFIRM: source for the target segment]; [CONFIRM: pass threshold]; [CONFIRM: focus target]; [CONFIRM: accessibility standard]; [CONFIRM: severity scale]; [CONFIRM: name]; [CONFIRM: date]

## Import target

Confluence — the research page for this initiative.
