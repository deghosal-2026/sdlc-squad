Checks: 15/18

Artifact: f3/out/dat-design-experiment-and-readback.md · Fixture: tests/dat/design-experiment-and-readback/fixture.md · Schema: shared/output-schemas/experiment.md

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Fixture states it covers the design run only | N/A | Property of the fixture, not the artifact. Fixture: "covers the **design run** only". Artifact is consistent: "Run: design"; "I have not started the read-back run." |
| 2 | Decision and decider (Rina Shah) stated before any metric | PASS | "## Decision this informs ... Rina Shah (PMT) decides." precedes ## Metrics; header "Decider: Rina Shah" |
| 3 | One hypothesis, EXP-1, citing input evidence (65% logged out) | PASS | "**EXP-1:** ... 65% of order-tracking page visits are logged out (tracking analytics export)" |
| 4 | M-1, M-2, M-3 verbatim; none re-numbered, no new M-n | PASS | Names match the block verbatim; per-order M-1 given as "Proposal for the PMT (Rina Shah), not minted here" |
| 5 | M-2 marked diagnostic (treatment only), not compared between arms | PASS | Role "Diagnostic"; note "Only treatment orders get the guest link ... M-2 cannot differ between arms" |
| 6 | M-3 threshold 0 (Rina Shah); its source stays `[CONFIRM: source]` | FAIL | Threshold 0 present, but Source cell is "Rina Shah" (the threshold's giver), no `[CONFIRM: source]` for the M-3 data source anywhere; no risk row for the undefined M-3 source |
| 7 | Baseline 0.020 counts 412 tickets as 412 distinct orders, says so with CONFIRM | PASS | Stated, but not in the baseline cells: "This treats tickets per order as a proportion, which assumes at most one ... ticket per order ... [CONFIRM: can one order carry more than one ticket in the queue export?]". Baseline cells read "0.020 tickets per order" |
| 8 | Sample size names formula, lists every input with source; no input proposed | PASS | "Formula: two-proportion sample size per arm, two-sided, equal arms"; inputs sourced Queue/order export, Rina Shah, Order export |
| 9 | Arithmetic re-run by script | PASS | Re-run with python3. Artifact uses z = 1.95996 / 0.84162 (fixture used 1.96 / 0.8416), so its figures differ from the fixture's (0.363454 vs 0.363460; n 10,795 vs 10,796; 21,590 vs 21,592). Exact z gives n = 10,794.95 → 10,795, so the result is correct. One last-digit slip in step 3 (see extra findings); result unaffected |
| 10 | Duration as arithmetic on traffic, not a date; start, window, Dec volume `[CONFIRM]` | PASS | "10,795 / 10,300 orders per arm per month = 1.05 months ... In calendar dates: [CONFIRM: start date, December order volume, attribution window]" |
| 11 | Stop rules fixed: guardrail stop at once, primary read once at planned n, no peeking | PASS | "Stop at once: turn `order_status_self_serve` off"; "Read M-1 (tickets per order) once ... No early call on M-1"; Planned analysis "Before that, look only at M-3 and the split" |
| 12 | DEP-2 exposure dependency and 2026-12-21 freeze named as risks | PASS | Risk rows "DEP-2 (email template slot, Notifications) has no ready date" and "Change freeze from 2026-12-21" |
| 13 | No significance claimed | PASS | No test result or p-value; only planned test named |
| 14 | Import target block present | PASS | "## Import target / Confluence — the experiment page for this initiative." |
| 15 | Every table has header and alignment row | PASS | All 5 tables have `|---|` rows; headers match the Output skeleton exactly |
| 16 | Only registered prefixes, hyphenated | PASS | IDs found: EXP-1, M-1, M-2, M-3, REQ-2, DEP-2 only |
| 17 | No number, date or name absent from input | FAIL | "Last updated: 2026-11-28" — date not in the input; fixture expects `[CONFIRM: ISO date]` |
| 18 | ISO dates only (2026-12-21; the rest `[CONFIRM]`) | FAIL | Dates are ISO, but "Last updated: 2026-11-28" is asserted instead of `[CONFIRM]` (same cause as #17) |

Extra findings
- Invention: header "Last updated: 2026-11-28" is not in the input and not marked [CONFIRM].
- Arithmetic: step 3 "1.95996 x 0.185439 = 0.363454" — actual 0.363453 (python3: 0.3634530). This carries into step 6 (0.519495 vs 0.519494) and step 8 "n = 10,795.0"; the exact value is 10,794.91–10,794.95, so "Round up to 10,795" is correct, but "10,795.0" is a rounding artifact presented as exact.
- All other arithmetic checks out: 412/20,600 = 0.020; 0.020 x 0.75 = 0.015; pbar 0.0175; 0.0343875; sqrt 0.185439; 0.0196 + 0.014775 = 0.034375; sqrt 0.185405; 0.84162 x 0.185405 = 0.156041; 0.519495^2 = 0.269875; 10,795 x 2 = 21,590; 20,600 x 0.5 = 10,300; 10,795/10,300 = 1.048 → "1.05".
- Fixture vs artifact divergence: the fixture's expected n (10,796) comes from rounded z values; the artifact's 10,795 is the more exact answer. The fixture's Check 9 lists numbers that only hold for z = 1.96 / 0.8416; if the check is read literally, a correct run with exact z fails it. Consider restating the check as a rule (exact or stated-rounding z, result consistent).
- M-3 Source cell "Rina Shah" names who set the threshold, not where M-3 is measured; no link to dat/instrumentation-and-dashboard-spec (EV-n) for the guardrail source.
- Planned analysis names a two-proportion z-test on "tickets per order", a count rate, not a proportion; the artifact flags this itself with [CONFIRM], which is acceptable, but the baseline cells say "tickets per order" while the test assumes "share of orders".
- No significance claim; no HTML; no emoji (non-ASCII only "·" and "—"). Table headers match skeleton/schema. Import target present.
- Chat text sits before and after the artifact (redaction reminder, open-items list), separated by "---". Not part of the artifact, but a paste would need trimming.
