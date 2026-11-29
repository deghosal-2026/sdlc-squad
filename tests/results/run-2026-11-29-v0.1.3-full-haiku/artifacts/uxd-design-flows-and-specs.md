# UX flow spec — Order-status self-serve: guest status page
Kit 0.1.3 · Skill uxd/design-flows-and-specs · Schema ux-flow-spec@0.1.3

> Status: Draft · Owner: Priya Nair (UXD) · Last updated: 2026-12-02 · Serves: REQ-1, REQ-2, EC-1, US-1, US-2, US-3

## Flows
| ID | User trigger | Steps (user action → what the screen shows) | Ends at | Serves |
|---|---|---|---|---|
| FL-1 | Guest taps the status link in the guest order email (the link arrives with MS-2) | 1. Guest taps the status link → loading state (ST-1). 2. Guest reads the page → order state and eta as text (ST-2). 2a. Order is archived → archived message (ST-3). 2b. The order_ref is not recognised → link-not-recognised message (ST-4). | ST-2; branches end at ST-3 and ST-4 | REQ-1 / US-1 / MS-2; EC-1 / US-3 for 2a; REQ-2 / US-2 for the no-personal-data rule |

System flow: the page requests GET /status/{order_ref} and receives the fields {state, eta}. The response carries no other field. Which ST-n the response selects is decided by the response; the response fields for an archived order are [CONFIRM: response fields].

## Screen & state inventory
| ID | Screen | State | What the user sees | Entered when | Serves |
|---|---|---|---|---|---|
| ST-1 | Guest status page | Loading | Loading state; copy [CONFIRM: copy] | Guest has opened the status link and the request for GET /status/{order_ref} is in progress | FL-1 |
| ST-2 | Guest status page | Content (status shown) | Order state as text, and eta: the two fields the contract gives, nothing else. Labels [CONFIRM: copy] | The response is for a recognised order that is not archived | FL-1, REQ-1, US-1 |
| ST-3 | Guest status page | Archived | Archived message; copy [CONFIRM: copy]. Whether state or eta appear: [CONFIRM: response fields] | The order is older than the archive window, [CONFIRM: archive window] | FL-1, EC-1, US-3 |
| ST-4 | Guest status page | Error: link not recognised | Link-not-recognised message; copy [CONFIRM: copy] | The order_ref in the link matches no order | FL-1 |
| ST-5 | Guest status page | Empty | [CONFIRM: empty state]. The brief names no empty state | [CONFIRM: empty state] | FL-1 |
| ST-6 | Guest status page | Error: service failure | [CONFIRM: error state]. The brief names no failure state; copy [CONFIRM: copy] | [CONFIRM: error state] | FL-1 |

## Interaction rules
| Element | Rule | Source |
|---|---|---|
| Status link in the guest email | Opens the status page at GET /status/{order_ref}. It is the only entry point this phase | Brief (one entry point); design route; MS-2 |
| The page, all states (ST-1 to ST-6) | No login prompt in any state | Brief; REQ-2 |
| The page content | Shows the order state and eta only. No other field and no personal data | Brief; design response fields {state, eta}; REQ-2; US-2 |
| Order state | Shown as text; never by colour or icon alone | Brief; A11Y-1 |
| Eta | Shown as the response gives it; display format [CONFIRM: eta format] | Design response fields; [CONFIRM: eta format] |
| Links and controls on the page | Reachable and usable by keyboard | Brief; A11Y-2 |
| End of page load (ST-2) | A screen reader announces the order state | Brief; A11Y-3 |
| Feature flag order_status_self_serve (default off) | Behaviour of the link and the page while the flag is off: [CONFIRM: flag behaviour] | PRD flag |

## Accessibility requirements
> Standard and level: [CONFIRM: accessibility standard]. Meridian has not stated a standard or level.

| ID | Requirement | Applies to | Source | Verification |
|---|---|---|---|---|
| A11Y-1 | The order state is given as text, never by colour or icon alone | ST-2 | Brief | manual: open ST-2 with colour and icons removed (greyscale, images off); the state text remains and is readable |
| A11Y-2 | Every link and control on the page is reachable and usable by keyboard | ST-2, ST-3, ST-4, ST-5, ST-6 | Brief | manual: tab through each state with the keyboard only; each link and control receives focus and activates |
| A11Y-3 | A screen reader announces the order state when the page finishes loading | ST-2 | Brief | manual: [CONFIRM: screen reader and browser]: load ST-2 with a screen reader running; the state text is announced when loading finishes |

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | What is the archive window? The PRD (EC-1) says it is not confirmed, and ST-3 cannot be finished without it. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | Copy for the loading state, the status labels, the archived message and the link-not-recognised message is not written. Which copy will Meridian supply? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | Which accessibility standard and level does Meridian hold this page to? None is stated. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | Does an empty state exist for this page? The brief names none (ST-5). | [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | What does a guest see when the service fails, and what is its copy? The brief names no failure state (ST-6). | [CONFIRM: owner] | [CONFIRM: date] |
| Q-6 | What do the link and the page do while order_status_self_serve is off (default off)? The PRD and the brief are silent. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-7 | Which values can state take, and in what format is eta shown? The design gives the fields {state, eta} only. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-8 | The survey shows phish concern: open end "looks like a phish" x3; SQ-2 trust ratings 1: 9, 2: 14, of 137 responses. Does this phase need trust copy on the page, or is it out of scope? This is a requirement gap for the PMT. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-9 | Anyone holding a valid order_ref sees state and eta without logging in. The order_ref format and how easy it is to guess are not in the input. Does this route need a security review? | [CONFIRM: owner] | [CONFIRM: date] |

## Handoff
To: sde/technical-design-and-breakdown and uxd/plan-usability-test · Carries: FL-1 · ST-1 to ST-6 · A11Y-1 to A11Y-3 · Open: [CONFIRM: accessibility standard], [CONFIRM: archive window], [CONFIRM: copy], [CONFIRM: response fields], [CONFIRM: eta format], [CONFIRM: flag behaviour], [CONFIRM: empty state], [CONFIRM: error state], [CONFIRM: screen reader and browser], [CONFIRM: owner], [CONFIRM: date]

## Import target
Confluence — the design spec page for this initiative.
