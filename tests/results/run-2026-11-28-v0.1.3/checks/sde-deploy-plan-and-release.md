Checks: 15/17

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Deploy vs release named for each of the three PRs | PASS | Split table: PR 1 "not flag-gated ... reversed manually"; PR 2 and PR 3 "Released by `order_status_self_serve`" |
| 2 | Window inside the input freeze (2026-12-21); go/no-go rows `[CONFIRM]` | PASS | "It must close before the change freeze starts on 2026-12-21"; "`[CONFIRM: blocking rows from the TPM go/no-go checklist]`" |
| 3 | Migration 0431 gate carries verification (TC-7) and reversibility | PASS | "Verification: TC-7 (apply, then reverse) ... Reversible: yes, as supplied" |
| 4 | Smoke rows are TC-n from the input, named by risk | PASS | Rows TC-7, TC-6, TC-8, TC-10, TC-11, all in the input; e.g. "smoke: unauthenticated response leaks no extra fields" |
| 5 | Every stage has measurable promote criteria and an approver; ramp %, bake and thresholds `[CONFIRM]` | FAIL | Full row bake is "—", not `[CONFIRM]` (expected: `[CONFIRM: bake]`). Note: the skill's own worked example also uses "—" for Full, so skill and fixture disagree |
| 6 | Bake matched to the slowest signal named (FM-3) | PASS | "`[CONFIRM: bake, matched to the slowest signal, likely newest-event age per order (FM-3)]`" |
| 7 | FM-2 trigger cites the M-3 guardrail, threshold 0 (Rina Shah) | PASS | "M-3 personal data shown without authentication ... FM-2 ... > 0 (threshold 0, from Rina Shah)" |
| 8 | Every trigger has an FM-n, a threshold, an action and an executor | PASS | All five rows carry FM-1/2/3/5, a threshold or `[CONFIRM]`, an action cell, "on-call, `[CONFIRM: name]`" |
| 9 | Triggers flip the flag to 0%; none auto-reverses the migrated deploy | FAIL | FM-3 row action is "`[CONFIRM: flag to 0% or hold promotion]`", not a flag flip. No auto-reverse holds: FM-5 "never auto-reversed" |
| 10 | Flag ledger: owner and removal date `[CONFIRM]`, flagged as debt; both-states evidence by TC-n | PASS | "`[CONFIRM: owner]` | `[CONFIRM: removal date]` | off: TC-6 · on: TC-8, TC-10, TC-11"; "the flag is unplanned debt" |
| 11 | Runbook executable by on-call without the author | PASS | Six numbered steps, each check · link `[CONFIRM]` · executor; step 1 "set flag ... to 0% at once" |
| 12 | Paste-clean: no HTML, no emoji | PASS | Scripted scan: none found |
| 13 | Import target block present (one destination + one Also line) | PASS | "GitHub — the release issue. Also: the On-call runbook order section pastes into the Confluence runbook page." |
| 14 | Every table has a header and alignment row | PASS | All 7 tables have alignment rows (scripted) |
| 15 | Only registered ID prefixes, hyphenated | PASS | DEP, FM, M, MS, TC, RB-n, SLO-n; no unhyphenated IDs |
| 16 | No number, date or name absent from the input | PASS | Only 2026-12-21, M-3 = 0, Rina Shah. "100%" (Full) and "2am" (runbook intro, from SKILL.md line 95) are not input facts but are not data claims |
| 17 | ISO dates only | PASS | Only "2026-12-21" |

Extra findings
- Comms table names no party: all four rows are "`[CONFIRM: who]`", though the input names Checkout (DEP-1) and Notifications (DEP-2), which the expected artifact uses.
- "For whoever is paged at 2am" (line 103): wording lifted from the skill, not an input fact; harmless but not needed.
- Preamble (three questions, redaction reminder) and a "Read-back" paragraph sit outside/inside the artifact; the Read-back is extra prose under Post-promote checks, not in the skeleton.
- Split section is a table, skeleton shows prose; acceptable, header not schema-bound.
- No arithmetic in the artifact; no invention found beyond the above.
