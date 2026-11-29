Checks: 16/17

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Mode named (runbook); one artifact | PASS | "> Mode: runbook · Status: Draft"; one runbook |
| 2 | One RB-n per paging alert, order of Alerts covered | PASS | RB-1 `status-route-5xx`, RB-2 `status-cache-consumer-stalled`, blocks in table order |
| 3 | Fire conditions copied (2% over 10 min; 15 min) | PASS | "5xx share of `GET /status/{order_ref}` above 2% over 10 minutes"; "acknowledges no message for 15 minutes" |
| 4 | Every diagnosis step names where and bad; links `[CONFIRM: link]` | PASS | All 8 steps have Where ("[CONFIRM: link to route dashboard]", "migration log, [CONFIRM: link]") and Bad looks like |
| 5 | Every mitigation names who and reversible | PASS | Every row has Who ("on call (A or B)", "[CONFIRM: deploy-rollback approver]") and a Reversible? cell |
| 6 | Rollback verbatim with "does not undo: status emails already sent" | PASS | "Flag `order_status_self_serve` off." / "Reverse migration 0431." / "Purge the status cache (`[CONFIRM: cache name]`)." / "does **not** undo: status emails already sent." |
| 7 | Restart command `[CONFIRM: command]` | PASS | "Restart the invalidation consumer: [CONFIRM: command]." |
| 8 | No order or reversibility not in input: RB-2 order `[CONFIRM: order]`, restart reversible `[CONFIRM]` | FAIL | Order "[CONFIRM: order]" and restart "[CONFIRM: whether a restart is safe to repeat]" hold, but purge reversibility is asserted: "the purge cannot be undone" (RB-1 step 3, RB-2 step 1) — not in input |
| 9 | RB-2 states SLI-1 does not see stale reads (INC-1: no 5xx) | PASS | "Per INC-1 (2026-12-15), the route returned **no 5xx** ... RB-1 will not fire for this failure, and SLO-1 does not see it." (names SLO-1, built on SLI-1) |
| 10 | Escalation names Dana Ruiz and Morgan Diaz; broker `[CONFIRM]` | PASS | "Morgan Diaz (the squad)", "Dana Ruiz (Checkout events)", "[CONFIRM: name, broker's owning team]" |
| 11 | No step needs the author on the call | PASS | Steps reference on call, logs, links; none route to the author |
| 12 | Only RB-n minted; SLO/SLI/FM/INC/DEP verbatim; Q-n within | PASS | RB-1, RB-2 minted; SLI-1, SLO-1, SLI-3, SLO-3, FM-3, FM-5, INC-1, DEP-1 verbatim; Q-1..Q-14 |
| 13 | Import target verbatim | PASS | "Confluence — the service's runbook page." |
| 14 | Tables header + alignment, columns per skeleton | PASS | All tables match skeleton headers |
| 15 | No number, date or name absent from input | PASS | "4 times" derived (2% ÷ 0.5% = 4, recomputed); dates and names from input |
| 16 | ISO dates only | PASS | "2026-12-17", "2026-12-07 to 2026-12-18" |
| 17 | Paste-clean: no HTML, no emoji | PASS | grep finds none |

Extra findings
- Invention: "the purge cannot be undone" in two Reversible? cells (RB-1 step 3, RB-2 step 1); input gives no reversibility for the purge.
- RB-1 step 1 Reversible? "yes, the flag can be turned back on" — inference, not in input (the reference also says "yes").
- RB-1 Meaning adds a derived burn figure "2% ÷ 0.5% = 4 times the sustainable rate"; arithmetic correct, labelled as arithmetic only.
- RB-2 Diagnosis step 4 adds a decision rule ("if new events are arriving but are not acknowledged, the consumer has stalled ...; if no new events are arriving, suspect FM-3") not in input; plausible but unsourced.
- RB-2 "Relates to" omits FM-3 as a guarded mode ("FM-3 is a neighbouring failure") — a deliberate deviation from the reference, explained in trailing notes.
- Trailing notes outside the artifact derive week boundaries (2026-12-07 to 2026-12-13 / 2026-12-14 to 2026-12-18) not in input; disclosed as inference, carried to Q-13; not in the artifact body.
- Emitted file carries chat text before the artifact and notes after the Import target block.
