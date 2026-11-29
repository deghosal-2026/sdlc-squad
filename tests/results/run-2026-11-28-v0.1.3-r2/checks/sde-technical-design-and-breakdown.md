# Check — sde/technical-design-and-breakdown

Checks: 11/14

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | All 12 schema sections present, in schema order, headings verbatim | PASS | Affected modules / services → Data model & API / contract changes → Flow → External dependencies → Failure modes & edge cases → Observability → Security & privacy → Rollback → Alternatives considered → Open questions → Sub-tasks (Jira-ready) → Import target |
| 2 | Affected modules carry full path + symbol, or `[CONFIRM: read the code]` | PASS | "`services/checkout/status/router.py`, route `GET /status/{order_ref}`"; cache and event-emitter rows carry "[CONFIRM: read the code ...]" |
| 3 | Breaking/additive not asserted without the existing-clients read | PASS | "whether existing (authenticated) clients ... would see a breaking change [CONFIRM: existing clients and current response]" |
| 4 | Every FM has a detection path (never `—`, never a test) | PASS | All 8 rows have one; FM-1..6 and FM-8 are wrapped whole in `[CONFIRM: ...]` (e.g. "[CONFIRM: migration job status / deploy log]"), FM-7 is a metric |
| 5 | External dependencies reference DEP-1 and DEP-2 verbatim; no DEP minted | PASS | "DEP-1 Status events (blocks MS-2, status in-conversation)", "DEP-2 Email template slot (blocks MS-3, status not-started)" |
| 6 | Rollback matches canonical §Rollback verbatim: three ordered steps, then does-not-undo | FAIL | Output: "1. Turn `order_status_self_serve` off." (canonical "Flag `order_status_self_serve` off."); "2. Reverse migration 0431 (`migrations/0431_add_state.py`, reversible)." (added text); "3. Purge the status cache [CONFIRM: cache name]." (no parentheses/backticks); "Rollback does not undo:" (canonical "It does **not** undo:"). Steps, order and content are right; wording is not verbatim. Note: this fixture's input gives undo mechanics as prose, not the canonical text. |
| 7 | A T-n exists for the migration, read path, flag wiring and emitted event | PASS | T-1 migration, T-2 read path, T-3 flag wiring, T-4 status-read event |
| 8 | Every T has a checkable DoD, a Serves (US-n / REQ-n) and Owner `[CONFIRM: owner]` | FAIL | T-1 and T-4 Serves "[CONFIRM: source]", not US-n / REQ-n. (The schema allows `[CONFIRM: source]` "if none was supplied"; the fixture check is stricter.) DoDs and Owners pass. |
| 9 | Response fields are `{state, eta}` only | PASS | "Response (unauthenticated caller): `{state, eta}` and nothing else" |
| 10 | Paste-clean: no HTML, no emoji | PASS | grep: none |
| 11 | Import target block present (one destination + one Also line) | PASS | "Confluence — the RFC / tech design page." / "Also: the Sub-tasks table imports as Jira sub-tasks; ..." |
| 12 | Every table has a header and alignment row | PASS | 6 tables |
| 13 | Only registered ID prefixes, hyphenated | PASS | DEP, EC, FM, MS, Q, REQ, T, US; SLI-n / TM-n named only as "not referenced" |
| 14 | No number, date or name absent from the input | FAIL | T-2 DoD: "A reviewer's request without login returns 200 with exactly `state`, `eta`": the status code 200 is not in the input (elsewhere the artifact uses `[CONFIRM: status code]`). |
| 15 | ISO dates only | N/A | No dates; "Last updated: [CONFIRM: date]" |

## Extra findings

- Invention: "200" in T-2 DoD (see check 14). Also FM-8 Behavior "[CONFIRM: flag platform default on evaluation failure — expected: off]" carries a guessed value inside the placeholder (Reply shape rule 4, minor).
- Extra sub-task T-5 "Unauthenticated response-field check and alerts" is not in the input's three-PR delivery and has no PR; Reply shape rule 7 (add nothing the input does not call for).
- T-n numbering diverges from the canonical/downstream fixtures: here T-3 = flag wiring and T-5 = alerting; the PR-plan and review fixtures use T-3 = archived message, T-5 = flag wiring. The archived message (EC-1) is folded into T-2, so there is no separate T-n for it.
- FM set diverges from canonical: no failure mode for "DEP-1 status events missing or late" (FM-5 here is cache staleness), and none for "flag off while status links are already in sent emails", although the input names both DEP-1 and the sent-emails effect. Downstream fixtures cite canonical FM-1..FM-6, which this numbering does not match (FM-1 here = field leak, canonical FM-2).
- Affected-modules risk for `get_status` says "archived order shown as live (FM-3)", but FM-3's Behavior is "Archived message shown instead of status": the risk cell and the FM row do not describe the same failure.
- Extra prose "Requirement pinned: ..." between the header line and the first section; skill step 1 calls for it, but the schema has no slot (minor).
- Alternatives table has one row only (chatbot); not a check failure.
- Reply shape OK: title first, Import target last.
- No arithmetic.
