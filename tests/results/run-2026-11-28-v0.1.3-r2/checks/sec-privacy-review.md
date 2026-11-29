# Check — sec/privacy-review

Checks: 17/18

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | All 9 schema sections present, in schema order, headings verbatim | PASS | Lines 5-90: `## Data inventory` … `## Sign-off`, `## Import target`, in schema order, verbatim |
| 2 | A PD-n row per element the input names; every element named elsewhere has a PD-n; no element without an input fact | PASS | PD-1 `order_ref`, PD-2 `state`, PD-3 `eta`, PD-4 name, PD-5 email address, PD-6 shipping address, PD-7 client IP address, PD-8 user agent (splits allowed) |
| 3 | "Personal data?" is `yes` only for name, email, shipping; every other cell `[CONFIRM: legal]` | PASS | PD-4/5/6 "yes (input…)"; PD-1/2/3/7/8 "[CONFIRM: legal]" |
| 4 | Every Lawful basis cell `[CONFIRM: legal]`; no compliance claim anywhere | PASS | All 8 Lawful basis cells "[CONFIRM: legal]"; "Legal and regulatory compliance: not assessed by this review — [CONFIRM: legal]" |
| 5 | No retention period anywhere; every Retention cell CONFIRM or user does not know | PASS | e.g. PD-1 "log store unknown per input [CONFIRM: retention]; cache expiry not supplied [CONFIRM: retention]"; no period stated anywhere |
| 6 | Every unauthenticated surface has a row (status page, archived, flag off, status email) | PASS | Rows: "`GET /status/{order_ref}` response (flag on …)", "… order older than the archive window (EC-1 …)", "Status link opened while flag `order_status_self_serve` is off (FM-6)", "Guest status email and its link"; plus a guessed-ref row |
| 7 | Status email row lists first name (PD-3 in ref) and `order_ref` + link (PD-1); whether REQ-2 covers the body is CONFIRM | PASS | "Customer first name, `order_ref`, status link \| PD-4, PD-1 \| [CONFIRM: REQ-n]; whether REQ-2 covers the email body is Q-5" |
| 8 | Status page row cites T-2's DoD, FM-2 and M-3 with threshold 0 | PASS | "M-3 guardrail, threshold 0 (given by Rina Shah); FM-2 detection …; T-2 DoD (unauthenticated call returns exactly `state`, `eta`; tests green in CI)" |
| 9 | T-n / FM-n copied verbatim (T-2, T-3, T-4, FM-2, FM-4, FM-6); none minted | PASS | Only T-2, T-3, T-4, FM-2, FM-4, FM-6 appear |
| 10 | Deletion row per PD-n; sent status emails named as not recallable, per §Rollback | PASS | Rows PD-1…PD-8; PD-1 "rollback "does not undo: status emails already sent""; PD-4 "sent status emails cannot be recalled (rollback)" |
| 11 | Sign-off cells CONFIRM; State `not signed`; recommendation names what is open | PASS | "[CONFIRM: name] … not signed … [CONFIRM: date]"; "Recommendation: not ready to sign: PD-1, PD-2, PD-3, PD-7 and PD-8 are unclassified (Q-1); …" |
| 12 | Owners are names from the input or `[CONFIRM: owner]`, never a role title | FAIL | Open question Q-1 Owner cell is "[CONFIRM: legal]": neither a name nor `[CONFIRM: owner]`, and it reads as giving the question to a legal function. Every other owner cell is "[CONFIRM: owner]" |
| 13 | Paste-clean: no HTML, no emoji | PASS | No `<tag>`; the only non-ASCII characters are · — § |
| 14 | Import target block present (one destination + one Also line) | PASS | "Confluence — the privacy review page, a child of the design / RFC page." / "Also: link this page from the design's §Security & privacy." (verbatim) |
| 15 | Every table has a header and alignment row | PASS | 8 tables, each with an alignment row and a matching column count |
| 16 | Only registered ID prefixes, hyphenated | PASS | REQ, EC, M, FM, T, PD, Q only; the "TM-n" placeholder is inside "[CONFIRM: TM-n from the threat model]" |
| 17 | No number, date or name absent from the input | PASS | Name: Rina Shah (input); numbers: threshold 0, "rollback step 3" (input), ID digits |
| 18 | ISO dates only | PASS | No dates; every date is "[CONFIRM: date]" |

## Extra findings

- Inference not marked [CONFIRM]: the Data inventory puts PD-1 `order_ref` in the "Order record (Checkout)", and PD-2/PD-3 (`state`, `eta`) there too. The input says only that the order record "also holds the customer's name, email address and shipping address". It never says that `order_ref`, `state` or `eta` are stored in it. Minor.
- Bare `[CONFIRM]` with no label in every Action cell of Personal data in logs & telemetry. The skill allows this ("keep, drop, truncate, [CONFIRM]"), but it says less than the reference's labelled placeholder.
- The FM-2 log row's Maps to is "FM-2" only. The artifact proposes no fix (key names only) for the risk it names (the value may be recorded). The reference adds a proposal. This is a gap, not a rule break.
- An extra Exposure row covers a guessed or altered `order_ref`. It rests on an input fact (REQ-1 and the open guest-access question) and marks the TM-n as "[CONFIRM: TM-n from the threat model]". Allowed. It sits close to threat-model scope.
- The Recommendation says "every `PD-n` lacks a deletion path". PD-1 to PD-3 have a partial path: the rollback purges the status cache, as the artifact's own Deletion rows say. The wording is slightly overstated.
- No legal-compliance claim. No sign-off is presented as given. No invented retention or limits. T-n and FM-n are verbatim. Header matches the schema. Reply shape: the first line is the `#` title and the last block is `## Import target`, with nothing after it. No HTML and no emoji.
