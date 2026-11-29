# Check — uxd/design-flows-and-specs (emitted: f3/out/uxd-design-flows-and-specs.md)

Checks: 14/18

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | All schema sections present, in schema order | PASS | Header line, `## Flows`, `## Screen & state inventory`, `## Interaction rules`, `## Accessibility requirements`, `## Open questions`, `## Import target`, in that order (lines 5-65) |
| 2 | Header: Owner Priya Nair, Last updated 2026-12-02, Serves REQ-1, REQ-2, US-1, US-2, US-3 | PASS | "Owner: Priya Nair · Last updated: 2026-12-02 · Serves: REQ-1, REQ-2, US-1, US-2, US-3" |
| 3 | FL-1, FL-2 start at a user trigger, every step a user action, each ends at ST-n; system-only steps in System flow | PASS | FL-1 "opens the status link ... 1. Selects the status link ... 2. Waits while the page loads" → "ST-2"; FL-2 → "ST-3"; "**System flow.** Checkout emits order-status events (MS-1)..." |
| 4 | Every flow's Serves names REQ-n / US-n / EC-n from the input; none minted | FAIL | FL-3 Serves is "[CONFIRM: source — ... the PRD has no REQ-n or EC-n for it; see Q-2]" — names none (nothing minted; schema permits `[CONFIRM: source]`, but the check's rule does not hold for FL-3) |
| 5 | Inventory carries ST-1 loading, ST-2 content, ST-4 error, ST-3 EC-1, and empty as a `none —` row with reason | PASS | ST-1 "Loading", ST-2 "Content: status shown", ST-3 "Edge case: archived (EC-1)", ST-4 "Error: link not recognised", ST-5 "Empty" "none — the contract returns `state` and `eta` for a recognised order..." |
| 6 | ST-2 shows only state and eta | PASS | "The order's `state` and `eta`, both as text, and nothing else" |
| 7 | Archive/error/loading copy `[CONFIRM]`; archive window is `[CONFIRM: archive cutoff]`; no copy written | FAIL | Copy all CONFIRM ("[CONFIRM: copy — not written yet]", "[CONFIRM: copy]"), but archive window is "[CONFIRM: archive window — not confirmed in the PRD]", not `[CONFIRM: archive cutoff]` (tag mismatch only; substance holds) |
| 8 | Every interaction rule names its source; no-login and no-PD rules cite REQ-1 and REQ-2 | PASS | No-login: "UXD brief (...); REQ-1"; no-PD: "REQ-2; US-2; design contract ..."; all 7 rows have a Source cell |
| 9 | A11y header line `[CONFIRM: accessibility standard]`; no level asserted | PASS | "> Standard and level: [CONFIRM: accessibility standard] (Meridian has not stated a standard or level)" |
| 10 | A11Y-1..A11Y-3 match the brief, each with applies-to and verification type | PASS | A11Y-1 "given as text, never by colour or icon alone" / ST-2, ST-3, ST-4 / "manual: ..."; A11Y-2 keyboard / "manual: ..."; A11Y-3 screen reader / "manual: ..." |
| 11 | Q-4 cites "looks like a phish" × 3 and 23 of 137 (9 + 14); no other number | FAIL | Q-4 is "What does a guest see ... while `order_status_self_serve` is off?". The trust question is Q-1 and cites "1: 9 and 2: 14 of 137 responses" but not "23 of 137"; the 23 appears only in the Interaction rules row ("9 + 14 = 23 of 137 responses") |
| 12 | Every Open question has owner and needed-by as `[CONFIRM]` | FAIL | Needed-by all "[CONFIRM: date]", but owners named: Q-2 "Rina Shah", Q-3 "Rina Shah (archive window)", Q-6 "Priya Nair", Q-7 "Priya Nair" |
| 13 | Import target block present | PASS | "## Import target / Confluence — the design spec page for this initiative." |
| 14 | Every table has a header and alignment row | PASS | All 5 tables have `|---|` rows (lines 10, 20, 31, 45, 53) |
| 15 | Only registered ID prefixes, hyphenated | PASS | FL, ST, A11Y, Q, REQ, US, EC, MS, SQ all registered in shared/system-conventions.md §ID prefixes; extra IDs beyond the listed set: FL-3, ST-5, ST-6, Q-6..Q-8 |
| 16 | No number, date or name absent from the input | PASS | Numbers 3, 9, 14, 137 from input; 23 is arithmetic on them; names Priya Nair, Rina Shah from input; only date 2026-12-02 |
| 17 | ISO dates only | PASS | "2026-12-02" only |
| 18 | Paste-clean: no HTML, no emoji | PASS | grep for HTML tags and emoji ranges: none |

## Extra findings

- Not one clean artifact: a chat preamble (line 1) precedes the title, and a "What I checked before handing this over" block follows the Import target (lines 67-78). The artifact does not end with its Import-target block.
- FL-3 minted for a flow with no REQ/US/EC source (unknown order_ref). Fixture keeps this as a branch of FL-1. Raised as a PRD proposal in Q-2, which the schema allows.
- ST-6 "Error: request fails (not an unknown order_ref)" added to the inventory. The brief does not name it ("It is not in the brief"). Skill step 1 says an unnamed item is out of scope or an Open question. It is marked `[CONFIRM]` and is also Q-6, so it is in both places.
- ST-5 gives an ID to a state that "cannot occur". The fixture uses "—" for the ID.
- Minor design invention in ST-1: "A loading indicator with a text equivalent". The input does not specify an indicator.
- Inferred owner role: Q-1 says "(PMT: Rina Shah, if it becomes a requirement)". This input names Rina Shah only as PRD author, not as PMT. Owners for Q-2, Q-3, Q-6 and Q-7 are also inferred rather than given.
- "[CONFIRM: SQ-2 scale direction]" is added, and the 23-of-137 arithmetic sits in Interaction rules, not in the trust Open question.
- No accessibility standard asserted, no thresholds, table headers match the skeleton/schema exactly, Import target present, no HTML or emoji.
