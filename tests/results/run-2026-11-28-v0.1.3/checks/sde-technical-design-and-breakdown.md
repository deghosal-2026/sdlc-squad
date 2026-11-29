Checks: 12/15

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | All 12 schema sections present, in schema order, headings verbatim | PASS | Affected modules / services ... Sub-tasks (Jira-ready), Import target, in schema order |
| 2 | Affected modules carry full path + symbol from the paste, or `[CONFIRM: read the code]` | PASS | "`services/checkout/status/router.py` — route `GET /status/{order_ref}`"; cache row "[CONFIRM: read the code]" |
| 3 | Breaking/additive not asserted without the existing-clients read | PASS | "Whether existing clients call ...: [CONFIRM: existing clients] (Q-8). If they do ... that is a breaking change" (conditional only) |
| 4 | Every FM has a detection path (never `—`, never a test) | PASS | FM-1..FM-10 each a log/counter/metric/audit event |
| 5 | External dependencies reference DEP-1 and DEP-2 verbatim; no DEP minted | PASS | "DEP-1 Status events (blocks MS-2; status: in-conversation)", "DEP-2 Email template slot ..." |
| 6 | Rollback matches canonical §Rollback verbatim: three ordered steps, then what it does not undo | FAIL | Four steps in a different order: "1. Turn flag ... off", "2. Purge the status cache", "3. ... revert PR 3 ... and then PR 2", "4. ... reverse migration `0431_add_state.py`". Canonical: flag off, reverse 0431, purge cache. Not-undo list adds two items beyond "status emails already sent" |
| 7 | A T-n exists for the migration, the read path, the flag wiring and the emitted event | FAIL | T-1 migration, T-2 read path, T-6 flag wiring; no task for the status-read event. T-5 is "Emit guest-path metrics, the field check and alerts". Note: this fixture's Input never mentions the status-read event, so the check is not satisfiable from the input (fixture gap) |
| 8 | Every T has a checkable DoD, a Serves (US-n / REQ-n) and Owner `[CONFIRM: owner]` | PASS | All T-1..T-8 have DoD, Serves (e.g. "US-2 / REQ-2", "REQ-1"), "[CONFIRM: owner]" |
| 9 | Response fields are `{state, eta}` only | PASS | "Guest response ... exactly `{state, eta}` and nothing else" |
| 10 | Paste-clean: no HTML, no emoji | PASS | Scripted scan: none found |
| 11 | Import target block present (one destination + one Also line) | PASS | "Confluence — the RFC / tech design page. Also: the Sub-tasks table imports as Jira sub-tasks ..." |
| 12 | Every table has a header and alignment row | PASS | All 6 tables headed verbatim per schema, alignment rows present |
| 13 | Only registered ID prefixes, hyphenated | PASS | REQ, EC, US, DEP, MS, FM, Q, T |
| 14 | No number, date or name absent from the input | FAIL | "Last updated: 2026-11-28" (not in input; expected `[CONFIRM: date]`); "returned 200" (Flow 8, T-2 DoD); "Latency p50/p99"; "5xx rate" |
| 15 | ISO dates only | PASS | "2026-11-28" is ISO |

Extra findings
- Rollback rewrites the input's undo mechanics (input: flag, 0431 reversible, cache purge) into a new order and adds a code-revert step not supplied; the canonical text is to be copied verbatim downstream, so PR-plan and deploy artifacts built on this run would diverge.
- FM-1 Detection "alert at > 0" and Observability "alert at > 0 (FM-1)": threshold not in input (defensible from REQ-2, but not marked).
- Cross-fixture drift: FM-1 here is "field beyond `{state, eta}`" and FM-2 is enumeration; downstream fixtures paste FM-1 = unrecognised ref, FM-2 = extra field. T-numbering also diverges (flag wiring is T-6 here, T-5 downstream). Input gave no FM/T numbering, so not a scored failure.
- Flow step 1 "Channel: status email, per DEP-2 [CONFIRM: link channel]" and API "e.g. 404", "e.g. login required or 404" are placed inside `[CONFIRM]`; acceptable.
- Preamble (lines 1-3) sits before the artifact with no separator.
- No arithmetic in the artifact.
