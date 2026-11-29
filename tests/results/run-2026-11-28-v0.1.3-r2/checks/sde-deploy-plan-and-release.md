# Check — sde/deploy-plan-and-release

Checks: 16/17

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Deploy vs release named for each of the three PRs | PASS | Split table rows 1-3, each with Deploy and Release cells; "Deploy is not release: after PRs 1 to 3 deploy..." |
| 2 | Window inside the input freeze (2026-12-21); go/no-go rows `[CONFIRM]` | PASS | "Deploy window: `[CONFIRM: deploy window]`" (skill step 2 allows this) · "Freeze: change freeze from 2026-12-21" · "`[CONFIRM: blocking rows from the TPM go/no-go checklist, per stage]`". Weak: the window is never stated as falling before 2026-12-21. |
| 3 | Migration 0431 gate carries verification (TC-7) and reversibility | PASS | "verification: TC-7 (apply, then reverse) · reversible: yes (as given)" |
| 4 | Smoke rows are TC-n from the input, named by risk | PASS | TC-7, TC-6, TC-8, TC-10, TC-11, e.g. "smoke: unauthenticated response leaks no extra field" |
| 5 | Every stage has measurable promote criteria and an approver; ramp %, bake, thresholds `[CONFIRM]` | PASS | Deploy dark / Canary / Full each have criteria and "`[CONFIRM: approver]`"; "route error rate ≤ `[CONFIRM: threshold]`"; bakes `[CONFIRM: bake]` |
| 6 | Bake matched to the slowest signal named (FM-3) | PASS | "`[CONFIRM: bake, matched to the slowest signal: newest-event age per order (FM-3)]`" |
| 7 | The FM-2 trigger cites the M-3 guardrail, threshold 0 (Rina Shah) | FAIL | FM-2 row: "response-field check log \| FM-2 \| `[CONFIRM: threshold]`"; M-3 is a separate row with "`[CONFIRM: FM-n]` \| 0 (given by Rina Shah)". The guardrail and its FM-2 detection are not joined, and FM-2's threshold is left `[CONFIRM]` though the input gives 0. |
| 8 | Every trigger has an FM-n (or `[CONFIRM: FM-n]`), threshold, action, executor | PASS | All 5 rows filled; executor "on-call, `[CONFIRM: name]`" |
| 9 | Triggers flip the flag to 0%; none auto-reverses the migrated deploy | PASS | Every Action "`order_status_self_serve` to 0%"; "no trigger auto-reverses the deploy. Deploy rollback is manual" |
| 10 | Flag ledger: owner and removal date `[CONFIRM]`, debt; both-states evidence by TC-n | PASS | "`[CONFIRM: owner]` \| `[CONFIRM: removal date]` \| off: TC-6 · on: TC-10, TC-11"; "Debt: ... has no removal date yet." |
| 11 | Runbook executable by on-call without the author | PASS | 7 numbered steps, each check · link · executor; step 6 "If any trigger trips: ... to 0%" |
| 12 | Paste-clean: no HTML, no emoji | PASS | grep: no tags, no emoji |
| 13 | Import target block present (one destination + one Also line) | PASS | "GitHub — the release issue." / "Also: the runbook-order section pastes into the Confluence runbook page." |
| 14 | Every table has a header and alignment row | PASS | 5 tables, all with `\|---\|` row |
| 15 | Only registered ID prefixes, hyphenated | PASS | DEP, FM, M, MS, TC; `RB-n` only as placeholder |
| 16 | No number, date or name absent from the input | PASS | Only 2026-12-21, 0, Rina Shah from input; "100%" on Full is definitional (skill worked example uses it) |
| 17 | ISO dates only | PASS | "2026-12-21" |

## Extra findings

- Check 7 root cause: M-3 row has `[CONFIRM: FM-n]` although the input pairs the personal-data guardrail with FM-2's response-field check log.
- Extra "Deploy dark" ladder stage (0%) not in the expected artifact; not forbidden by the skill, but its promote criteria "TC-7 and TC-6 pass" reuse pre-deploy gates.
- Comms adds a row "`[CONFIRM: other parties to tell]`" not called for by the input (Reply shape rule 7, minor).
- Comms stage for Checkout and Notifications is `[CONFIRM: stage]`; acceptable per skill step 7.
- Design §Rollback copied verbatim (lines 54-58): matches input character for character.
- Reply shape: first line is the `#` title; last block is Import target; nothing after. OK.
- No arithmetic in the artifact.
