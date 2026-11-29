# Grade 3 — run-2026-11-29-v0.1.3-full-haiku

Independent grading of ten artifacts against each fixture's `## Checks`. Verdict is PASS only
when every check passes. Only the first run mode was exercised (sre/write-runbook-and-handoff:
runbook; uxd/plan-usability-test: plan). The handoff and read-back modes have no Checks in
these fixtures, so no item was skipped. Where a check names an ID from the expected artifact
(TM-2, Q-7 and the like), it was graded on the matching content in the run's own numbering.

| Skill | Checks passed | Checks total | Verdict |
|---|---|---|---|
| sec/threat-model-and-security-review | 19 | 21 | FAIL |
| sre/define-slos-and-error-budgets | 14 | 17 | FAIL |
| sre/incident-postmortem | 15 | 17 | FAIL |
| sre/write-runbook-and-handoff | 16 | 19 | FAIL |
| tpm/program-roadmap-and-deps | 17 | 19 | FAIL |
| tpm/program-status-review | 17 | 18 | FAIL |
| tpm/release-readiness-check | 17 | 22 | FAIL |
| tpm/risk-raid-and-mitigations | 19 | 20 | FAIL |
| uxd/design-flows-and-specs | 15 | 20 | FAIL |
| uxd/plan-usability-test | 15 | 18 | FAIL |
| Total | 164 | 191 | 0 of 10 PASS |

Arithmetic in the artifacts was re-derived (SLO figures, postmortem intervals, RAID scores,
roadmap slack). All sums are correct for the inputs each artifact chose; the postmortem chose
a different start time from the fixture (below).

## sec/threat-model-and-security-review

Failed checks:

- "TM-3 cites guardrail M-3 with its threshold 0" (the field-leak threat, TM-4 in this run).
  The TM-4 row's Detection is only "FM-2 (response-field check logs any key outside
  `{state, eta}`)". M-3 appears in no threat row, only in the recommendation paragraph.
- Handoff carries IDs verbatim. Evidence: "TM-9, Q-1 to Q-9" (a range, not the IDs).

Judgment calls passed: owner cells read "Checkout contact Dana Ruiz [CONFIRM: owner]" (the
input gives a contact, not an owner), and Q-9's owner is "[CONFIRM: name]".

Invented or overstated:

- Q-6: "given that status links already sit in sent emails". The input gives this only as the
  FM-6 failure condition, and the guest path is not live.
- TM-7: "so personal data enters the request path". The same row says the read scope is not
  stated.
- Recommendation: "M-3 ... is measured only by FM-2's response-field check". The input gives no
  M-3 measurement, and the same sentence says the design does not say it is wired.

## sre/define-slos-and-error-budgets

Failed checks:

- Guest volume `[CONFIRM]`. Evidence: "guest volume is unknown", with no CONFIRM marker and
  none in the Handoff.
- "SLO-2 and SLO-3 targets `[CONFIRM: target]`". Neither SLO exists: "No SLO is minted for
  SLI-2, because the input says 'No latency target yet.'" Skill step 4 says to write
  `[CONFIRM: target]` and mint the SLO.
- M-3 under Not SLOs as a launch guardrail. The entry never calls it a launch guardrail,
  although the input does ("Launch guardrail: M-3"). No rollback trigger is asserted.

Not caught by a check: SLI-3 (freshness) is missing from the SLIs table altogether, although
the input names it as a gap ("No freshness tolerance yet") and the fixture expects it.

Invented facts: none found.

## sre/incident-postmortem

Failed checks:

- Durations. The fixture requires 92, 121 and 165 minutes from 08:40. The artifact gives "93",
  "122", "166" from the 08:39 broker failover. The 29, 47 and 7 rows match.
- The manual purge is always referenced as "ops-health review (Sprint 13) T-1" (owner A).
  Owner A is omitted, and the Handoff says "Sprint 13 T-1 covers the manual purge".

