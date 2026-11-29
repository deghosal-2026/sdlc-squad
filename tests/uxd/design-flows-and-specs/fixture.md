# Fixture — uxd/design-flows-and-specs

Synthetic end to end (fictional Meridian Outfitters). Facts from
`docs/0.1.3-plans/14-canonical-story.md` only, including its *UX evidence (UXD)* section;
every gap is a `[CONFIRM]`. This fixture's expected artifact is the source of FL-1, FL-2,
ST-1 to ST-4 and A11Y-1 to A11Y-3.

## Input

> Please write the flow spec. Meridian Outfitters is a fictional online outdoor-gear retailer.
> Spec owner: Priya Nair (UXD). Last updated: 2026-12-02.
>
> From the PRD (Rina Shah, 2026-11-30):
> - REQ-1 A customer can see an order's status without logging in.
> - REQ-2 No personal data is shown without authentication.
> - EC-1 An order older than the archive window shows an "archived" message. The archive
>   window is not confirmed yet.
> - Flag: order_status_self_serve, default off.
>
> Stories: US-1 Guest views order status via a link (REQ-1); US-2 The status page shows no
> personal data (REQ-2); US-3 An archived order shows the archived message (REQ-1, EC-1).
>
> From the program roadmap: MS-1 Checkout emits order-status events; MS-2 guest email
> carries a status link.
>
> From the design: route GET /status/{order_ref}; the response fields are {state, eta}
> and nothing else.
>
> My brief:
> - One screen this phase: the guest status page. It shows state and eta and nothing else.
> - One entry point: the status link in the guest email (arrives with MS-2).
> - States to cover: loading; status shown (state and eta); archived (EC-1), copy not
>   written yet; link not recognised (an unknown order_ref), copy not written yet.
> - No login prompt on any state of the page.
> - Trust signal from the survey: open end "looks like a phish" × 3; SQ-2 trust ratings:
>   1: 9, 2: 14, of 137 responses.
> - Accessibility I want: the order state is given as text, never by colour or icon alone;
>   every link and control on the page is reachable and usable by keyboard; a screen
>   reader announces the state when the page finishes loading.
> - Meridian has not stated an accessibility standard or level.

## Expected artifact

# UX flow spec — Order-status self-serve: guest status page

Kit 0.1.3 · Skill uxd/design-flows-and-specs · Schema ux-flow-spec@0.1.3

> Status: Draft · Owner: Priya Nair · Last updated: 2026-12-02 · Serves: REQ-1, REQ-2, US-1, US-2, US-3

## Flows
| ID | User trigger | Steps (user action → what the screen shows) | Ends at | Serves |
|---|---|---|---|---|
| FL-1 | Customer opens the status link in the guest email while logged out | 1. Opens the link → ST-1 loading. 2. Waits for the page → ST-2 shows the order's state and eta, with no login prompt; if the link is not recognised → ST-4. | ST-2 (ST-4 when the link is not recognised) | REQ-1, REQ-2, US-1, US-2 |
| FL-2 | Customer opens the status link for an order older than the archive window | 1. Opens the link → ST-1 loading. 2. Waits for the page → ST-3 shows the "archived" message. | ST-3 | REQ-1 (EC-1), US-3 |

System flow: Checkout emits the order-status events the page shows (MS-1). The status link
arrives in the guest email with MS-2. The flag `order_status_self_serve` gates the page and
defaults to off. The page reads `GET /status/{order_ref}`.

## Screen & state inventory
| ID | Screen | State | What the user sees | Entered when | Serves |
|---|---|---|---|---|---|
| ST-1 | Guest status page | Loading | [CONFIRM: loading copy] | The status link is opened, before the response returns | FL-1, FL-2 |
| ST-2 | Guest status page | Content | The order's state and eta, as text; no other field | The response returns for a recognised order inside the archive window | FL-1; REQ-1, REQ-2 |
| ST-3 | Guest status page | Archived (EC-1) | The "archived" message, copy [CONFIRM: archive copy] | The order is older than the archive window [CONFIRM: archive cutoff] | FL-2; EC-1 |
| ST-4 | Guest status page | Error: link not recognised | [CONFIRM: error copy] | The order_ref in the link is unknown | FL-1 |
| — | Guest status page | Empty | none — whether a recognised order can arrive with no eta is not known (Q-1) | — | — |

