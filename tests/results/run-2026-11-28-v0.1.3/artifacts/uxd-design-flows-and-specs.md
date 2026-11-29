Your brief answered most of my three clarifying questions (scope, fields, which copy exists). Two gaps were left, and I have drafted with them marked `[CONFIRM]`: the accessibility standard and level, and the copy for the archived and not-recognised states. Before you paste this anywhere, take out any customer personal data. The material here is fictional and has none.

# UX flow spec — Order-status self-serve: guest status page

> Status: Draft · Owner: Priya Nair · Last updated: 2026-12-02 · Serves: REQ-1, REQ-2, US-1, US-2, US-3

## Flows

| ID | User trigger | Steps (user action → what the screen shows) | Ends at | Serves |
|---|---|---|---|---|
| FL-1 | The guest wants to know where their order is and opens the status link in their guest email (the link arrives with MS-2) | 1. Selects the status link in the email → the guest status page opens in the loading state (ST-1). 2. Waits while the page loads → the order state and eta appear as text, with no login prompt and no personal data (ST-2) | ST-2 | REQ-1, REQ-2, US-1, US-2 |
| FL-2 | The guest opens the status link for an order older than the archive window | 1. Selects the status link in the email → the loading state (ST-1). 2. Waits while the page loads → the archived message appears, with no login prompt (ST-3) | ST-3 | REQ-1, EC-1, US-3 |
| FL-3 | The guest opens a status link whose order_ref is not recognised | 1. Selects the status link in the email → the loading state (ST-1). 2. Waits while the page loads → the link-not-recognised message appears, with no login prompt (ST-4) | ST-4 | [CONFIRM: source — this state is in the UXD brief but the PRD has no REQ-n or EC-n for it; see Q-2] |

**System flow.** Checkout emits order-status events (MS-1). The guest email carries the status link (MS-2). When the guest opens the page it calls `GET /status/{order_ref}`. The response contains `{state, eta}` and nothing else (design contract). The feature sits behind the flag `order_status_self_serve`, which is off by default (PRD). What a guest sees while the flag is off is not specified yet (Q-4).

## Screen & state inventory

| ID | Screen | State | What the user sees | Entered when | Serves |
|---|---|---|---|---|---|
| ST-1 | Guest status page | Loading | A loading indicator with a text equivalent: [CONFIRM: copy]. No login prompt | The guest opens the status link and the `GET /status/{order_ref}` request has not returned | FL-1, FL-2, FL-3 |
| ST-2 | Guest status page | Content: status shown | The order's `state` and `eta`, both as text, and nothing else. Field labels: [CONFIRM: copy]. No login prompt, no personal data | The response returns `state` and `eta` for a recognised order_ref | FL-1, REQ-1, REQ-2, US-1, US-2 |
| ST-3 | Guest status page | Edge case: archived (EC-1) | The archived message: [CONFIRM: copy — not written yet]. No login prompt, no personal data | The order is older than the archive window ([CONFIRM: archive window — not confirmed in the PRD]; how the response signals it: [CONFIRM: response fields], see Q-3) | FL-2, EC-1, US-3 |
| ST-4 | Guest status page | Error: link not recognised | The link-not-recognised message: [CONFIRM: copy — not written yet]. No login prompt, no personal data | The order_ref in the link is unknown | FL-3 |
| ST-5 | Guest status page | Empty | none — the contract returns `state` and `eta` for a recognised order, and an unrecognised one goes to ST-4. [CONFIRM: whether `eta` can be absent for a recognised order; see Q-5] | — | — |
| ST-6 | Guest status page | Error: request fails (not an unknown order_ref) | [CONFIRM: copy]. No login prompt, no personal data | [CONFIRM: whether this state is in scope this phase. It is not in the brief; see Q-6] | [CONFIRM: source] |

## Interaction rules