Judgment call passed: the check names T-1 to T-4, the artifact has T-1 to T-3 in the right
columns. The stalled-consumer runbook action item is missing (it survives only inside T-1's
DoD and Q-7).

Invented or wrong: the Summary says "From 08:39 UTC ... the status-cache invalidation consumer
stopped acknowledging messages". The record shows its last acknowledgement at 08:40.

## sre/write-runbook-and-handoff

Failed checks:

- Rollback copied verbatim with the not-undo line. The steps are verbatim, but "It does **not**
  undo: status emails already sent." became "Rollback does not undo status emails already
  sent." (marginal).
- RB-2 order `[CONFIRM: order]` with an open question. The cells are marked, but none of Q-1 to
  Q-13 asks whether purge or restart comes first.
- "RB-2 states that SLI-1 does not see stale reads". RB-2 never mentions SLI-1. It says "the
  route returned no 5xx, so RB-1 did not fire".

Not caught by a check: RB-1 Mitigation lists flag off, reverse migration 0431 and purge cache
as unconditional steps for any 5xx alert. An on-call could reverse a migration for an
unrelated fault. Every "Who can run it" is `[CONFIRM: name]` and RB-1's escalation conditions
are blank, so "no step needs the author" passes only on the placeholder convention.

Invented: "RB-1 did not fire" and "this alert is the signal for that failure". The alert config
is dated 2026-12-17, after INC-1 (2026-12-15); nothing says these alerts existed then.

## tpm/program-roadmap-and-deps

Failed checks:

- R-1's 2026-11-30 signal date noted as passed. The row reads only "No event schema agreed by
  2026-11-30"; neither the lapse nor a schema CONFIRM appears.
- Handoff lists each CONFIRM verbatim. Evidence: "[CONFIRM: mitigation] and [CONFIRM:
  fallback]"; the body says "[CONFIRM: mitigation; none recorded in RAID]" and "[CONFIRM:
  fallback; none recorded in RAID]".

Invented or overstated:

- "Checkout ready date from Dana Ruiz, 2026-11-27" in DEP-1: the input attributes MS-1's target
  to her on that date, not DEP-1's ready date.
- "[CONFIRM: DEP-2 blocks MS-2 or MS-3]" casts doubt on a supplied fact ("DEP-2 ... blocks
  MS-3"), and the Handoff marks it blocking.
- MS-2's owning team is "[CONFIRM: owning team]" although the input points to Notifications.

## tpm/program-status-review

Failed checks:

- R-2's evidence cites both sources. Only "Mitigation owner named (RAID 2026-12-01)"; the
  "mitigation open" fact from the 2026-12-04 review is absent.

Judgment call passed: MS-1's delta reads "no change", which the schema allows, where the check
says "green to green".

Invented or overstated: the Handoff's Open list holds placeholders that are not in the body
("[CONFIRM: DEP-2 start and delivery date]", "[CONFIRM: MS-3 owner]", "[CONFIRM: G-1 target]"),
and omits "[CONFIRM: date]" and "[CONFIRM: owner]". No invented numbers, dates or names.

## tpm/release-readiness-check

Failed checks:

- Recommendation consistent with the blocking gaps. Basis names "the SDE, SRE and SEC
  sign-offs" only. Rina Shah's and Morgan Diaz's required sign-offs are also "No", and the
  blocking data-verification row is not listed.
- MS-3 risk stated with its source. The recommendation says DEP-2 "is not started (needed by
  2026-12-14; no ready date)"; the "as of 2026-12-16" date and Lee Park's note are missing.
- Unnamed SRE and SEC signers among the NO-GO reasons. The reasons never say the signers are
  unnamed (marginal).
- Owners are people or `[CONFIRM: owner]`. The two Migrations rows (Order, Reversibility) have
  "—" (marginal).
