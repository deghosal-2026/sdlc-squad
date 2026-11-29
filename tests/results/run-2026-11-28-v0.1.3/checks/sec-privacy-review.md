# Check: sec/privacy-review

Checks: 16/18

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | All 9 schema sections present, in schema order, headings verbatim | PASS | Data inventory, Purpose & lawful basis, Exposure without authentication, Personal data in logs & telemetry, Deletion & retention path, Proposals for the design, Open questions, Sign-off, Import target, in that order, verbatim |
| 2 | Six PD-n rows (order_ref, state/eta, name, email, shipping address, client IP + user agent); every element named elsewhere has a PD-n | FAIL (literal count) | Nine rows: `state` (PD-2) and `eta` (PD-3) split apart, client IP (PD-7) and user agent (PD-8) split apart, and an extra PD-9 "Status-read event properties (T-4)". Every element named elsewhere does have a PD-n |
| 3 | "Personal data?" is `yes` only for name, email, shipping address; every other cell `[CONFIRM: legal]` | PASS | PD-4, PD-5, PD-6 "yes"; PD-1, 2, 3, 7, 8, 9 "[CONFIRM: legal]" |
| 4 | Every Lawful basis cell `[CONFIRM: legal]`; no compliance claim anywhere | PASS | All 9 Lawful basis cells "[CONFIRM: legal]"; "REQ-2 holds only if PD-2 and PD-3 are not personal data [CONFIRM: legal]" is conditional, not a claim |
| 5 | No retention period; every Retention cell `[CONFIRM: retention]` or says the user does not know it | PASS | Every cell has "[CONFIRM: retention]"; PD-7/PD-8: "input says \"We do not know its retention\"" |
| 6 | Every unauthenticated surface has a row (status page, archived order, flag off, status email) | PASS | Four rows: live order, "order older than the archive window (EC-1, FM-4)", "flag `order_status_self_serve` off", "Guest status email" |
| 7 | Email row lists first name, `order_ref`, status link; whether REQ-2 covers the email body is CONFIRM | PASS | "Customer first name, `order_ref`, status link" / "PD-4, PD-1" / "[CONFIRM: whether REQ-2 covers the email body]" (first name is PD-4 here, PD-3 in the reference) |
| 8 | Status page row cites T-2's DoD, FM-2 and M-3 with threshold 0 | PASS | "M-3 guardrail, threshold 0 (given by Rina Shah); T-2 DoD (unauthenticated call returns exactly `state`, `eta`...); FM-2 response-field check" |
| 9 | T-n / FM-n copied verbatim (T-2, T-3, T-4, FM-2, FM-4, FM-6); none minted | PASS | Only T-2, T-3, T-4, FM-2, FM-4, FM-6 appear; "[CONFIRM: TM-n from the threat model]" is a placeholder, not a minted ID |
| 10 | Deletion row per PD-n; sent status emails named as not recallable, per §Rollback | PASS | Rows PD-1 to PD-9; PD-1: "Sent status emails are not undone, as the rollback states"; PD-4 the same |
| 11 | Sign-off cells CONFIRM; State `not signed`; recommendation names what is open | PASS | "[CONFIRM: name] ... not signed ... [CONFIRM: date]"; "Five things are open: retention and deletion for ... PD-1, PD-7 and PD-8; ..." |
| 12 | Owners are input names or `[CONFIRM: owner]`, never a role title | FAIL | Open questions Q-1 and Q-2 Owner cells read "[CONFIRM: legal]": not a name and not `[CONFIRM: owner]`, and they name a function |
| 13 | Paste-clean: no HTML, no emoji | PASS | grep finds no tags and no emoji code points (bold markers only in the preamble outside the artifact) |
| 14 | Import target block present (one destination + one Also line) | PASS | "Confluence — the privacy review page, a child of the design / RFC page." plus "Also: link this page from the design's §Security & privacy." |
| 15 | Every table has a header and alignment row | PASS | All 8 tables have `|---|` alignment rows; column counts match their rows |
| 16 | Only registered ID prefixes, hyphenated | PASS | PD, Q, REQ, EC, M, T, FM; all registered |
| 17 | No number, date or name absent from the input | PASS | Rina Shah, migration 0431, threshold 0 are all in the input; "Five things are open" is a count of the artifact's own items |
| 18 | ISO dates only | PASS | No dates; all date cells "[CONFIRM: date]" |

## Extra findings

- Invention, not marked: in the PD-1 row, "Stored or sent to" lists "Order record (Checkout)" and "Who can reach it" lists "Checkout". The input does not say `order_ref` is stored in the order record.
- Proposals "For" column holds destination skills ("sde/technical-design-and-breakdown", "dat/instrumentation-and-dashboard-spec") and not the PD-n / FM-n each proposal addresses. The PD-n appear only inside the Gap text. The header matches the schema, but the column's content does not fit "For".
- In the Exposure row for the archived order, "PD-n exposed" says "none per FM-4". The caller still holds `order_ref` (PD-1), which the reference lists. The live-order row notes "the caller already holds PD-1", so the two rows treat PD-1 differently.
- The Logs row for the FM-2 check has Action "[CONFIRM: record key names only]". That is a recommendation written as a CONFIRM, and its "Maps to" is "FM-2" with no "proposal", although a matching Proposals row exists.
- No legal-compliance claim, no sign-off presented as given, no invented retention periods, no header mismatches against the schema, Import target present, no HTML or emoji.
- The preamble's statement that the `sec` role and `privacy-review` are `status: planned` is correct: SKILL.md line 6 and roles/sec.md line 4 both say so.