| Element | Rule | Source |
|---|---|---|
| Status link in the guest email | Opens the guest status page directly, with no sign-in step | UXD brief (one entry point); REQ-1; MS-2 |
| Whole page, every state | No login prompt appears on any state (ST-1 to ST-6) | UXD brief ("No login prompt on any state of the page"); REQ-1 |
| Whole page, every state | No personal-data field appears. The page shows only `state` and `eta`, or the message for ST-3, ST-4 or ST-6 | REQ-2; US-2; design contract (`{state, eta}` and nothing else); UXD brief |
| Order state (ST-2) | Shown as text, never by colour or icon alone | UXD brief (accessibility); A11Y-1 |
| Every link and control on the page | Reachable and usable by keyboard. Which links or controls the page has, if any: [CONFIRM: source] | UXD brief (accessibility); A11Y-2 |
| Page load complete (ST-2, ST-3, ST-4) | A screen reader announces the state once the page finishes loading | UXD brief (accessibility); A11Y-3 |
| Trust cue on the page | None is specified. The survey shows a trust concern, and how the page answers it is open (Q-1) | Survey: open end "looks like a phish" × 3; SQ-2 trust ratings 1: 9, 2: 14 (9 + 14 = 23 of 137 responses; [CONFIRM: SQ-2 scale direction]) |

## Accessibility requirements

> Standard and level: [CONFIRM: accessibility standard] (Meridian has not stated a standard or level)

| ID | Requirement | Applies to | Source | Verification |
|---|---|---|---|---|
| A11Y-1 | The order state is given as text, never by colour or icon alone | ST-2, ST-3, ST-4 | UXD brief | manual: open each state with colour and icons hidden or viewed in greyscale; confirm the state can still be read as text |
| A11Y-2 | Every link and control on the page can be reached and used with the keyboard | ST-1, ST-2, ST-3, ST-4, ST-6; FL-1, FL-2, FL-3 | UXD brief | manual: from the address bar, move through the page with Tab and Shift+Tab; confirm every link and control receives focus and works with Enter or Space |
| A11Y-3 | A screen reader announces the state when the page finishes loading | ST-2, ST-3, ST-4 | UXD brief | manual: open the status link with a screen reader running ([CONFIRM: which screen readers and browsers]); confirm the state is announced without the user moving focus |

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Survey evidence: the open end "looks like a phish" came up 3 times, and SQ-2 trust ratings were 1: 9 and 2: 14 of 137 responses. Should the page carry a trust cue? If so, what is it and what does it say? Showing anything beyond `state` and `eta` would need a change to the contract and the PRD | [CONFIRM: owner] (PMT: Rina Shah, if it becomes a requirement) | [CONFIRM: date] |
| Q-2 | "Link not recognised" (unknown order_ref) is in the brief but has no REQ-n or EC-n. Proposal for the PRD: add it as an edge case so that FL-3 and ST-4 have a source | Rina Shah | [CONFIRM: date] |
| Q-3 | What is the archive window, and how does the response tell the page that an order is archived, given that it returns only `{state, eta}`? | Rina Shah (archive window); [CONFIRM: owner] (contract) | [CONFIRM: date] |
| Q-4 | What does a guest see on the status link while `order_status_self_serve` is off? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | Can `eta` be absent or empty for a recognised order? If it can, the page needs an empty state | [CONFIRM: owner] | [CONFIRM: date] |
| Q-6 | Is a failed request (timeout or server error, not an unknown order_ref) in scope this phase, and what copy does it get? | Priya Nair | [CONFIRM: date] |
| Q-7 | What copy do ST-1, the ST-2 field labels, ST-3 and ST-4 use? | Priya Nair | [CONFIRM: date] |
| Q-8 | Which accessibility standard and level does Meridian hold this page to, if any? | [CONFIRM: owner] | [CONFIRM: date] |

## Import target

Confluence — the design spec page for this initiative.

---

What I checked before handing this over:

- Every flow starts at the guest's trigger and ends at an ST-n.
- The screen has loading, content, empty and error rows, plus the archived edge case.
- No field beyond `{state, eta}` appears.
- I wrote no copy.
- I asserted no accessibility level.
- The survey numbers are yours, quoted as given.

I could not verify the SQ-2 scale or the archive window. Both are marked `[CONFIRM]`.
