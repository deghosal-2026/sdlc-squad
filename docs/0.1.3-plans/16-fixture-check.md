# 16 — Independent check of the 20 rebuilt fixtures (2026-11-28)

> **Status:** **all blocking and should-fix items fixed** (2026-11-28); see §Second check
> below. Original note: The canonical page
> ([14](14-canonical-story.md)) was updated 2026-11-28 with the missing facts and a consistent
> story: US-1 carries over, the standup blocker is DEP-2, there is a launch-week re-plan, and
> a Squad evidence section. Next step: correct the fixtures below against it, gate,
> recompute sums, commit F4.

The checker recomputed every sum, weekday and working-day age in python3: **no arithmetic
errors**. Every table header matches its Output skeleton, and every table has an alignment
row and a constant column count.

## Blocking (fix before the F4 commit)

1. `tpm/release-readiness-check` L37: the sign-offs-required list. **Now on the canonical
   page.**
2. `sdm/scope-cut-and-tradeoffs` L12: the PMT value order. **Now on the canonical page**,
   which also renames the scenario to the launch-week re-plan and leaves Q-1's owner as
   `[CONFIRM]` as of 2026-12-14. The fixture must follow.
3. `sdm/sprint-retro`:
   - L3-4: delete the false "fixture-local" preamble.
   - L17-25: use the canonical done-ticket export.
   - L24: US-1 (ORD-110) is **in review and carried**, not done. Sprint 14 done is 7.0 of
     15.0, 1 of 4 reopened, ORD-110 carried. Recompute.
4. `sdm/standup-execution`:
   - The blocker is **DEP-2** (Notifications, Lee Park) since 2026-12-09, escalated to Sam
     Ortiz. It is not DEP-1, which conflicts with MS-1 being done on 2026-12-04.
   - Use the canonical board (A / C / E / D, ORD keys) and delete the false preamble.
   - Ages stay 3 and 1 working days.
5. `sdm/operational-health-review`:
   - Delete the false preamble.
   - Use the canonical ops evidence. The bug cluster becomes "duplicate status emails"
     (cost not counted, ranked last); review turnaround is 26 / 4 / 30 / 8 h, median 17 h.
6. `sde/technical-design-and-breakdown` L94: add "Rollback does not undo status emails already
   sent" to the input. Check 133 becomes "matches canonical §Rollback verbatim".
7. `sde/generate-test-ideas-and-cases` L60: add the DEP-2 row to the input, or drop the line.

## Should-fix

- `pmt/customer-discovery`:
  - TH-2's signal holds only if P-5's episode is confirmed. Write it as `[CONFIRM: P-5
    verbatim]`.
  - TH-1 gets "(P-5 episode [CONFIRM])".
- `pmt/define-success-metrics`:
  - "Metric owner Rina Shah" is now on the canonical page; keep it.
  - Event properties become `[CONFIRM]`.
  - Name the event "status-read event [CONFIRM: event name]".
- `tpm/risk-raid`:
  - "Status open" is now on the canonical page.
  - Restore the backticks in the rollback text.
  - Reword I-1's impact.
- `tpm/program-status-review`:
  - Cite R-2's evidence as "[review 2026-12-04]".
  - R-1's cell reads "closed", not "Green (closed)", or align the check.
- `tpm/release-readiness-check`:
  - Copy the rollback verbatim (backticks, bold "not").
  - Add DEP-2 / MS-3 at risk to the input.
  - Monitoring owner becomes `[CONFIRM]`.
- `sde/deploy-plan-and-release`: put M-3 threshold 0 (Rina Shah) in the input and cite it in
  the triggers.
- `sde/design-and-code-reviews`:
  - "Description a stranger can follow" becomes **no** (no why, no commands).
  - Add finding 4: test files are absent from the diff paths.
  - The PRD owner becomes `[CONFIRM]`.
- All 19 fixtures other than pr-plan: add the universal check "paste-clean: no HTML, no
  emoji".

## Nits (optional)

- Survey: "segmenting question" instead of "screener"; flag the "last month" recall window.
- PRD fixture: cite TH-1 and TH-2.
- Skill vs schema wording: "for the initiative" vs "for this initiative".
- Roadmap: note that R-1's signal date has passed.
- PR plan: mark T-1 and T-5 "(not in this PR)".
- Fence convention: the PMT fixtures use ```markdown, the others don't. Pick one.

## Second check (2026-11-28, after the fixes)

A fresh checker, given the files and not the editors' reports, re-read all 20 fixtures with
the canonical page. Result: every blocking and should-fix item above is closed; all
arithmetic, weekdays and working-day ages recompute; no cross-fixture contradiction; no
blocking item. Six should-fix items were found and fixed before the F4 commit:

1. Standup: "A" as owner of the DEP-2 blocker was inferred from the assignee; now
   `[CONFIRM: blocker owner]`. The malformed `[slot: CONFIRM]` tag is corrected.
2. Success metrics: the status-read event's trigger was not in the input; now
   `[CONFIRM: trigger]`. M-2's source names the event as numerator and the analytics export
   as denominator.
3. PRD: TH-1, TH-2 and QT-1…QT-4 come from the discovery fixture; the canonical page now
   records this under "Derived IDs (PMT)".
4. Deploy: the pasted TC-6 row had turned `[CONFIRM: flag-off behavior]` into "prior
   behavior", and FM-1 was paraphrased. Both are now copied verbatim from their sources.
5. Design review: the file:line check now exempts finding 4 (absent tests).
6. Roadmap: the critical path asserted an MS-2 → MS-3 edge no input gives; it is now
   `[CONFIRM]`.

Open nits, left for the F3 re-runs or later: Q-n and P-n reused per artifact (allowed by the
registry, reads as a collision); MS-1 "Green" next to "met, closed" in the status review;
DEP-1's 3 days of slack are calendar days (1 working day), unit unstated; the launch-week
wanted list omits ORD-110 / US-1; "for the initiative" vs "for this initiative" is a
skill/schema wording mismatch, not a fixture fix.
