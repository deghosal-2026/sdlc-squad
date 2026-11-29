# Independent grade 1: run-2026-11-29-v0.1.3-full-haiku

Rules applied:

- Strict grading against each fixture's Checks. A skill's verdict is `fail` if any check fails.
- First run mode only. Skipped: customer-discovery Run B checks and survey Run B checks. The design-experiment fixture covers the design run only.
- In both skipped cases the artifact also contains the second run (one reply, two artifacts). The fixture's `## Input` section holds both runs, so this may come from how the packet was built (not verified). It breaks the skills' "one artifact per run". Invented facts found there are reported but not scored.
- A stamp on the second non-blank line counts as "second line".

| Skill | Checks passed | Checks total | Verdict |
|---|---|---|---|
| dat/design-experiment-and-readback | 15 | 21 | fail |
| dat/instrumentation-and-dashboard-spec | 16 | 18 | fail |
| pmt/customer-discovery-and-synthesis | 11 | 14 | fail |
| pmt/define-success-metrics | 13 | 18 | fail |
| pmt/draft-prd | 21 | 21 | pass |
| pmt/prioritize-asks | 18 | 19 | fail |
| pmt/slice-mvp-and-stories | 17 | 17 | pass |
| pmt/survey-design | 12 | 15 | fail |
| sde/deploy-plan-and-release | 16 | 19 | fail |
| sde/design-and-code-reviews | 13 | 18 | fail |
| **Total** | **152** | **180** | 2 pass, 8 fail |

## dat/design-experiment-and-readback

Arithmetic verified. 412 / 20,600 = 0.020. With the stated z-values 1.96 and 0.84, n = 10,782.7, so 10,783 per arm and 21,566 total. This is correct for those inputs (exact z gives 10,795). 21,566 / 686.67 = 31.4 days. 2026-11-29 to 2026-12-21 is 22 days.

Failed checks:

- M-2 diagnostic, treatment only, not compared: the row is labeled "Diagnostic" but never says treatment only or not compared. It says "role not stated in the input [CONFIRM: PMT to confirm M-2 role]".
- Baseline counts the 412 tickets as distinct orders, with `[CONFIRM: distinct orders among the 412 tickets]`: neither the statement nor the marker appears. Nearest is "[CONFIRM: outcome definition, one ticket per order at most or a count]".
- Arithmetic, including duration = n / 10,300 months: duration is given in days instead, "about 687 per day over an assumed 30-day month ... about 31.4 days, so 32 days". The attribution window is not added to the duration.
- Handoff lists every `[CONFIRM]` verbatim: missing or reworded items include "[CONFIRM: start date; December order volume; freeze exception or shortened read]" (the freeze exception is dropped), "[CONFIRM: eligibility; the input gives the decision ...]" and "[CONFIRM: randomize by order or by customer, to limit spillover between a customer's orders]".
- No number or date absent from the input: "assumed 30-day month", "32 days", "22 days after 2026-11-29", "about 15,100 orders".
- ISO dates only 2026-12-21: also asserts 2026-11-29.

Invented facts and errors:

- Today's date is used as the experiment start: "The change freeze from 2026-12-21 falls 22 days after 2026-11-29", then "The planned n cannot complete before the freeze at last month's rate". The input says the start date was not supplied.
- The 30-day month.
- The hypothesis turns the smallest effect worth acting on into a predicted effect: "will fall by 25% relative, from 0.020 to 0.015 per order".

## dat/instrumentation-and-dashboard-spec

Arithmetic verified: 18,000 x 0.65 = 11,700.

Failed checks:

- New event is "Status-read event [CONFIRM: event name]" with `[CONFIRM: properties]`: the artifact has "[CONFIRM: event name] (design T-4, emitted in `get_status`)", drops the name "status-read event", and lists "response fields `state`, `eta`" as event properties although the input says the event's properties are not final.
- DB-3 baseline shown as arithmetic: DB-3 is the M-3 panel with "Threshold 0". The 11,700 arithmetic sits in DB-2, labeled "Arithmetic, not a baseline".

Invented facts and errors:

