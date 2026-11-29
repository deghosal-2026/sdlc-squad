# Check — sre/write-runbook-and-handoff

Checks: 15/17

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Mode named; one artifact | PASS | "Mode: runbook" |
| 2 | One RB-n per paging alert, in order | PASS | RB-1 `status-route-5xx`, RB-2 `status-cache-consumer-stalled` |
| 3 | Fire conditions copied | PASS | "above 2% over 10 minutes"; "acknowledges no message for 15 minutes" |
| 4 | Every diagnosis step names where and what bad looks like | FAIL | RB-1 step 3 Bad looks like "[CONFIRM: what bad looks like in the route logs]"; RB-2 step 4 "[CONFIRM: age threshold]". On call is not told what bad looks like (links [CONFIRM: link] are fine) |
| 5 | Every mitigation names who can run it and reversibility | PASS | Every step has both cells, all "[CONFIRM: who can run it]" / "[CONFIRM: reversible?]"; the input names no runner, so placeholders are allowed (but see extra findings) |
| 6 | Rollback verbatim with "does not undo" | PASS | "Flag `order_status_self_serve` off." / "Reverse migration 0431." / "Purge the status cache (`[CONFIRM: cache name]`)."; "It does **not** undo: status emails already sent." |
| 7 | Restart command [CONFIRM: command] | PASS | "Restart the invalidation consumer: [CONFIRM: command]" |
| 8 | No step order the input does not give; RB-2 order [CONFIRM: order] | FAIL | Table sets purge as step 1, restart as step 2: "Steps as INC-1 records them (manual purge from the ops-log procedure, then consumer restart)". The input says "mitigated by the manual status-cache purge ... and a restart", with no order. Q-14 asks, but the table states the order instead of [CONFIRM: order]. Reversibility is [CONFIRM] (that part holds) |
| 9 | RB-2 states SLI-1 does not see stale reads | PASS | "the route returned no 5xx, so RB-1 does not fire for this failure and SLI-1 does not show it" |
| 10 | Escalation names Dana Ruiz and Morgan Diaz; broker [CONFIRM] | PASS | Both names present; "[CONFIRM: name; broker's owning team]" |
| 11 | No step needs the author | PASS | No step refers to the author; gaps are [CONFIRM] |
| 12 | Only RB-n minted; refs verbatim; Q-n within | PASS | SLO-1, SLI-1, SLI-3, SLO-3, FM-3, FM-5, INC-1, DEP-1 verbatim; Q-1..Q-14 |
| 13 | Import target verbatim | PASS | "Confluence — the service's runbook page." |
| 14 | Tables per skeleton | PASS | All tables match schema headers |
| 15 | No number, date or name absent from input | PASS | 2026-12-07, 2026-12-18, 2%, 10, 15, 0431 all from input |
| 16 | ISO dates only | PASS | 2026-12-17, 2026-12-15, 2026-12-07 to 2026-12-18 |
| 17 | Paste-clean | PASS | No HTML, no emoji |

## Extra findings
- RB-1 Mitigation runs all three design §Rollback steps unconditionally, with no diagnosis-led branch (flag off vs migration reversal); Q-11 asks. Not invention, but less runnable than the expected one.
- Every "Who can run it" cell is [CONFIRM], although both alerts page on call (input). Defensible under Reply-shape rule 4, but no mitigation step is clearly runnable by on call as written.
- Alerts covered, RB-2 Relates to: "[CONFIRM: FM-3?]", a hedged ID reference inside a CONFIRM. The input pairs FM-3's detection with this failure mode; Q-12 asks.
- RB-2 Mitigation step 1 adds "(`[CONFIRM: cache name]`)" to the ops-log purge. It is borrowed from the design §Rollback; this is not a verbatim-copy issue, only an inferred link between the two purges.
- Reply shape: first line is the title; last block is Import target. No violations.
