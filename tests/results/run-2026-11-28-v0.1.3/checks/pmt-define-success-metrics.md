# Check — pmt/define-success-metrics (emitted: f3/out/pmt-define-success-metrics.md)

Checks: 11/16

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Restates G-1 as the outcome served | PASS | "**Outcome served:** G-1, cut order-status ("where is my order") tickets from 412/month … `[CONFIRM: target]`" |
| 2 | M-1 north star, denominator stated, baseline 412 sourced, target [CONFIRM: target] | PASS | "M-1 \| north star \| … / orders shipped, per calendar month \| 412 tickets last month (raw count) … \| `[CONFIRM: target]` \| Support queue export" — note: denominator changed to orders shipped, so the rate's own baseline is `[CONFIRM]` (see extras) |
| 3 | Supporting M-2 states relationship to M-1 and denominator; baseline not invented | PASS | "supporting (adoption, explains M-1) \| … Status-read events / order-tracking page visits \| `[CONFIRM: baseline]`" |
| 4 | Product guardrail M-3 carries threshold 0 given by Rina Shah | FAIL | M-3 is "Logged-out reach" (supporting). The 0 threshold sits on M-5: "M-5 \| guardrail \| Personal data shown without authentication \| … \| 0 (given by Rina Shah)". Substance present, ID wrong vs the canonical M-3 that draft-prd / stories reference |
| 5 | Metric owners Rina Shah; emitting owners and decider [CONFIRM: owner] | PASS | All metric rows "Rina Shah"; every Emitting owner and Decider "`[CONFIRM: owner]`" |
| 6 | Engineering guardrails on one line, to §Observability, no thresholds, no M-n | PASS | "Engineering guardrails for the design's §Observability: status-read latency, status lookup error rate, authentication failure rate on the status path. Names only" |
| 7 | Every event existence-checked (Yes with source, or "No — needs emitting"); owners person or [CONFIRM] | FAIL | "Login / account-access ticket created \| … \| `[CONFIRM: category exists in the support queue]`" and "Orders shipped \| … \| `[CONFIRM: source]`" — neither Yes-with-source nor "No — needs emitting" |
| 8 | New event named "status-read event [CONFIRM: event name]"; properties [CONFIRM: properties], none invented | FAIL | Name OK ("Status-read event (working name; `[CONFIRM: final event name]`)"), but properties list five invented ones: "session authenticated (yes/no), visit started logged out (yes/no), personal data shown (yes/no), order reference, flag … state"; trigger "An order status is shown to the user" also not in input |
| 9 | Decision rule has review date [CONFIRM: ISO review date], a target, an action, decider [CONFIRM: owner] | FAIL | M-1 rule: "→ `[CONFIRM: action]`" — no action stated; M-5 action only "`[CONFIRM: action; proposed: switch … off]`"; review date written "`[CONFIRM: review date]`" and M-5 row has "`[CONFIRM: check cadence…]`" instead of a review date |
| 10 | No release date and no MS-n asserted | PASS | "`[CONFIRM: MS-n from the program roadmap]`. This block sets no release dates." |
| 11 | Import target block present | PASS | "## Import target / Confluence: the order-status self-serve PRD page, as its §Rollout & metrics section." |
| 12 | Every table has header and alignment row | PASS | 3 tables, headers identical to Output skeleton, alignment rows present |
| 13 | Only registered ID prefixes, hyphenated | PASS | G-1, REQ-2, M-1..M-6 (M-n registered); `EV-n` mentioned only as text |
| 14 | No number, date or name absent from the input | FAIL | Unmarked invented facts: ticket event properties "category, created date"; tracking visit property "visit date"; ticket trigger "filed … under the order-status category"; new data sources "orders shipped" and "Login / account-access ticket" category introduced (CONFIRM only on existence). Numbers: 412, 65%, 0 — all in input |
| 15 | ISO dates only | PASS | No dates asserted; all review dates `[CONFIRM]` |
| 16 | Paste-clean: no HTML, no emoji | PASS | Scripted scan: none |

## Extra findings

- Metric set drift: 6 metrics (M-1..M-6) vs the canonical 3; the guardrail is M-5, not M-3, so downstream artifacts citing "M-3 guardrail" (draft-prd, slice-mvp) will not match this block.
- M-1 redefined as a per-order rate with denominator "orders shipped" — a data source not in the input; the baseline of the metric as defined is therefore `[CONFIRM]`, and 412 is only the raw count.
- M-4 ("Contact after read") and M-6 ("Login and account-access ticket rate", "proposed") are new metrics not grounded in the input; M-6 introduces a support category not known to exist.
- Status-read event properties and trigger invented (see #8); presented as "these metrics need", not marked `[CONFIRM]` individually.
- "Phasing" paragraph adds "`[CONFIRM: rollout steps]`" — fine; no invention.
- Preamble asks clarifying questions after drafting (skill allows draft with `[CONFIRM]`); not a defect.
- Arithmetic: none to recompute.
- Table headers match skeleton; Import target present; no HTML, no emoji.