- Handoff lists each CONFIRM once, verbatim. "[CONFIRM: name]" appears twice; "[CONFIRM: not
  pasted]" and "[CONFIRM: SLO doc and runbook not pasted]" are missing.

Not caught by a check: the 2026-12-21 change freeze, supplied in the input, appears nowhere.

Invented: TC-6 "Integration; automated [CONFIRM: CI job]". The pasted TC-6 row says nothing
about automation.

## tpm/risk-raid-and-mitigations

Failed checks:

- Owners are people or `[CONFIRM: owner]`. Supplied owners were demoted: "[CONFIRM: owner]
  (mitigation owner: Lee Park)", "[CONFIRM: owner] (mitigation owner: Dana Ruiz)",
  "[CONFIRM: owner] (engineer C, full name not given)". Downstream, a risk with no mitigation
  owner is rated Red.

Not caught by a check:

- A-1 Method reads "Verified by engineer C on staging". The input is a verification due "by
  2026-12-08" in a log dated 2026-12-01; the artifact states it as done (invented status).
- The Handoff leaks the template text "[CONFIRM items, blocking first]:". The fixture has no
  Handoff check although the schema requires the section.
- The "Proposed for the roadmap" line proposes an "Owning team", not a dependency.

## uxd/design-flows-and-specs

Failed checks:

- FL-1 and FL-2, every step a user action. There is no FL-2, and steps "2a. Order is archived"
  and "2b. The order_ref is not recognised" are system conditions.
- Empty state as a `none —` row. Evidence: "ST-5 | ... | Empty | [CONFIRM: empty state]".
- No-login rule cites REQ-1. Evidence: "No login prompt in any state | Brief; REQ-2".
- Trust question cites "23 of 137 (9 + 14)". Q-8 gives "1: 9, 2: 14, of 137 responses" and no
  23 (marginal).
- Handoff carries IDs verbatim. Evidence: "ST-1 to ST-6 · A11Y-1 to A11Y-3".

Invented: states ST-5 (empty) and ST-6 (service failure). The brief names neither, and skill
step 3 says an unnamed state is a Q-n, not an ST-n.

Not caught by a check: A11Y-2 omits ST-1 although the brief says every link and control on the
page.

## uxd/plan-usability-test

Failed checks:

- Each UT tied to an FL-n and ST-n. UT-4 reads "FL-1, FL-2 [CONFIRM: ST-n for this probe]".
- Severity scale `[CONFIRM: severity scale]`. The marker is absent: "the user did not supply
  one, so the kit's three labels apply".
- Handoff lists every CONFIRM. "[CONFIRM: ST-n for this probe]" is missing.

Invented: needed-by dates on Q-1 to Q-7 (2026-12-08 or 2026-12-10) were not supplied. Q-4 sets
pass thresholds as needed by 2026-12-10, after the sessions have run. The expected artifact
itself assigns 2026-12-08 to some questions, so the fixture and the "no invented date" rule
pull against each other.

## Checks that look wrong or conflict with the skill

- All fixtures: "Second line is the stamp", while the expected artifacts put a blank line
  between title and stamp. Graded as the second non-blank line.
- sre/incident-postmortem: durations assume the incident starts at 08:40. Neither the skill nor
  the input defines the start, and 08:39 is defensible.
- uxd/design-flows-and-specs: requiring FL-2 conflicts with skill step 3 ("a branch of a named
  flow stays in that flow"); the brief names one entry point. The "23" is derived, not input.
- Several checks depend on the expected artifact's numbering (sec TM-2/TM-3/TM-7; postmortem
  Q-2 and T-1 to T-4; runbook Q-7; uxd Q-4).
- tpm/program-status-review: "MS-1 green to green" is stricter than the schema, which allows
  "no change".
- tpm/release-readiness-check: "every row marked blocking or not" cannot apply to the Sign-offs
  and Verification tables, whose skeleton has no Blocking column.
- tpm/risk-raid-and-mitigations: no Handoff check, so the leaked template text goes unflagged.
