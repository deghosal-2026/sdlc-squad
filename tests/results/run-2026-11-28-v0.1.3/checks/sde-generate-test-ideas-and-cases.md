Checks: 12/15

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | All five layers present and spelled exactly | PASS | `Unit`, `Integration`, `Contract / API`, `End-to-end / smoke`, `Non-functional / failure injection` all used verbatim |
| 2 | Every happy path has a negative shadow, contract cases included (listed in Coverage notes) | FAIL | Shadows exist in-row ("negative shadow of TC-13", "negative shadow of TC-18", "boundary shadow of TC-4") but Coverage notes contain no shadow list |
| 3 | Failure-injection cases name the injected fault | PASS | TC-22 "Fault: DEP-1 status events stop arriving, or arrive late"; TC-23 "partial write (process killed mid-apply)"; TC-24..26 each "Fault: ..." |
| 4 | Every Verification is `automated:`, `manual:` or `review:` | PASS | All 26 rows start "automated:" or "manual:" |
| 5 | Every Serves cell holds only IDs from the input | PASS | Only REQ-1, REQ-2, EC-1, FM-1..FM-6 (scripted) |
| 6 | Every input ID maps to a TC-n or is listed as uncovered with a reason | PASS | Coverage notes map REQ-1, REQ-2, EC-1, FM-1..6; DEP-2 "not covered end to end ... depends on DEP-2"; DEP-1 via TC-17, TC-22; chatbot "PRD non-goal" |
| 7 | No case asserts a threshold, status code or count the input lacks | FAIL | TC-7 "200 with body `{state, eta}`"; TC-13 "The 200 response matches the contract"; TC-8 "signal increments by one" |
| 8 | Response fields are `{state, eta}` only | PASS | TC-3 "Output keys are exactly `state`, `eta`"; TC-16 "no archive-specific field" |
| 9 | Coverage notes state what is not covered and why | PASS | "Load and performance are not covered: no perf environment or target was supplied"; email path, threat-model security, A11Y each with reason |
| 10 | Paste-clean: no HTML, no emoji | PASS | Scripted scan: none found |
| 11 | Import target block present (one destination + one Also line) | PASS | "Jira — the QA / test checklist. Also: the Test matrix pastes into the PR's test-plan section." |
| 12 | Every table has a header and alignment row | PASS | Header verbatim from schema, alignment row present |
| 13 | Only registered ID prefixes, hyphenated | PASS | TC, REQ, EC, FM, DEP, MS; placeholders AC-n, TM-n, A11Y-n |
| 14 | No number, date or name absent from the input | FAIL | HTTP status "200" (TC-7, TC-13) is not in the input |
| 15 | ISO dates only | PASS | No dates |

Extra findings
- Cross-fixture drift: this run numbers TC-6 = "no DEP-1 status event yet", TC-7 = flag-on integration, TC-8 = flag off, TC-10 = migration, TC-11 = unrecognised ref. The deploy and PR-plan fixtures paste TC-6 = flag off, TC-7 = migration, TC-8 = keys exactly `state`, `eta`, TC-10/11 = E2E. Downstream TC-n references would not match this emitted plan.
- TC-10 "schema has the new state column(s)" infers column shape from the file name `0431_add_state.py`; not marked `[CONFIRM]`.
- TC-2 "`[CONFIRM: error code]`" and TC-15 "`[CONFIRM: error contract]`" correctly unasserted; only the 200 cases slip.
- Coverage-note mapping recomputed from the Serves column with python3: matches exactly for all nine IDs.
- Preamble sits outside the artifact; "Proposals for the design" sub-list is extra (not in schema) but correctly does not mint FM-n.
