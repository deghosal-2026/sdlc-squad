# UX flow spec — "Go back to x" button

Kit 0.1.3 · Skill uxd/design-flows-and-specs · Schema ux-flow-spec@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] · Serves: REQ-1 (serves G-1)

## Flows

| ID | User trigger | Steps (user action → what the screen shows) | Ends at | Serves |
|---|---|---|---|---|
| FL-1 | The user moves from one view to another: dashboard to panel, panel to Explore, or to another dashboard (move list inferred from the PRD; see Q-1) | 1. The user moves to the new view → [CONFIRM: what the view shows and retains on arrival]. 2. The user sees the "Go back to x" button → [CONFIRM: where the button appears]. 3. The user activates "Go back to x" → the user is returned to the previous context; what is restored is [CONFIRM: restored state on return]. | ST-6 | REQ-1; PRD user journeys, steps 1–2 |

System flow: how the previous context is recorded is not in the input. The PRD assigns it to sde/technical-design-and-breakdown as a design question. This spec does not decide it.

## Screen & state inventory

Destination view: the view the user arrives at. Copy for every state: [CONFIRM: copy].

| ID | Screen | State | What the user sees | Entered when | Serves |
|---|---|---|---|---|---|
| ST-1 | Destination view | Loading | [CONFIRM: loading state for the button] | The user has moved to the view and it is still loading | FL-1 |
| ST-2 | Destination view | Content | The "Go back to x" button; the label shows [CONFIRM: what "x" displays] | The user has moved from a previous context and the view has loaded | FL-1, REQ-1 |
| ST-3 | Destination view | Empty | Proposed: no button is shown, because there is nothing to return to (see Q-7) | No previous context exists | FL-1 |
| ST-4 | Destination view | Error | [CONFIRM: error state and copy] | [CONFIRM: error trigger] | FL-1 |
| ST-5 | Destination view | Edge case (EC-1) | [CONFIRM: edge cases] | EC-1 has no trigger yet ([CONFIRM: edge cases]) | FL-1 |
| ST-6 | Previous context | Returned | The previous context, with [CONFIRM: restored state on return] restored | The user activates "Go back to x" | FL-1, REQ-1 |

## Interaction rules

| Element | Rule | Source |
|---|---|---|
| "Go back to x" button | Shown after the user moves from one view to another (ST-2). | REQ-1 |
| "Go back to x" button | Activating it returns the user to the previous context (ST-6). | REQ-1; PRD user journeys, step 2 |
| "Go back to x" button, placement | [CONFIRM: where the button appears] | REQ-1 |
| Label "x" | [CONFIRM: what "x" displays] | REQ-1 |
| Restored state on return | [CONFIRM: restored state on return] (for example time range, variables, scroll position, panel state) | PRD Q-2 |
| Button with no previous context | Proposed: not shown, because there is nothing to return to (ST-3). Accept or reject (Q-7). | Proposed: no input states it |
| "Show history" | Not in this spec. It is a separate epic. | PRD Non-goals |
| Previous-context record | Not specified here. The mechanism is for sde/technical-design-and-breakdown. | PRD System flow |
| Never shown on the button or on return | [CONFIRM: what must never appear] | [CONFIRM: source] |

## Accessibility requirements

> Standard and level: [CONFIRM: accessibility standard]

| ID | Requirement | Applies to | Source | Verification |
|---|---|---|---|---|
| A11Y-1 | The "Go back to x" button can be reached and activated with the keyboard alone, and its focus is visible. | ST-2 · FL-1 | Proposed: no accessibility requirement was supplied. A button that is the only way back must work without a mouse. Accept or reject (Q-6). | manual: Tab from the start of the view to the button, activate it with Enter and with Space, and check that focus is visible; review: [CONFIRM: reviewer] |

No other accessibility requirement was supplied: [CONFIRM: accessibility requirements].

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Which view-to-view moves must the button cover: dashboard, panel, Explore, another dashboard, or others? (PRD Q-1) | — | — |
| Q-2 | Where does the button appear, and what does "x" display? (REQ-1) | — | — |
| Q-3 | What is restored on return: time range, variables, scroll position, panel state? (PRD Q-2) | — | — |
| Q-4 | What does the destination view show and retain on arrival? (PRD user journeys, step 1) | — | — |
| Q-5 | What are the copy and the loading, error and edge-case states (ST-1, ST-4, ST-5), and what is EC-1? | — | — |
| Q-6 | Which accessibility standard and level apply, and is A11Y-1 accepted? | — | — |
| Q-7 | Is the button hidden when there is no previous context (ST-3, Proposed)? | — | — |

Owners and needed-by dates: [CONFIRM]. The requirement gaps for the PMT (PRD Q-3 and Q-4) stay in the PRD and are not repeated here.

## Handoff

To: sde/technical-design-and-breakdown, once Q-1 to Q-4 are answered · Carries: FL-1, ST-1 to ST-6, A11Y-1 · Open: [CONFIRM: where the button appears]; [CONFIRM: what "x" displays]; [CONFIRM: what the view shows and retains on arrival]; [CONFIRM: restored state on return]; [CONFIRM: edge cases]; [CONFIRM: error trigger]; [CONFIRM: loading state for the button]; [CONFIRM: error state and copy]; [CONFIRM: copy]; [CONFIRM: what must never appear]; [CONFIRM: source]; [CONFIRM: accessibility standard]; [CONFIRM: accessibility requirements]; [CONFIRM: reviewer]; [CONFIRM: name]; [CONFIRM: date]

## Import target

Confluence — the design spec page for this initiative.
