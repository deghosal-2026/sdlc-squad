# Check: pmt/define-success-metrics

Checks: 16/16

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Restates G-1 as the outcome served | PASS | "Outcome served: **G-1** cut order-status tickets from 412/month (target not agreed: [CONFIRM: target])" |
| 2 | M-1 north star, denominator, baseline 412 sourced, target [CONFIRM] | PASS | "M-1 \| north star \| ... \| "where is my order" tickets / calendar month \| 412 (last month) [source: support queue export] \| [CONFIRM: target]" |
| 3 | M-2 relationship to M-1, denominator, baseline not invented | PASS | "supporting (adoption: status reads served by self-serve explain the change in M-1) \| ... status-read events / order-tracking page visits \| [CONFIRM: baseline]" |
| 4 | M-3 threshold 0 as given by Rina Shah | PASS | "0 [source: Rina Shah]" |
| 5 | Metric owners Rina Shah; emitting owners and decider [CONFIRM: owner] | PASS | Owner column "Rina Shah" x3; every Emitting owner and Decider is "[CONFIRM: owner]" |
| 6 | Engineering guardrails on one line, no thresholds, no M-n | PASS | "Engineering guardrails for the design's §Observability: status lookup latency, status lookup error rate." |
| 7 | Every event existence-checked; emitting owners person or [CONFIRM] | PASS | "Yes [source: support queue export]", "Yes [source: tracking analytics export]", "No — needs emitting" |
| 8 | New event named "status-read event [CONFIRM: event name]"; properties [CONFIRM] | PASS | "status-read event [CONFIRM: final event name]"; "[CONFIRM: properties, including authentication state and whether personal data was shown]" (wording differs; the rule holds) |
| 9 | Decision rule: review date [CONFIRM], target, action, decider [CONFIRM] | PASS | "[CONFIRM: review date] \| If M-1 has not moved ≥ [CONFIRM: target] from the 412/month baseline ... → hold `order_status_self_serve` ... \| [CONFIRM: owner]" |
| 10 | No release date, no MS-n asserted | PASS | "Milestones: [CONFIRM: MS-n from the program roadmap]" |
| 11 | Import target block present | PASS | "Confluence — the PRD page, as its §Rollout & metrics section." (verbatim) |
| 12 | Every table has header and alignment row | PASS | 3 tables, all with alignment rows |
| 13 | Only registered prefixes (G-1, REQ-2, M-1..M-3) | PASS | Only G-1, REQ-2, M-1..M-3, plus MS-n inside a [CONFIRM] |
| 14 | No number, date or name absent from the input | PASS | 412, 0, Rina Shah from input; also "65% of visits logged out" (in the input, though the check text says only 412 and 0 should appear) |
| 15 | ISO dates only (none asserted) | PASS | No dates; review dates are [CONFIRM] |
| 16 | Paste-clean | PASS | Scan: no HTML, no emoji |

## Extra findings

- M-3 Source is "status-read event (new)", but the input names no source for M-3 (the expected artifact has [CONFIRM: source]). This assumes the new event will record whether personal data was shown, a mild invention.
- The decision rule adds a "widen" branch: "if it has moved and M-3 has stayed at 0 → widen `order_status_self_serve`". The skill allows widen as an action, so this is not a violation.
- The second rule's Review date cell is "Any time after `order_status_self_serve` is turned on", where the skeleton expects a date or [CONFIRM]. Acceptable for a guardrail breach rule.
- Arithmetic, headers, Reply shape: no issues.
