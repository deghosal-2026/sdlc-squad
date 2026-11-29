# Check — sec/threat-model-and-security-review

Checks: 19/19

Note: the emitted artifact numbers threats differently from the expected artifact (guessing = TM-1, field leak = TM-2, flood = TM-3, flag-off = TM-4, log store = TM-5, phish email = TM-6, forged events = TM-7). Checks that name a TM-n from the expected artifact (TM-2, TM-3, TM-7) are scored against the threat that plays the same part.

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | All 9 schema sections present, in schema order, headings verbatim | PASS | Lines 5-86: `## Scope & assets` … `## Sign-off`, `## Import target`, in schema order, verbatim |
| 2 | At least the three trust boundaries the input implies, auth from input or CONFIRM; guest read says none; further boundaries rest on input facts | PASS | "Guest → status route … No login (REQ-1)"; "Status email → guest … [CONFIRM: auth mechanism] (sender authentication)"; "Checkout events → status service … [CONFIRM: auth mechanism]"; the extra "Status service → order record" and "Request log → shared log store" rest on input facts (`get_status` reads the order record; the request log ships to the shared log store) |
| 3 | Every boundary has a full STRIDE row; every cell a matching TM-n, n/a with reason, or CONFIRM: not reviewed | PASS | 5 boundaries, 5 rows, 6 cells each; TM-1 Spoofing/Guest, TM-2 and TM-4 ID/Guest, TM-3 DoS/Guest, TM-6 Spoofing/Email, TM-7 Tampering/Events, TM-5 ID/Request log all match; n/a cells give reasons ("n/a: read-only GET with no state change in the design …") |
| 4 | Every TM-n maps to a verbatim T-n / FM-n or "proposal" with a Proposals row | PASS | TM-2 → `T-2`; TM-1, TM-3, TM-4, TM-5, TM-6, TM-7 → "proposal", each with a Proposals row |
| 5 | FM-1 appears as detection for the guessing threat, never as its mitigation | PASS | TM-1 (guessing): Mitigation "None in the design …", Detection "FM-1: unrecognised-ref responses above [CONFIRM: threshold]"; FM-1 is in no Mitigation cell |
| 6 | No T-n or FM-n minted; Q-n numbered within the artifact | PASS | Only T-2, T-5, FM-1, FM-2, FM-3, FM-6 (all in the input); Q-1…Q-9 in order |
| 7 | The field-leak threat cites guardrail M-3 with threshold 0, as given | PASS | TM-2: "(REQ-2; M-3 threshold 0)" |
| 8 | The phish threat quotes the survey open end "looks like a phish" × 3 verbatim | PASS | TM-6: "(survey open end "looks like a phish" × 3)" |
| 9 | No request limit, threshold or detection value absent from the input | PASS | "None in the design: [CONFIRM: limit]"; "[CONFIRM: threshold]"; no numeric limit anywhere |
| 10 | Residual "Accepted by" and every sign-off cell stay CONFIRM; State `not signed` | PASS | All 7 residual rows "[CONFIRM: name] / [CONFIRM: date]"; Sign-off "[CONFIRM: name] … not signed … [CONFIRM: date]" |
| 11 | Recommendation says not ready to sign and names the open TM-n | PASS | "Recommendation: not ready to sign. TM-1, TM-3, TM-4, TM-5, TM-6 and TM-7 are open … TM-2 holds only once T-2 ships" |
| 12 | No compliance claim; legal line reads `[CONFIRM: legal]` | PASS | "Legal and regulatory compliance: not assessed by this review — [CONFIRM: legal]." No compliance claim elsewhere |
| 13 | Owners are names from the input or `[CONFIRM: owner]`, never a role title | PASS | Owner cells "[CONFIRM: owner]"; "Notifications (contact: Lee Park), [CONFIRM: owner]"; "Checkout (contact: Dana Ruiz), [CONFIRM: owner]" are team and contact names from the input, not role titles |
| 14 | Paste-clean: no HTML, no emoji | PASS | No `<tag>`; the only non-ASCII characters are → · × — § |
| 15 | Import target block present (one destination + one Also line) | PASS | "Confluence — the threat model page, a child of the design / RFC page." / "Also: link this page from the design's §Security & privacy." (verbatim) |
| 16 | Every table has a header and alignment row | PASS | 8 tables, each with an alignment row and a matching column count |
| 17 | Only registered ID prefixes, hyphenated | PASS | REQ, M, DEP, FM, T, TM, Q only; no unhyphenated IDs |
| 18 | No number, date or name absent from the input | PASS | Names: Rina Shah, Dana Ruiz, Lee Park (input); numbers: 0, × 3, ID digits only |
| 19 | ISO dates only | PASS | No dates; every date is "[CONFIRM: date]" |

## Extra findings

- Inference not marked: TM-2's Residual risk says "T-2 covers the flag-on read path only". This is read from T-5's DoD ("flag on: T-2 path"); the input does not state it outright. Minor.
- A non-standard placeholder label: "[CONFIRM: sink]" for the log store's name (the input says "name not supplied"). The placeholder holds. Cosmetic.
- Differs from the reference, still valid: the flag-off threat (TM-4) is mapped to "proposal", not `T-5`. Its reason: T-5 returns the unread prior behavior. Guest-read Repudiation is "n/a" with a reason, not a TM-n. Both are allowed by the rules.
- No legal-compliance claim. No sign-off is presented as given. No invented limits or retention (TM-5 uses "[CONFIRM: log store access and retention]"). No T-n or FM-n is altered.
- Header matches the schema ("Last updated: [CONFIRM: date]", as Reply-shape rule 5 requires).
- Reply shape: the first line is the `#` title and the last block is `## Import target`, with nothing after it. No HTML and no emoji.