- The Property checks Source for the guest-link flag is "Design T-4 (not final)". The input never says T-4 carries a guest-link property.
- EV-2 fires only on "a visit by a logged-out visitor", yet its logged-in property "splits the logged-out denominator". The export records both states.

## pmt/customer-discovery-and-synthesis (guide run)

Failed checks:

- Interviewees as P-1 to P-5: the guide never uses any P-n. It says only "Target: five interviews".
- Handoff lists every `[CONFIRM]` (this check appears twice, under Run A and Both runs, so it counts as two fails): the Screening table has "Queue export joined to account status [CONFIRM: source]", and the guide's Open list has no `[CONFIRM: source]`.

Borderline, passed: "Tell me about the last time you looked up an order while not signed in" and "... clicked a link in a shipping email" presuppose the episode and steer toward the hypothesis.

Invented facts:

- Guide: a "Churned customer" screening segment and an "internal-account flag" are not in the input (both marked CONFIRM).
- Synthesis (out of scope, serious): TH-3 is given "2 of 5 (interview 2 of 5)" and QT-4 is tagged to it. QT-4 ("I called because the page showed nothing without an account.") says nothing about a tracking number or avoiding chat. The input's mention tally has no such theme. The same row says "only P-4 describes a concrete past episode".

## pmt/define-success-metrics

Failed checks:

- M-1 denominator stated, baseline 412 [source: queue export]: the denominator is "[CONFIRM: denominator], per month", and the baseline "412 tickets last month" carries no source tag in that cell.
- M-2 states its relationship to M-1: "relationship to M-1: [CONFIRM: relationship to M-1]".
- Engineering guardrails named: "Engineering guardrails for the design's §Observability: [CONFIRM: engineering guardrails]."
- Every event existence-checked: only the status-read event is listed. The queue ticket and tracking-visit events behind M-1 and M-2 are missing.
- Only numbers are 412 and 0: M-2 carries "65%" as a baseline.

Invented facts and errors:

- M-2 "Logged-out share of order-tracking page visits" is a metric the input does not define. It restates a current-state figure as a supporting metric with a target slot.
- M-3 is redefined as "Order-status views showing personal data while logged out".

## pmt/draft-prd

No failed checks. No invented facts found. Minor points:

- TH-1 and TH-2 lose their "signal" labels.
- The artifact writes `[CONFIRM: archive window]` and `[CONFIRM: reviewers]` where the checks write `archive cutoff` and `names`. Accepted as the same placeholder.

## pmt/prioritize-asks

Arithmetic verified: 412 x 3 = 1,236; 10 x 3 = 30; 1,236 x 2 x 0.8 = 1,977.6; 30 x 1 x 0.5 = 15.

Failed check:

- Handoff: Open lists "[CONFIRM: reach per quarter] for ASK-4", a marker that appears nowhere else in the artifact. Carries also names only ASK-1.

Other points:

- "Sales to supply reach per quarter" assigns a next step the input does not assign.
- "Out-of-order trade-offs: none stated in the pile" is followed at once by a trade-off.

## pmt/slice-mvp-and-stories

No failed checks. No invented numbers, dates or names. Quality problems the checks do not catch:

- The Order line gives no reason: "The input gives no risk ranking, so the reason is [CONFIRM: risk order]". Skill step 3 requires ordering by risk and value.
- The pasted roadmap facts "blocks MS-2" and "blocks MS-3" are dropped. Blocks reads "[CONFIRM: US-n]" and every story's Dependencies reads "[CONFIRM: which DEP-n this story needs]".
- "Customers contact support to learn an order's status" is an inference not stated in this input.

## pmt/survey-design (instrument run)

Failed checks:

- Expected n `[CONFIRM: n]`: "Expected n: 600 invited" treats invitations as the expected n.
- Open end's SQ-n is `[CONFIRM]`, nothing minted beyond the input: the artifact mints "SQ-3".
- Handoff lists every `[CONFIRM]`: missing "[CONFIRM: audience for the 600 invites]", "[CONFIRM: invitation channel]", "[CONFIRM: expected response rate]", "[CONFIRM: whether churned customers are in the invite list]", the SQ-2 wording and endpoint markers, and the SQ-3 prompt marker. Some are only summarized as Q-n.

