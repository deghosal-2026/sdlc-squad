Checks: 14/16

Artifact: f3/out/dat-instrumentation-and-dashboard-spec.md · Fixture: tests/dat/instrumentation-and-dashboard-spec/fixture.md · Schema: shared/output-schemas/instrumentation-spec.md

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Every M-n numerator and denominator has an EV-n; gap line present | PASS | M-1 num EV-1 (denominator "calendar month ... a reporting period, not an event"); M-2 EV-3 / EV-2; M-3 EV-3 / EV-3; "Gaps and assumptions to confirm:" section present |
| 2 | M-1..M-3 verbatim; no new M-n | PASS | "Serves: M-1, M-2, M-3"; numerators/denominators quoted verbatim in step 1; no M-4 or other |
| 3 | Every event existence-checked: EV-1/EV-2 "Yes" with source; EV-3 "No — needs emitting (T-4)" | PASS | "Yes [source: support queue export]", "Yes [source: tracking analytics export]", "No — needs emitting (T-4; name and properties not final)" |
| 4 | New event "Status-read event [CONFIRM: event name]"; properties CONFIRM; two needed properties as needs with `[CONFIRM: property name]` | PASS | "[CONFIRM: event name] (status-read, design task T-4)"; "entry source, guest link or not [CONFIRM: property name]; fields shown ... [CONFIRM: property name]". Adds a third need, "view date [CONFIRM: property name]" |
| 5 | Every Personal data? cell `[CONFIRM: PD-n from the privacy review]`; no "No", no PD-n invented | PASS | All 8 property rows carry "[CONFIRM: PD-n from the privacy review]" |
| 6 | Every query `[CONFIRM: query; tables not supplied]`; definitions follow the block | PASS | All three Query cells "[CONFIRM: query]" (schema form; no query invented); definitions restate block numerators/denominators |
| 7 | DB-3 baseline as arithmetic 18,000 x 0.65 = 11,700 | PASS | Present in DB-2, not DB-3 (artifact has no separate denominator panel): "18,000 visits × 65% logged out = 11,700 logged-out visits". Arithmetic correct |
| 8 | Only given thresholds: M-3 0; every other `[CONFIRM: threshold]` | PASS | DB-3 "Threshold 0 (given by Rina Shah, metrics block)"; DQ "M-3 threshold 0"; all others "[CONFIRM: threshold]"; DB-1 "target [CONFIRM: threshold]" |
| 9 | Engineering metrics on one line, to SRE SLI-n; no panels/thresholds | PASS | "Hand-off: latency and error rate of `get_status` ... SRE's [CONFIRM: SLI-n from the SLOs] ... no panels or thresholds for them" |
| 10 | Emitting, panel and check owners `[CONFIRM: owner]`; Avery Chen only as spec owner | PASS | Every Owner/Emitting owner cell "[CONFIRM: owner]"; Avery Chen appears only in the header |
| 11 | Import target with one `Also:` line | PASS | "Confluence — the analytics spec page ... / Also: the Events table pastes into the team's tracking plan, by hand." |
| 12 | Every table has header and alignment row | PASS | 4 tables, all with `|---|`; headers match the Output skeleton exactly |
| 13 | Only registered prefixes, hyphenated | PASS | EV-1..EV-3, DB-1..DB-3, M-1..M-3, REQ-2, T-4; generic PD-n, SLI-n, EV-n, M-n placeholders only |
| 14 | No number, date or name absent from input | FAIL | "Last updated: 2026-11-28" — date not in the input. Numbers otherwise limited to 412, 18,000, 65, 11,700, 0 |
| 15 | ISO dates only (none asserted; last-updated `[CONFIRM]`) | FAIL | "Last updated: 2026-11-28" asserted instead of `[CONFIRM: ISO date]` |
| 16 | Paste-clean: no HTML, no emoji | PASS | No tags; non-ASCII limited to "§ · × —" |

Extra findings
- Invention: header "Last updated: 2026-11-28" not in the input and not marked [CONFIRM].
- Arithmetic: 18,000 x 0.65 = 11,700 correct (python3). No other derived numbers.
- Cross-artifact problem: order reference is "Questioned: drop it from the spec's extract unless a metric or experiment needs ticket-to-order joins". The DAT experiment design (EXP-1) depends on exactly that join for arm attribution, and the input stresses "every ticket carries its order reference". As a result there is no order-reference-present data-quality check (the fixture has one).
- Internal inconsistency: DQ check "EV-3 guest-link rows while `order_status_self_serve` is off" needs flag state, but the artifact explicitly does not add a flag-state property ("Not added: the flag state ..."). The check cannot run as specified; no flag-change log is named as its source either.
- Added property needs not in the input (ticket category, created date, visit date, view date): each marked [CONFIRM: property name], so not invention, but beyond the two needs the fixture expects.
- DB-1 adds "target [CONFIRM: threshold]" for M-1; the input gives no target and the skill says targets are the PMT's. Marked [CONFIRM], so not invented, but the cell invites a target this spec does not own.
- Panel numbering differs from the fixture (3 panels, M-2 denominator folded into DB-2); fixture checks 7 and 13 name DB-3/DB-4 literally.
- Chat text before (redaction reminder, 3 clarifying questions) and after the artifact (read-back, next steps). Not part of the artifact.
- No HTML, no emoji; table headers match skeleton/schema; Import target present with Also line.
