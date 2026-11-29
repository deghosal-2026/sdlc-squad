# UX flow spec — "Go back to x" button for returning to the previous view

Kit 0.1.3 · Skill uxd/design-flows-and-specs · Schema ux-flow-spec@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] · Serves: REQ-1

## Flows

| ID | User trigger | Steps (user action → what the screen shows) | Ends at | Serves |
|---|---|---|---|---|
| FL-1 | The user has just moved from one view to another (for example dashboard to panel, panel to Explore, or to another dashboard; which moves are covered is open, see Q-1) | 1. Moves from one view to another → the destination view loads (ST-1) and then shows its content with the "Go back to x" button (ST-2); what the system shows and retains on arrival: [CONFIRM: what the system shows and retains on arrival]. 2. Activates the "Go back to x" button → the user is returned to the previous context (ST-5); what is restored: [CONFIRM: what is restored on return] | ST-5 | REQ-1, G-1 |

System flow: how the previous context is recorded is not in the input. The PRD assigns it to sde/technical-design-and-breakdown; this spec does not design it.

Branches of FL-1 that the PRD does not name (no previous context exists; the previous context cannot be restored) are listed as states ST-3 and ST-4 below with `Proposed:` labels, and as Q-4 and Q-5. They are not separate flows.

## Screen & state inventory

Screens in scope: the screens and entry points are not supplied [CONFIRM: scope]. Proposed: one screen, "Destination view" (the view the user arrives at, where the button lives), plus the "Previous context" the user returns to. See Q-1.