Borderline, passed: the missing-data rule is "[CONFIRM: missing-data rule]. Proposed default: ...".

Invented facts: the SQ-3 ID, also carried into the out-of-scope read-back. Read-back percentages (60%, 44%) are correct arithmetic.

## sde/deploy-plan-and-release

Failed checks:

- FM-2 trigger cites M-3 with threshold 0: the FM-2 row reads "Response-field check log | FM-2 | [CONFIRM: threshold]". M-3 sits in a separate row with "[CONFIRM: FM-n for M-3] (FM-2 is the nearest match; not stated)".
- Handoff lists every `[CONFIRM]`: missing "[CONFIRM: verification]", "[CONFIRM: stage at which DEP-1 must be green]", "[CONFIRM: who can flip the flag at 2am]", "[CONFIRM: named executor]" and "[CONFIRM: flag platform]", among others. It adds markers absent from the body: "[CONFIRM: FM-4]" and "[CONFIRM: DEP-2 status]".
- No number or name absent from the input: "[CONFIRM: FM-4] (not supplied; numbering skips from FM-3 to FM-5)".

Invented facts and errors:

- An FM-4 gap is raised as an open item.
- DEP-2 status is listed as open although the input gives "not-started".
- TC-7 (apply, then reverse the migration) is listed in the smoke table. Run as a smoke check on a live target, it would reverse the schema the release needs.

## sde/design-and-code-reviews

Failed checks:

- PRD owner is `[CONFIRM]`: the artifact has no PRD owner marker at all, and finding 2 does not say who must answer the cutoff.
- Every confusion is a finding; no invented TC-n: the flag doubt stays in the gate table ("[CONFIRM: flag wiring]") and no finding asks whether the guest path is reachable once this PR deploys, before the PR 3 flag exists. Finding 3 also brings in TC-6 and TC-7.
- Verdict matches findings, turnaround `[CONFIRM]`: the Verdict line has no turnaround. The marker appears only in Handoff.
- Handoff: Open lists "[CONFIRM: cache name]" and "[CONFIRM: turnaround norm]", which are not in the body, adds free-text items, and omits the bare "[CONFIRM]" for the commands.
- No number or name absent from the input: "The verification list skips TC-6 and TC-7 with no reason given." Neither ID is in this input.

Invented facts and errors:

- TC-6 and TC-7, raised inside a blocking finding as skipped tests.
- Finding 1 asks the author to "cite the REQ-2 decision that allows an unauthenticated read". REQ-1 in the input requires status without login.

Borderline, passed: the description gate is "no" as required, but the artifact says the why is present ("why (REQ-1, REQ-2)") while the fixture says there is none.

## Checks that look wrong or weak

- pmt/draft-prd: the expected artifact has only REQ-1 and REQ-2 and puts the archived message in EC-1. Skill step 8 says "One `REQ-n` per need the input lists", and the input lists three needs. The artifact's REQ-3 follows the skill; the fixture's expected artifact does not. The Checks wording did not force a fail.
- pmt/define-success-metrics: the expected M-2 definition and the M-1 "calendar month" denominator are not in this fixture's Input. A model cannot derive that M-2 from the paste. The parenthetical "the only numbers are 412 and 0" also bars 65%, which the Input does carry.
- dat/instrumentation-and-dashboard-spec: "DB-3 baseline" fixes a four-panel layout. The skill says "One `DB-n` per metric view" and does not require a separate denominator panel.
- pmt/prioritize-asks: the check and step 6 require "final rank pending effort", while the skill's Output skeleton says "Ranking status: final / pending effort". The artifact followed the skeleton and was passed.
- pmt/slice-mvp-and-stories: no check requires the Order line to state a risk or value reason, or the roadmap's Blocks values to survive.
- sde/design-and-code-reviews: "PRD owner is `[CONFIRM]`" assumes the review mentions a PRD owner. No skill step requires it. The fixture also refers to "finding (4)" by number.
- pmt/customer-discovery-and-synthesis: the Handoff check is listed twice (Run A and Both runs), so one defect counts twice. The Input section holds both runs.
