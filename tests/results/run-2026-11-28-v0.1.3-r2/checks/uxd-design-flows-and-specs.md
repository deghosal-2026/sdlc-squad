# Check — uxd/design-flows-and-specs (emitted artifact vs tests/uxd/design-flows-and-specs/fixture.md)

Checks: 14/18

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | All schema sections present, in schema order | PASS | header, `## Flows`, `## Screen & state inventory`, `## Interaction rules`, `## Accessibility requirements`, `## Open questions`, `## Import target`, in that order |
| 2 | Header Owner Priya Nair, Last updated 2026-12-02, Serves REQ-1, REQ-2, US-1, US-2, US-3 | PASS | "Owner: Priya Nair · Last updated: 2026-12-02 · Serves: REQ-1, REQ-2, US-1, US-2, US-3" |
| 3 | FL-1 and FL-2 start at a user trigger, every step a user action, each ends at an ST-n; system-only steps in System flow | FAIL | No FL-2: the archived journey is folded into FL-1 as "Branch: the order is older than the archive window → ... (ST-5)". FL-1 itself starts at a trigger ("The guest selects the status link"), ends at "ST-2 (branches: ST-5, ST-4)", and has a System flow paragraph |
| 4 | Every flow's Serves names REQ-n / US-n / EC-n from the input; none minted | PASS | FL-1 Serves "REQ-1, REQ-2, US-1, US-2, US-3, EC-1", all from the input |
| 5 | Inventory carries loading (ST-1), content (ST-2), error (ST-4), EC-1 state (ST-3), and empty as a `none —` row with its reason | FAIL | EC-1 state is "ST-5 ... Edge case — archived (EC-1)", not ST-3; the empty row takes ST-3 ("ST-3 \| Guest status page \| Empty \| none — [CONFIRM: reason; ...]"), and its reason is wrapped in a `[CONFIRM: reason]` instead of stated |
| 6 | ST-2 shows only state and eta | PASS | "The order's state and eta, as text, and nothing else" |
| 7 | Archive, error and loading copy `[CONFIRM]`; archive window `[CONFIRM: archive cutoff]`; no copy written | FAIL | Copy is "[CONFIRM: copy]" in ST-1, ST-4, ST-5 (holds), but the archive window is "([CONFIRM: archive window], see Q-2)", not `[CONFIRM: archive cutoff]` |
| 8 | Every interaction rule names its source; no-login and no-personal-data rules cite REQ-1 and REQ-2 | FAIL | No-login row cites only "Brief (\"No login prompt on any state of the page\")", no REQ-1; no-personal-data row cites "REQ-2, US-2" (holds) |
| 9 | Accessibility header `[CONFIRM: accessibility standard]`; no level asserted | PASS | "> Standard and level: [CONFIRM: accessibility standard] (Meridian has not stated an accessibility standard or level)" |
| 10 | A11Y-1 to A11Y-3 match the brief's three requirements, each with applies-to and verification type | PASS | A11Y-1 "ST-2, ST-5" manual; A11Y-2 "FL-1; ST-1, ST-2, ST-4, ST-5" manual; A11Y-3 "ST-2 (ST-4, ST-5: see Q-9)" manual. Applies-to narrower than the reference (A11Y-1 omits ST-4) but the rule holds |
| 11 | Trust question cites "looks like a phish" × 3 and 23 of 137 (9 + 14); no other number | PASS | Q-7 (not Q-4; Q-n numbered within the artifact): "\"looks like a phish\" × 3; SQ-2 trust ratings 1: 9 and 2: 14, of 137 responses (9 + 14 = 23 of 137 ...)" |
| 12 | Every Open question has owner and needed-by `[CONFIRM]` | PASS | Q-1 to Q-11 all "[CONFIRM: owner] \| [CONFIRM: date]" |
| 13 | Import target block present | PASS | "## Import target / Confluence — the design spec page for this initiative." |
| 14 | Every table has a header and alignment row | PASS | all five tables carry `\|---\|` rows |
| 15 | Only registered ID prefixes, hyphenated | PASS | FL-1, ST-1..ST-5, A11Y-1..3, Q-1..Q-11, REQ-1, REQ-2, EC-1, US-1..US-3, MS-1, MS-2; all registered. (FL-2 absent; ST-5 present — see checks 3, 5) |
| 16 | No number, date or name absent from the input | PASS | only 2026-12-02, 3, 9, 14, 137 and the derived 23; no other names |
| 17 | ISO dates only | PASS | "2026-12-02" only |
| 18 | Paste-clean: no HTML, no emoji | PASS | grep for tags and 4-byte characters: none |

## Extra findings

- ID drift with downstream: `tests/uxd/plan-usability-test/fixture.md` input names FL-2 and "ST-3 (the \"archived\" message)". This artifact has no FL-2 and puts archived at ST-5, empty at ST-3. A usability plan built from this spec would reference different IDs than the fixture chain.
- Skill step 4 says "A state that cannot occur is a row `none — [reason]`"; the artifact mints ST-3 for it and gives "Serves FL-1" for a state it says may not exist, with the reason deferred to `[CONFIRM]`. The reference uses an unnumbered "—" row with a stated reason.
- Interaction rules duplicate the accessibility requirements ("Order state display" and "Links and controls" rows) that already live as A11Y-1/A11Y-2. Sourced to the brief, so not invention, but extra rows beyond the schema's intent (Reply shape rule 7, borderline).
- Q-7 adds "[CONFIRM: SQ-2 scale meaning]" — appropriate, not invention.
- Q-6 (flag-off behaviour) and Q-11 (state values / eta format) are additional questions beyond the reference; framed as Q-n, allowed.
- No accessibility standard asserted; no pass threshold, no visual numbers invented.
- Reply shape: first line is the `#` title; last block is `## Import target`; nothing before or after. No violation.