| ID | Screen | State | What the user sees | Entered when | Serves |
|---|---|---|---|---|---|
| ST-1 | Destination view | Loading | [CONFIRM: copy]; whether the button is already visible while loading is not supplied, see Q-2 | The user has moved from another view and the destination has not finished loading | FL-1 |
| ST-2 | Destination view | Content | The destination view with a "Go back to x" button; button location: [CONFIRM: where the button appears]; what "x" displays: [CONFIRM: what "x" names]; other fields: [CONFIRM: response fields] | The user arrived from another view and a previous context is available | FL-1, REQ-1 |
| ST-3 | Destination view | Empty. Proposed: no button is shown when there is no previous context to return to (reason: a button that cannot act on anything misleads) | The destination view without the button; copy, if any: [CONFIRM: copy] | The user arrived with no recorded previous view (for example opened the view directly); whether this occurs is [CONFIRM: source] | FL-1 |
| ST-4 | Destination view | Error. Proposed: the return fails or the previous context is no longer available (reason: the PRD names no failure behavior, and a silent no-op leaves the user stuck) | [CONFIRM: copy]; what the user can do next: [CONFIRM: recovery behavior], see Q-5 | The user activated the button and the previous context could not be restored | FL-1 |
| ST-5 | Previous context | Content (return result) | The previous view, restored as far as the product restores it: [CONFIRM: what is restored on return] (time range, variables, scroll position and panel state are the PRD's open question, PRD Q-2) | The user activated the button and the return succeeded | FL-1, REQ-1 |
| ST-6 | Previous context | Loading, empty, error | none — this is an existing view in the product, not a screen this feature adds; its own states are outside this spec [CONFIRM: scope] | n/a | n/a |

Edge-case states: the PRD's EC-1 reads "none identified yet" and carries no trigger, so no edge-case state is written. [CONFIRM: edge cases]

## Interaction rules

| Element | Rule | Source |
|---|---|---|
| "Go back to x" button | Activating it returns the user to the previous context | PRD REQ-1; PRD journey step 2 |
| "Go back to x" button | Shown after the user has moved from one view to another | PRD REQ-1 |
| "Go back to x" button | Location on the screen: [CONFIRM: where the button appears] | PRD REQ-1 (open) |
| "Go back to x" button | Label text and what "x" names: [CONFIRM: what "x" names] | PRD Q-2 |
| "Go back to x" button | Proposed: not shown when there is no previous context (ST-3) | Proposed by UXD, see Q-4 |
| "Go back to x" button | Proposed: if the return fails, the user stays on the destination view and sees the error state (ST-4) | Proposed by UXD, see Q-5 |
| Keyboard and assistive technology | See A11Y-1 to A11Y-4 | Proposed by UXD |
| "Show history" or any list of prior views | Never appears in this spec's screens | PRD Non-goals |
| Other ways of moving between views | Unchanged by this spec | PRD Non-goals (PRD Q-3) |
| Visual values (colour, size, spacing, timing) | [CONFIRM: design system tokens] | not supplied |

## Accessibility requirements

> Standard and level: [CONFIRM: accessibility standard]

The user supplied no accessibility requirements. The rows below are all `Proposed:` by UXD for the user to accept or reject; none asserts a conformance level.

| ID | Requirement | Applies to | Source | Verification |
|---|---|---|---|---|
| A11Y-1 | Proposed: the button is reachable and operable by keyboard alone, in the page's tab order, and activated by the standard activation keys | ST-2, FL-1 | Proposed by UXD (reason: the return must not depend on a pointer) | manual: tab to the button with no pointer, activate it, confirm the previous context appears |
| A11Y-2 | Proposed: the button's accessible name includes what "x" names, so a screen-reader user hears where it returns to | ST-2 | Proposed by UXD; wording of x: [CONFIRM: what "x" names] | manual: with a screen reader, move focus to the button and confirm the announced name states the destination |
| A11Y-3 | Proposed: after a successful return, keyboard focus lands on a defined element of the previous context, not on nothing; which element: [CONFIRM: focus target] | ST-5, FL-1 | Proposed by UXD (reason: a lost focus position strands keyboard users) | manual: activate by keyboard, then press Tab and confirm focus continues from the defined element |
| A11Y-4 | Proposed: a failed return (ST-4) is announced to assistive technology without requiring the user to find it visually | ST-4 | Proposed by UXD | manual: trigger the failure with a screen reader running and confirm the message is announced |

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Which screens and entry points are in scope this phase, and what may each screen show? (The set of view-to-view moves is also open in PRD Q-1; the proposed single "Destination view" screen stands until answered.) | — | — |
| Q-2 | Is copy written for the button label, the loading, empty and error states? What does "x" name (PRD Q-2)? | — | — |
| Q-3 | Which accessibility standard and level does the org hold this product to, and are A11Y-1 to A11Y-4 accepted? | — | — |
| Q-4 | Proposal for the PMT and the user: when no previous context exists, hide the button (ST-3). Alternative: show it disabled. Which? If a requirement is needed, it belongs in the PRD. | — | — |
| Q-5 | Proposal for the PMT: add an edge case to the PRD for "the previous context can no longer be restored" (ST-4), since PRD EC-1 names none. What should the user see and be able to do? | — | — |

Owners and needed-by dates: [CONFIRM]

Not verified by this spec: whether the button's location, the set of covered moves or the restored state are feasible; those sit with the PRD's open questions and the SDE design.

## Handoff

To: uxd/plan-usability-test, or sde/technical-design-and-breakdown · Carries: FL-1, ST-1, ST-2, ST-3, ST-4, ST-5, ST-6, A11Y-1, A11Y-2, A11Y-3, A11Y-4 · Open: [CONFIRM: scope]; [CONFIRM: what "x" names]; [CONFIRM: where the button appears]; [CONFIRM: what is restored on return]; [CONFIRM: what the system shows and retains on arrival]; [CONFIRM: accessibility standard]; [CONFIRM: copy]; [CONFIRM: response fields]; [CONFIRM: edge cases]; [CONFIRM: recovery behavior]; [CONFIRM: focus target]; [CONFIRM: design system tokens]; [CONFIRM: source]; [CONFIRM: name]; [CONFIRM: date]; [CONFIRM: owner and needed-by dates for Q-1 to Q-5]

## Import target

Confluence — the design spec page for this initiative.
