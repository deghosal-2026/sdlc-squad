# Check: dat/design-experiment-and-readback (design run)

Checks: 17/18

Artifact: f3b/out/dat-design-experiment-and-readback.md · Fixture: tests/dat/design-experiment-and-readback/fixture.md · Schema: shared/output-schemas/experiment.md

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Fixture states it covers the design run only | N/A | Fixture property, not artifact property. Fixture says "This fixture covers the **design run** only"; artifact header carries "Run: design" |
| 2 | Decision and decider stated before any metric | PASS | `## Decision this informs` precedes Metrics: "Rina Shah (PMT) takes the decision" |
| 3 | One hypothesis, EXP-1, citing 65% logged out | PASS | "**EXP-1:** If orders get the guest status link ... 65% of order-tracking page visits are logged out (tracking analytics export)" |
| 4 | M-1..M-3 verbatim; none renumbered; no new M-n | PASS | Names match the input exactly ("Order-status tickets per month", "Logged-out tracking visits that reach the self-serve status page", "Personal data shown without authentication (REQ-2)"); no M-4 |
| 5 | M-2 a diagnostic (treatment only), not compared | PASS | Role "Diagnostic"; "exists in the treatment arm only ... a diagnostic of exposure, not a decision metric" |
| 6 | M-3 threshold 0 (Rina Shah); source `[CONFIRM: source]` | PASS | "threshold: 0 (given by Rina Shah) \| [CONFIRM: source]" |
| 7 | Baseline 0.020 = 412 tickets as 412 distinct orders, with a CONFIRM | PASS (weak) | Assumption stated with CONFIRM, but in the Formula line, not the Baseline cell: "holds only if an order carries at most one ticket [CONFIRM: share of orders with more than one "where is my order" ticket]". Baseline cell is labelled "0.02 tickets per order" and its CONFIRM is a different one ("that the 412 and the 20,600 cover the same month") |
| 8 | Formula named; every input with source; none proposed | PASS | "Formula: two-proportion z-test sample size per arm, n = [...]"; inputs table sources: queue/order export, Rina Shah x3, order export |
| 9 | Arithmetic re-run; n rounded up from the stated z-values; total = 2n; duration = n / 10,300 | FAIL | Artifact states exact z (1.959964, 0.841621). Script: n = 10,794.953 -> ceil 10,795. Artifact: "0.269875 / 0.000025 = 10,795.0; rounded up to 10,796". 10,795.0 rounded up is 10,795, not 10,796. Total should be 21,590, not "21,592". Duration 10,795 / 10,300 = 1.048 (unchanged at 3 dp) |
| 10 | Duration as arithmetic, not a date; start, window, December volume CONFIRM | PASS | "10,796 / 10,300 orders per arm per month = 1.048 months ... [CONFIRM: attribution window] ... [CONFIRM: December order volume]"; "Start date \| [CONFIRM: start date]" |
| 11 | Stop rules: guardrail stop at once, primary read once at n, no peeking | PASS | "Stop at once: turn `order_status_self_serve` off"; "Read M-1 once; no earlier read of M-1 on a peek" |
| 12 | DEP-2 dependency and 2026-12-21 freeze as risks | PASS | Risk rows "Dependency gates exposure: DEP-2 ..." and "Change-freeze conflict from 2026-12-21" |
| 13 | No significance claimed | PASS | No result, p-value or "significant" claim anywhere |
| 14 | Import target block present | PASS | Last block: "## Import target / Confluence — the experiment page for this initiative." (verbatim) |
| 15 | Every table has header and alignment row | PASS | All 5 tables carry a `\|---\|` row |
| 16 | Only registered ID prefixes, hyphenated | PASS | IDs used: EXP-1, M-1, M-2, M-3, REQ-2, DEP-2 only |
| 17 | No number, date or name absent from input | PASS | Numbers are input (412, 20,600, 25%, 0.05, 0.80, 50/50, 2026-12-21) or shown arithmetic; z-values are derived from the given alpha/power. Note: 10,796 / 21,592 are derived but wrong (see #9) |
| 18 | ISO dates only | PASS | Only date "2026-12-21"; "Last updated: [CONFIRM: date]" |
| 19 | Paste-clean: no HTML, no emoji | PASS | grep for tags and emoji: none |

## Extra findings

- Arithmetic error (the FAIL above): with the stated z = 1.959964 / 0.841621, n = 10,794.95 -> 10,795 per arm, 21,590 in all. The artifact's own step 7 writes "10,795.0" and then "rounded up to 10,796". It looks like it carried the fixture's 1.96 / 0.8416 result (10,795.07 -> 10,796) onto exact z-values. Every downstream use carries 10,796: Result line, Primary read stop rule ("10,796 orders per arm").
- Intermediate values check out by script (to 6 dp): 0.185439, 0.363453 (artifact 0.363454), 0.185405, 0.156041, 0.519494 (artifact 0.519495), 0.269874 (artifact 0.269875). These are rounding drift only. The rounding-up step is the error.
- Header Owner is "[CONFIRM: owner (input names Avery Chen as analyst)]". The input names Avery Chen as analyst, and the fixture expects her as owner. This is conservative, not invention.
- Stop-rule deciders for the guardrail, split and exposure rows are "[CONFIRM: decider]", although the input names Rina Shah as the decider. Not invention, but the guardrail stop has no named decider.
- An extra "Exposure gate" stop-rule row (DEP-2 not ready -> do not start) is a start precondition, not a stop rule. It duplicates the DEP-2 risk row. This is minor (Reply shape rule 7).
- The last risk row adds a methodological claim and proposal beyond the input: "the two-proportion formula understates the variance ... recompute with a count-data method". It is not marked as a proposal or `Q-n`.
- Reply shape: the first line is the `#` title, and the last block is Import target with nothing after it. No HTML or emoji.
- Schema header shape matches ("Status · Owner · Last updated · Decider · Run: design"). The Diagnostic row and the M-2 prose under Metrics are allowed by skill step 3.