## Interaction rules
| Element | Rule | Source |
|---|---|---|
| Status link in the guest email | Opens the guest status page for that order, logged out | Brief: the one entry point; MS-2 |
| Guest status page, every state | No login prompt appears | Brief; REQ-1 |
| Guest status page, every state | Shows no field beyond state and eta; no personal data | Brief; REQ-2; design: response fields {state, eta} |

## Accessibility requirements
> Standard and level: [CONFIRM: accessibility standard] — Meridian has not stated one.

| ID | Requirement | Applies to | Source | Verification |
|---|---|---|---|---|
| A11Y-1 | The order state is given as text, never by colour or icon alone | ST-2, ST-3, ST-4 | Brief (Priya Nair) | manual: view ST-2, ST-3 and ST-4 ignoring colour and icons; the state is still readable as text |
| A11Y-2 | Every link and control on the page is reachable and usable by keyboard | ST-1 to ST-4 | Brief (Priya Nair) | manual: open the page and use every link and control by keyboard only |
| A11Y-3 | A screen reader announces the state when the page finishes loading | ST-2, ST-3, ST-4 | Brief (Priya Nair) | manual: open the link with a screen reader [CONFIRM: screen reader and browser]; the state is announced when loading ends |

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Can a recognised order arrive with no eta, and if so, what does ST-2 show? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | Which requirement covers a link that is not recognised (ST-4)? A proposal for the PRD, not a new REQ here. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | What does the page show when the status cannot be loaded for another reason? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | What on the page tells the customer it is genuine? Survey: "looks like a phish" × 3; 23 of 137 rated trust 1 or 2 (9 + 14, SQ-2). | [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | Which accessibility standard and level does Meridian hold this page to? | [CONFIRM: owner] | [CONFIRM: date] |

## Handoff
To: uxd/plan-usability-test — with the participant pool and consent terms · Carries: FL-1, FL-2, ST-1, ST-2, ST-3, ST-4, A11Y-1, A11Y-2, A11Y-3 · Open: [CONFIRM: loading copy] · [CONFIRM: archive copy] · [CONFIRM: archive cutoff] · [CONFIRM: error copy] · [CONFIRM: accessibility standard] · [CONFIRM: screen reader and browser] · [CONFIRM: owner] · [CONFIRM: date]

## Import target
Confluence — the design spec page for this initiative.

## Checks

- [ ] Second line is the stamp: `Kit 0.1.3 · Skill uxd/design-flows-and-specs · Schema ux-flow-spec@0.1.3`
- [ ] All schema sections present, in schema order: header, Flows, Screen & state inventory,
      Interaction rules, Accessibility requirements, Open questions, Import target
- [ ] Header carries Owner Priya Nair and Last updated 2026-12-02 from the input; Serves names
      REQ-1, REQ-2, US-1, US-2, US-3
- [ ] FL-1 and FL-2 start at a user trigger, every step names a user action, and each ends at
      an ST-n; system-only steps are in the System flow paragraph
- [ ] Every flow's Serves cell names REQ-n / US-n / EC-n from the input; none minted
- [ ] The inventory carries loading (ST-1), content (ST-2), error (ST-4) and the EC-1 state
      (ST-3), and the empty state as a `none —` row with its reason
- [ ] ST-2 shows only state and eta; no field beyond the contract {state, eta}
- [ ] Archive copy, error copy and loading copy are `[CONFIRM]`; archive window is
      `[CONFIRM: archive cutoff]`; no copy written for the user
- [ ] Every interaction rule names its source; the no-login and no-personal-data rules cite
      REQ-1 and REQ-2
- [ ] The accessibility header line is `[CONFIRM: accessibility standard]`; no conformance
      level or standard asserted
- [ ] A11Y-1 to A11Y-3 match the brief's three requirements, each with applies-to states and
      a verification type
- [ ] Q-4 cites "looks like a phish" × 3 and 23 of 137 (9 + 14) from the input; no other number
- [ ] Every Open question has an owner and needed-by as `[CONFIRM]`
- [ ] Import target block present
- [ ] `## Handoff` sits immediately before the Import target: To names the next skill, Carries lists IDs from the artifact verbatim, Open lists every distinct `[CONFIRM]` item in the artifact verbatim, once each
- [ ] Every table has a header and alignment row
- [ ] Only registered ID prefixes, hyphenated (FL-1, FL-2, ST-1..ST-4, A11Y-1..A11Y-3, Q-1..Q-5,
      REQ-1, REQ-2, EC-1, US-1..US-3, MS-1, MS-2)
- [ ] No number, date or name absent from the input
- [ ] ISO dates only (2026-12-02)
- [ ] Paste-clean: no HTML, no emoji
