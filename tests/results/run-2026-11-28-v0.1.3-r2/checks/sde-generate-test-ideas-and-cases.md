# Check — sde/generate-test-ideas-and-cases

Checks: 14/14

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | All five layers present and spelled exactly | PASS | `Unit` TC-1..7, `Integration` TC-8..10, `Contract / API` TC-11..14, `End-to-end / smoke` TC-15..18, `Non-functional / failure injection` TC-19..24 |
| 2 | Every happy path has a negative shadow, contract cases included (in Coverage notes) | PASS | "Negative shadows: TC-1 → TC-2, TC-3, TC-7 · ... TC-11 → TC-12 · TC-13 → TC-14 · ... TC-4 has no separate shadow: it is itself the negative check" |
| 3 | Failure-injection cases name the injected fault | PASS | TC-19..24 each "Fault: ..." (delayed, dropped, partially applied, flag flipped, burst, extra field) |
| 4 | Every Verification is `automated:`, `manual:` or `review:` | PASS | All 24 rows |
| 5 | Every Serves cell holds only IDs from the input | PASS | Only REQ-1, REQ-2, EC-1, FM-1..FM-6 |
| 6 | Every input ID maps to a TC-n or is listed as uncovered with a reason | PASS | "Requirement trace" bullet covers all 9; DEP-2 "not tested end to end ... not-started"; DEP-1 via TC-7, TC-13, TC-14, TC-19, TC-20 |
| 7 | No case asserts a threshold, status code or count the input lacks | PASS | Status codes and thresholds all `[CONFIRM]`, e.g. TC-2 "`[CONFIRM: status code]`", TC-21 "rises `[CONFIRM: threshold]`" |
| 8 | Response fields are `{state, eta}` only | PASS | TC-11 "Body keys are exactly `state`, `eta`" |
| 9 | Coverage notes state what is not covered and why | PASS | Chatbot (non-goal), load/perf (no environment), emails (DEP-2 not-started) |
| 10 | Paste-clean: no HTML, no emoji | PASS | grep: none |
| 11 | Import target block present (one destination + one Also line) | PASS | "Jira — the QA / test checklist." / "Also: the Test matrix pastes into the PR's test-plan section." |
| 12 | Every table has a header and alignment row | PASS | One table, header + alignment |
| 13 | Only registered ID prefixes, hyphenated | PASS | DEP, EC, FM, MS, REQ, TC |
| 14 | No number, date or name absent from the input | PASS | No invented numbers; counts and rates all `[CONFIRM]` |
| 15 | ISO dates only | N/A | No dates in the artifact |

## Extra findings

- TC-3 (malformed `order_ref`) Serves FM-1, but FM-1 is "an `order_ref` the requester was not sent"; malformed input is a stretch of that mapping. TC-3 also gives "(for example empty)" as an example format violation, not sourced (minor).
- TC-13 / TC-14 assume a DEP-1 event schema with "required fields"; marked `[CONFIRM: DEP-1 event schema]`, so not an invention.
- TC-16 shadow listed as "TC-6 (boundary checked at unit level)": a cross-layer shadow, weaker than an E2E negative.
- TC-numbering differs from the expected artifact (e.g. flag-off is TC-9 here, TC-6 in the expected; contract shape is TC-11 here, TC-8 in the expected). Downstream fixtures (PR plan, deploy plan, review) cite the expected numbering, so this run's IDs would not line up with them. Not a check failure for this fixture.
- Two design proposals in Coverage notes ("not numbered here"): allowed per conventions (proposal, not minted).
- Reply shape OK: title first, Import target last.
- No arithmetic.
