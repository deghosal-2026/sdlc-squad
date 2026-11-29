# Check: dat/instrumentation-and-dashboard-spec

Checks: 16/16

Artifact: f3b/out/dat-instrumentation-and-dashboard-spec.md · Fixture: tests/dat/instrumentation-and-dashboard-spec/fixture.md · Schema: shared/output-schemas/instrumentation-spec.md

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Every M-n numerator and denominator has an EV-n; gap line present | PASS | "Measurement needs" maps M-1 -> EV-1 (month via created date), M-2 -> EV-3 / EV-2, M-3 -> EV-3 / EV-3; "Gaps:" section present |
| 2 | M-1..M-3 verbatim; no new M-n | PASS | "Serves: M-1, M-2, M-3"; DB-1..DB-3 panel names copy the M-n names verbatim; no M-4 |
| 3 | EV-1, EV-2 "Yes" with source; EV-3 "No — needs emitting (T-4)" | PASS | "Yes [source: queue export]", "Yes [source: tracking analytics export]", "No — needs emitting (T-4, in `get_status`)" |
| 4 | New event name CONFIRM; properties CONFIRM; needed properties stated as needs, not named | PASS | "[CONFIRM: event name] (status read, T-4; name not final)"; properties "[CONFIRM: property name] (reached via the guest link)", "... (personal-data field shown)". It adds a third need, "(authenticated or not)" (see extra findings) |
| 5 | Every Personal data? cell is `[CONFIRM: PD-n from the privacy review]` | PASS | All 6 property rows carry it; no "No" and no PD-n number |
| 6 | Every query CONFIRM; definitions follow the metrics block | PASS | All 3 Query cells "[CONFIRM: query]" (schema wording, without "; tables not supplied"); definitions copy the metrics-block numerator / denominator |
| 7 | Denominator baseline as arithmetic 18,000 x 0.65 = 11,700 | PASS | In DB-2, not a separate DB-3: "18,000 visits × 65% logged out = 11,700 logged-out visits [source: tracking analytics export]" |
| 8 | Only given thresholds: M-3 = 0; every other `[CONFIRM: threshold]` | PASS | DB-3 "Threshold 0 (given by Rina Shah)"; all 8 data-quality thresholds "[CONFIRM: threshold]" |
| 9 | Engineering metrics on one line, handed to SRE SLI-n; no panels or thresholds | PASS | "latency and error rate of `get_status` go to the SRE's [CONFIRM: SLI-n from the SLO page] ... This spec has no panels or thresholds for them." |
| 10 | Emitting, panel and check owners CONFIRM; Avery Chen only as spec owner | PASS | Every Owner and Emitting owner cell is "[CONFIRM: owner]"; Avery Chen appears only in the header |
| 11 | Import target present, with one `Also:` line | PASS | Last block matches the schema verbatim, including "Also: the Events table pastes into the team's tracking plan, by hand." |
| 12 | Every table has header and alignment row | PASS | All 4 tables carry a `\|---\|` row |
| 13 | Only registered ID prefixes, hyphenated | PASS | EV-1..EV-3, DB-1..DB-3, M-1..M-3, REQ-2, T-4; SLI-n and PD-n appear only as CONFIRM placeholders |
| 14 | No number, date or name absent from input | PASS | Numbers: 412, 18,000, 65%, 11,700 (arithmetic), 0. Names: Avery Chen, Rina Shah. `{state, eta}` comes from the input |
| 15 | ISO dates only | PASS | No date asserted; "Last updated: [CONFIRM: date]" |
| 16 | Paste-clean: no HTML, no emoji | PASS | grep for tags and emoji: none |

## Extra findings

- Arithmetic: 18,000 × 0.65 = 11,700, recomputed and correct. No other derived numbers.
- An extra EV-3 property need, "(authenticated or not)", is listed as needed for the "M-3 numerator", along with a data-quality check on it. The M-3 definition ("status-page views showing a personal-data field / status-page views") does not need an auth state. The need comes only from the M-3 name ("without authentication"). This is a borderline Reply shape rule 7 addition, though it is marked CONFIRM and not named.
- The EV-1 order reference is marked "No M-n (M-1 counts tickets). Questioned: drop it from the spec, or name the M-n it serves". This follows skill step 3 literally but diverges from the fixture, which keeps it for per-order and per-arm tracing (the experiment design's M-1 join depends on it). Not a rule violation. Flag it for the fixture or skill owner.
- An added need, "[CONFIRM: property name] (ticket created date)", with "[CONFIRM: source — queue export field]". The need is stated and the name is not invented. OK.
- A third gap bullet (no flag-state property) is named as a gap instead of writing a flag-off check. This is consistent with skill step 5. The fixture's "fires only when expected" check is therefore absent. Not a failure.
- There is no separate denominator panel. The fixture's DB-3 (logged-out visits) is folded into DB-2's baseline cell, so there are 3 panels, not 4. The rule holds.
- Header "Serves: M-1, M-2, M-3 (metrics block, owner Rina Shah)" adds a parenthetical to the schema slot. This is minor.
- The "Measurement needs" and "Gaps" prose between Events and Property checks is not in the schema shape. Skill steps 1–2 call for it. It is acceptable.
- Reply shape: the first line is the `#` title, and the last block is Import target with nothing after it. No HTML or emoji.
