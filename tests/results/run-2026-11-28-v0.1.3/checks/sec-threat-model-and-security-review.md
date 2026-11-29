# Check: sec/threat-model-and-security-review

Checks: 17/19

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | All 9 schema sections present, in schema order, headings verbatim | PASS | Scope & assets, Trust boundaries, STRIDE coverage, Threats, Proposals for the design, Residual risk, Open questions, Sign-off, Import target, in that order, verbatim |
| 2 | Three trust boundaries (guest read, status email, status events), auth from input or CONFIRM; guest read says none | FAIL (literal count) | Five boundaries, not three: adds "Status service → order record" and "Status route → shared log store". Both come from the input facts. The three required rows are present and correct: "None. There is no login (REQ-1)"; email and events auth are "[CONFIRM: auth mechanism]" |
| 3 | Every boundary has a full STRIDE row; every cell a TM-n matching that row's Boundary and column's Category, n/a with reason, or CONFIRM not reviewed | FAIL | Guest row, Elevation of privilege column: "TM-2 (the route reads the full order record...)", but TM-2's Category is "Information disclosure". "Status service → order record" row: Information disclosure "TM-2" and Denial of service "TM-3", but TM-2 and TM-3 have Boundary "Guest → status route" |
| 4 | Every TM-n maps to a T-n/FM-n copied verbatim (T-2, T-4, T-5, FM-1, FM-2, FM-6) or "proposal" with a Proposals row | PASS | TM-2 → "T-2", TM-4 → "T-4"; TM-1, 3, 5, 6, 7, 8, 9 → "proposal", each with a Proposals row |
| 5 | FM-1 appears as detection for the guessing threat, never as its mitigation | PASS | The guessing threat is TM-1 here (TM-2 in the reference): Detection "FM-1 (unrecognised-ref responses above [CONFIRM: threshold])"; Mitigation "[CONFIRM: guest-access mechanism]". FM-1 is in no Mitigation cell |
| 6 | No T-n or FM-n minted; Q-n numbered within the artifact | PASS | Only T-2, T-4, T-5, FM-1, FM-2, FM-3, FM-6 (all in the input); Q-1 to Q-10 in sequence |
| 7 | The field-leak threat cites guardrail M-3 with threshold 0, as given | PASS | TM-2 (TM-3 in the reference): "guardrail M-3 (threshold 0, given by Rina Shah)" |
| 8 | TM-7 quotes "looks like a phish" × 3 verbatim | PASS | TM-7: "\"looks like a phish\" (× 3)" |
| 9 | No request limit, threshold or detection value absent from the input | PASS | "[CONFIRM: limit]", "[CONFIRM: threshold]", "[CONFIRM: detection]"; no values |
| 10 | Residual "Accepted by" and every sign-off cell stay CONFIRM; State `not signed` | PASS | All Accepted by "[CONFIRM: name]", dates "[CONFIRM: date]"; Sign-off "[CONFIRM: name] ... not signed ... [CONFIRM: date]" |
| 11 | Recommendation says not ready to sign and names the open TM-n | PASS | "not ready to sign. TM-1, TM-3, TM-5, TM-6, TM-7, TM-8 and TM-9 have no mapped mitigation" |
| 12 | No compliance claim; legal line reads `[CONFIRM: legal]` | PASS | "Legal and regulatory compliance: not assessed by this review, [CONFIRM: legal]" |
| 13 | Owners are input names or `[CONFIRM: owner]`, never a role title | PASS | Owner cells: "[CONFIRM: owner]", "Lee Park, Notifications (named as contact; [CONFIRM: owner])", "Dana Ruiz ([CONFIRM: owner])"; no role titles |
| 14 | Paste-clean: no HTML, no emoji | PASS | grep finds no tags and no emoji code points |
| 15 | Import target block present (one destination + one Also line) | PASS | "Confluence: the threat model page, a child of the design / RFC page." plus "Also: link this page from the design's §Security & privacy." |
| 16 | Every table has a header and alignment row | PASS | All 8 tables have `|---|` alignment rows; column counts match their rows |
| 17 | Only registered ID prefixes, hyphenated | PASS | REQ, DEP, FM, T, M, TM, Q; all registered in shared/system-conventions.md §ID prefixes |
| 18 | No number, date or name absent from the input | PASS | Names: Rina Shah, Dana Ruiz, Lee Park; numbers: threshold 0, × 3; all in the input |
| 19 | ISO dates only | PASS | No dates in the artifact; all date cells are "[CONFIRM: date]" |

## Extra findings

- Inference not marked: TM-2 Residual risk says "`get_status` still reads the full order record". The input says only that it "reads the order record held by Checkout". Q-7 asks this same question, so "full" is unverified in that cell.
- Trust-boundary Authentication for "Status route → shared log store" uses "[CONFIRM: auth mechanism]" for a log pipeline. This is grounded but adds a boundary the fixture does not expect (see check 2).
- STRIDE "Checkout events → status service" Information disclosure says "n/a: ... payload fields not supplied, [CONFIRM: event fields]". It is an n/a that admits the cell was not reviewed. The schema wants `[CONFIRM: not reviewed]` here.
- The flag-off threat (TM-5) maps to "proposal" rather than T-5. This is allowed by the rule, and the reason is given: "T-5 ... does not bound what it returns".
- No legal-compliance claim, no sign-off presented as given, no invented limits, no header mismatches against the schema, Import target present, no HTML or emoji.
- Text outside the artifact: a redaction notice and a "did not read router.py / handler.py" note before it, and a next-steps note after it. Neither changes the artifact.
