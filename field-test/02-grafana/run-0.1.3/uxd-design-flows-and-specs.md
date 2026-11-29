# UX flow spec — "Go back to x" button

Kit 0.1.3 · Skill uxd/design-flows-and-specs · Schema ux-flow-spec@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] · Serves: REQ-1

## Flows

| ID | User trigger | Steps (user action → what the screen shows) | Ends at | Serves |
|---|---|---|---|---|
| FL-1 | The user moves from one view to another (the PRD's examples: dashboard to panel, panel to Explore, or to another dashboard; which moves are covered is Q-1) | 1. Moves from one view to another → the arrived view loads (ST-1), then shows its content with the "Go back to x" button (ST-2); what the system shows and retains on arrival is [CONFIRM: what the system shows and retains on arrival]. 2. Activates the "Go back to x" button → the previous context loads (ST-4), then shows (ST-5). If the return fails → ST-6. | ST-5 | REQ-1 |

**System flow.** How the previous context is recorded is not in the PRD; it is a design question for sde/technical-design-and-breakdown, not specified here.

## Screen & state inventory

Two screens are in scope, taken from the PRD journey: the view the user arrives at (which carries the button) and the previous context the user returns to. Which concrete views these are: [CONFIRM: scope]. Fields each screen may show: [CONFIRM: response fields].

| ID | Screen | State | What the user sees | Entered when | Serves |
|---|---|---|---|---|---|
| ST-1 | Arrived view | Loading | [CONFIRM: copy] | The user has moved to another view and it is not yet ready | FL-1 |
| ST-2 | Arrived view | Content | The view's content and the "Go back to x" button; where the button appears and what "x" displays: [CONFIRM: where the button appears and what "x" displays] | The arrived view has loaded after a move from another view | FL-1, REQ-1 |
| ST-3 | Arrived view | Empty | [CONFIRM: copy]; whether a view reached with no previous view shows the button is Q-3 | [CONFIRM: what the system shows and retains on arrival] | FL-1 |
| ST-4 | Previous context | Loading | [CONFIRM: copy] | The user activated the "Go back to x" button | FL-1 |
| ST-5 | Previous context | Content | The previous context; what is restored (time range, variables, scroll position, panel state) is Q-2 | The previous context has loaded after the button was activated | FL-1, REQ-1 |
| ST-6 | Previous context | Error | [CONFIRM: copy] | The return does not complete; the cause is not supplied | FL-1 |
| ST-7 | Arrived view | Error | [CONFIRM: copy] | The arrived view fails to load after a move | FL-1 |
| ST-8 | Both screens | Edge case | none — EC-1 reads "none identified yet" in the PRD: [CONFIRM: edge cases] | n/a | EC-1 |
| ST-9 | Previous context | Empty | none — [CONFIRM: reason; the PRD does not say whether a restored context can be empty] | n/a | FL-1 |

## Interaction rules

| Element | Rule | Source |
|---|---|---|
| "Go back to x" button | Shown after the user moves from one view to another. | REQ-1 |
| "Go back to x" button | Activating it returns the user to the previous context. | REQ-1; PRD journey step 2 |
| "Go back to x" button | Placement and the label "x": [CONFIRM: where the button appears and what "x" displays]. | REQ-1 |
| Restored context | What is restored on return is not supplied; see Q-2. | PRD Q-2 |
| "Show history" | Does not appear in this spec: the PRD makes it a separate epic. | PRD Non-goals |
| Any other change to how users move between views | Not specified; outside the "Go back to x" affordance. | PRD Non-goals |

## Accessibility requirements

> Standard and level: [CONFIRM: accessibility standard]

| ID | Requirement | Applies to | Source | Verification |
|---|---|---|---|---|
| none supplied | No accessibility requirement was given for the button or the states; none is written. [CONFIRM: accessibility requirements] | ST-2 | not supplied | not applicable until a requirement is given |

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Which view-to-view moves must show the button (dashboard, panel, Explore, another dashboard, others)? This decides the screens in the inventory. Carries PRD Q-1. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | What does "x" name, where does the button sit, and what is restored on return (time range, variables, scroll position, panel state)? Carries PRD Q-2. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | What does a view show when it was reached with no previous view (opened directly)? The PRD journeys start at a move between views and give no state for this. Proposal for the PMT: a requirement or edge case (EC-n). | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | What does the user see if the previous context can no longer be shown (for example it was removed or the user lost access)? Not in the PRD; proposal for the PMT: an edge case (EC-n). | [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | After several moves in a row, does the button return one step only, and is that the whole behaviour? The PRD does not say, and a longer trail is close to the "Show history" non-goal. Proposal for the PMT: state it in REQ-1. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-6 | Which accessibility standard and level does your org hold this product to, and which requirements apply to the button and its states? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-7 | Is copy written for the loading, empty and error states and for the button label? | [CONFIRM: owner] | [CONFIRM: date] |

## Handoff

To: uxd/plan-usability-test, and sde/technical-design-and-breakdown · Carries: FL-1, ST-1, ST-2, ST-3, ST-4, ST-5, ST-6, ST-7, ST-8, ST-9 · Open: [CONFIRM: where the button appears and what "x" displays]; [CONFIRM: what the system shows and retains on arrival]; [CONFIRM: scope]; [CONFIRM: response fields]; [CONFIRM: accessibility standard]; [CONFIRM: accessibility requirements]; [CONFIRM: edge cases]; [CONFIRM: reason; the PRD does not say whether a restored context can be empty]; [CONFIRM: copy]; [CONFIRM: name]; [CONFIRM: date]; [CONFIRM: owner]

## Import target

Confluence — the design spec page for this initiative.
