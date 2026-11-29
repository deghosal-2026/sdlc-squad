# UX flow spec — Order-status self-serve: guest status page

> Status: Draft · Owner: Priya Nair · Last updated: 2026-12-02 · Serves: REQ-1, REQ-2, US-1, US-2, US-3

## Flows
| ID | User trigger | Steps (user action → what the screen shows) | Ends at | Serves |
|---|---|---|---|---|
| FL-1 | The guest selects the status link in their guest email (the link arrives with MS-2) | 1. Selects the status link → the guest status page opens in the loading state (ST-1), with no login prompt. 2. Waits for the page to finish loading → the page shows the order's state and eta as text (ST-2). Branch: the order is older than the archive window → the page shows the archived message (ST-5). Branch: the link's order_ref is not recognised → the page shows the link-not-recognised message (ST-4). | ST-2 (branches: ST-5, ST-4) | REQ-1, REQ-2, US-1, US-2, US-3, EC-1 |

**System flow.** The status link opens route `GET /status/{order_ref}` (from the design); the response fields are `{state, eta}` and nothing else. Order-status events come from Checkout (MS-1). The feature sits behind flag `order_status_self_serve`, default off (from the PRD); what the link opens while the flag is off is Q-6.

## Screen & state inventory
| ID | Screen | State | What the user sees | Entered when | Serves |
|---|---|---|---|---|---|
| ST-1 | Guest status page | Loading | A loading indication; no login prompt; no order fields yet. Copy: [CONFIRM: copy] | The guest has selected the status link and the status response has not yet returned | FL-1 |
| ST-2 | Guest status page | Content — status shown | The order's state and eta, as text, and nothing else. Copy and formats: [CONFIRM: copy] | The response returns `{state, eta}` for a recognised order inside the archive window | FL-1 |
| ST-3 | Guest status page | Empty | none — [CONFIRM: reason; the inputs do not say whether a recognised order can return without a state or eta, see Q-3] | — | FL-1 |
| ST-4 | Guest status page | Error — link not recognised | A message that the link is not recognised; no login prompt; no order fields. Copy: [CONFIRM: copy] (not written yet, per brief) | The link's order_ref is unknown | FL-1 |
| ST-5 | Guest status page | Edge case — archived (EC-1) | The archived message; no login prompt; no order fields beyond what Q-11 settles. Copy: [CONFIRM: copy] (not written yet, per brief) | The order is older than the archive window ([CONFIRM: archive window], see Q-2) | FL-1 |

## Interaction rules
| Element | Rule | Source |
|---|---|---|
| Status link in the guest email | Opens the guest status page for that order_ref, with no login step | REQ-1, US-1; brief (one entry point); design (route `GET /status/{order_ref}`) |
| Guest status page, every state | No login prompt appears | Brief ("No login prompt on any state of the page") |
| Guest status page, every state | No personal data appears | REQ-2, US-2 |
| Guest status page, every state | Shows state and eta and nothing else; no field beyond the response contract `{state, eta}` | Brief; design (response fields) |
| Order state display | The state is given as text, never by colour or icon alone | Brief (accessibility) |
| Links and controls on the page | Every link and control is reachable and usable by keyboard; which links and controls exist is Q-8 | Brief (accessibility) |

## Accessibility requirements
> Standard and level: [CONFIRM: accessibility standard] (Meridian has not stated an accessibility standard or level)

| ID | Requirement | Applies to | Source | Verification |
|---|---|---|---|---|
| A11Y-1 | The order state is given as text, never by colour or icon alone | ST-2, ST-5 | Brief | manual: view ST-2 and ST-5 with colour and icons ignored (greyscale or icons hidden); confirm the state is still readable as text |
| A11Y-2 | Every link and control on the page is reachable and usable by keyboard | FL-1; ST-1, ST-2, ST-4, ST-5 | Brief | manual: from the address bar, move through the page with the keyboard only; confirm each link and control receives focus and can be activated |
| A11Y-3 | A screen reader announces the order state when the page finishes loading | ST-2 (ST-4, ST-5: see Q-9) | Brief | manual: open the status link with a screen reader running ([CONFIRM: screen reader and browser]); confirm the state is announced when loading ends without the user moving focus |

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Copy is not supplied for the loading (ST-1), status shown (ST-2), link not recognised (ST-4) and archived (ST-5) states; the brief says archived and link-not-recognised copy is not written yet. Who writes it? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | The archive window for EC-1 is not confirmed yet (PRD). What is it, so ST-5's entry condition can be stated? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | Can a recognised order return without a state or an eta (for example eta not yet known)? If yes, an empty state is needed; if no, confirm ST-3 as none and give the reason. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | The brief names only the link-not-recognised error. What does the page show when the status request fails for another reason (for example the service does not respond)? Proposal: add an error state; this needs a decision before it becomes an ST-n. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | The link-not-recognised state (ST-4) serves no REQ-n or EC-n in the PRD. Proposal for the PMT: add an edge case for an unknown order_ref. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-6 | Flag `order_status_self_serve` is default off. What does the status link open while the flag is off, and can the link appear in the guest email before the flag is on? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-7 | Trust signal from the survey: open end "looks like a phish" × 3; SQ-2 trust ratings 1: 9 and 2: 14, of 137 responses (9 + 14 = 23 of 137 at ratings 1 and 2; [CONFIRM: SQ-2 scale meaning]). No REQ-n covers how the email link or page shows it is genuine. Proposal for the PMT: decide whether a requirement is needed; the spec adds nothing until one exists. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-8 | The brief names no links or controls on the page beyond its content. Which links and controls does the page carry, so A11Y-2 can be checked against a list? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-9 | Should the screen reader also announce the link-not-recognised (ST-4) and archived (ST-5) messages when the page finishes loading, or only the order state (ST-2)? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-10 | Meridian has not stated an accessibility standard or level. Which, if any, does this page answer to? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-11 | What values can `state` take, what format does `eta` use, and does the archived state (ST-5) show any field from `{state, eta}`? | [CONFIRM: owner] | [CONFIRM: date] |

## Import target
Confluence — the design spec page for this initiative.
