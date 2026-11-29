# Independent grade 2 — run-2026-11-29-v0.1.3-full-haiku (10 skills)

Graded by reading each artifact against its fixture's Checks; arithmetic re-done by hand. Each of these ten fixtures has a single Input and one run mode, so no Checks item was ignored as belonging to another mode. A skill's verdict is PASS only when every check passes.

| skill | checks passed | checks total | verdict |
|---|---|---|---|
| sde/generate-test-ideas-and-cases | 15 | 17 | FAIL |
| sde/pr-plan-and-rollback-notes | 13 | 15 | FAIL |
| sde/record-decision | 17 | 18 | FAIL |
| sde/technical-design-and-breakdown | 15 | 17 | FAIL |
| sdm/operational-health-review | 14 | 18 | FAIL |
| sdm/scope-cut-and-tradeoffs | 18 | 20 | FAIL |
| sdm/sprint-planning-and-capacity | 14 | 16 | FAIL |
| sdm/sprint-retro | 17 | 21 | FAIL |
| sdm/standup-execution | 14 | 19 | FAIL |
| sec/privacy-review | 17 | 20 | FAIL |
| **Total** | **154** | **181** | 0 of 10 PASS |

## sde/generate-test-ideas-and-cases

Failed checks
- Handoff Open lists every distinct `[CONFIRM]` item: Coverage notes carry a bare marker, "the archived message wording are all [CONFIRM].", which Open does not list. Minor.
- No number, date or name absent from the input: "Staging [CONFIRM: environment]" (TC-10, TC-11, TC-12) and "Staging copy before 0431" (TC-14). The input says "Environment constraints: not supplied"; staging is never named.

Invented facts
- "Staging" (above).
- "Request rejected" (TC-2, TC-11): the input gives no behavior for an unrecognised ref.
- "Another team owns it and the design does not depend on it for these cases" (DEP-2).

Other notes: the detection signals for FM-1, FM-2, FM-4 and FM-6 are never exercised by a case. Three clarifying questions are placed inside Coverage notes.

## sde/pr-plan-and-rollback-notes

Failed checks
- Checklist in merge order (migration, code, flag wiring): the checklist holds only T-2, T-3, T-4. T-1 is a note after it ("Prerequisite, not in this PR"); T-5 is not in the checklist. See check issues.
- Migration section names PR 1's reversible 0431: it reads "Migration 0431 runs in PR 1, before this PR [CONFIRM: verification per step from the design]." and never says reversible.

Invented facts
- "T-1 migration 0431 (PR 1, merged before this PR)" and "merged in PR 1": the input gives a merge order, not that PR 1 has merged.

Other notes: the rollback text is intact but its three steps are collapsed onto one line. Open uses "[CONFIRM: issue number]" while the body says "[CONFIRM: issue]" (no check covers Handoff here).

## sde/record-decision

Failed checks
- Rollback copied verbatim, then what it does not undo: input "It does **not** undo: status emails already sent."; artifact "Rollback does not undo status emails already sent."

Invented facts: none found.

Other notes: the Rollback steps are filed under "Follow-ups" and the open guest-access mechanism under "Harder".

## sde/technical-design-and-breakdown

Failed checks
- Affected modules carry path and symbol, or `[CONFIRM: read the code]`: the flag row has only "[CONFIRM: flag platform]" and the cache row only "name: [CONFIRM: cache name]". The lead-in "Source for every row: the paste's path and symbol list" is false for the flag, emitter and cache rows.
- Every FM has a detection path: all five rows (FM-1 to FM-5) read "[CONFIRM: detection path]".

Invented facts
- "request reaches the router only when the flag is on" (Flow 1), while flag-off behavior is itself `[CONFIRM]`.
- "observable in the event stream" (T-3 DoD).

Other notes: no failure mode for a failed or partial migration, late or missing DEP-1 events, or guessing `order_ref` (the last is mentioned only under Security). "What this design needs" is `[CONFIRM: whether this design needs DEP-n]` for both dependencies. Open adds "[CONFIRM: constraints]", which appears nowhere in the body.

## sdm/operational-health-review

Failed checks
- Computable capacity stolen 1.5 + 1.0 + 0.5 = 3.0 days: no total appears anywhere. Ranking says only "rows 1–3 are ordered by computed capacity stolen".
- Bug cluster ranked last (#5): "| 4 | Duplicate status emails" and "| 5 | Review turnaround". See check issues.
- T-1 to T-5 with owner, DoD and outcome signal: only T-1 to T-3 exist. "No ticket is drafted yet for hotspots 4 and 5."
- Handoff Open, once each: "[CONFIRM: cost input] for hotspot 4 ...; [CONFIRM: cost input] for hotspot 5".

Invented facts: "(interrupt)" added to the type of hotspot 2; "consecutive working days" as the unit of the T-1 target. No invented numbers (20% is 8 of 40).

## sdm/scope-cut-and-tradeoffs

Failed checks
- Q-1's owner stays `[CONFIRM: owner]` as of 2026-12-14: the body only says "and name the owner of Q-1". `[CONFIRM: owner]` appears only in the Handoff line and the as-of date is gone.
- Handoff: Carries is "US-3, Q-1, and the launch milestone as `[CONFIRM: MS-n from the program roadmap]`", dropping MS-3, REQ-1 and EC-1, which are in the artifact. Open omits the bare "`[CONFIRM]`" used in Context.

Invented facts: "hardening is the launch work the fixed date needs" and "Moving either breaks the fixed date" are rationales the input does not give.

Other notes: sums are correct (22.0, gap 2.0, kept 19.0, freed 3.0, surplus 1.0). The package sum is written as a subtraction, not the per-move addition.

## sdm/sprint-planning-and-capacity

Failed checks
- Total committed 5.0 + 8.0 + 2.0 = 15.0: artifact has "5.0 + 13.0 + 2.0 = 20.0".
- Uncommitted 45.0 − 15.0 = 30.0: artifact has "45.0 − 20.0 = 25.0".

The artifact's own arithmetic is correct (45.0, 20.0, 25.0, 44%). See check issues.

Invented facts: a decision to commit US-2 at 2.0 days ("upper bound of S = 1–2d"); US-3 and US-2 labelled "Core / milestone work".

## sdm/sprint-retro

Failed checks
- Completion 7.0 ÷ 15.0 = 0.47: no completion-versus-commitment figure appears anywhere.
- Sprint 13 carried 2 + 2 + 1 = 5.0 days: "Carried out at sprint end | [CONFIRM: sprint 13 plan not available]", although ORD-101 to ORD-103 are shown as Sprint 14 carry-over in.
- Every carried item dispositioned (ORD-101, ORD-102, ORD-103, ORD-110): only ORD-110 is listed, as "[CONFIRM: re-committed / deferred: reason / dropped: reason]".
- Handoff Open verbatim: it paraphrases, for example "[CONFIRM: disposition of ORD-110]" and "[CONFIRM: owner for T-1, T-2, T-3]", neither of which is in the body.

Invented facts: "Jira" as where reopen causes are recorded (T-1 DoD).

Other notes: T-2 ("split any story the team judges too large") presumes size caused the US-1 carry, against skill step 5. "Sprint 14 reconciles exactly" is listed as a went-well. Percentages 37.5, 53, 50 and 25 are correct.

## sdm/standup-execution

Failed checks
- Round order ORD-110, ORD-111, ORD-101: artifact order is ORD-110, ORD-101, ORD-111. See check issues.
- Days remaining 5 versus US-1 est. 8d: the 5 working days never appear. The cell says "US-1 (est. 8d) cannot finish while DEP-2 has no ready date".
- Both blocker rows carried or closed: the DEP-2 row reads "open, escalated". See check issues.
- Deep dive parked with people and slot: "[CONFIRM: no parking-lot topics given in the input] — [people] — [slot: CONFIRM]", which is unfilled template text.
- Handoff: Carries "US-1, MS-3, DEP-2, R-2" drops ORD-110, ORD-101, ORD-111; Open lists "[CONFIRM: blocker owner]" twice and omits "[slot: CONFIRM]".

Invented facts: "TPM to update R-2 against this escalation" states an action the input does not assign; "cannot finish" is a conclusion the input does not state.

Other notes: all three Today cells are `[CONFIRM]`. DEP-2 "By" is `[CONFIRM: by when]` on an escalation already due. Ages (3 and 1 working days) are correct.

## sec/privacy-review

Failed checks
- No element without an input fact: PD-9 "Status-read event properties (T-4) ... Analytics event sink". The input says the name and properties are not final and names no sink.
- Email row lists first name, `order_ref` and the status link: "What a holder sees" is "Email body: first name (PD-1) and order_ref (PD-5)"; the link is only in the Surface label.
- Handoff: Carries "PD-1 to PD-9" is a range, not the IDs; Open lists "[CONFIRM: storage]" and "[CONFIRM: event properties]", which appear nowhere in the body.

Invented facts
- "The status cache has no expiry" (Proposals) and "the cached status persists until a manual purge" (PD-8). The input says expiry was not supplied.
- "Analytics event sink" (PD-9, twice).
- "Checkout service" and "Notifications" as who can reach name and address data (PD-1 to PD-4); the input gives no access facts.

Other notes: the FM-2 response-field check log is missing from the logs table, so the risk that it records leaked values is not raised. The status page row says "none in the response" and then "PD-8 is returned". The recommendation lists deletion gaps for "PD-1 to PD-4 and PD-9" and omits PD-6 and PD-7.

## Checks, fixtures or skills that look wrong

- operational-health-review, "ranked last (#5)": the skill ranks uncosted rows last but gives no order between two of them, and the fixture's own artifact says that order carries no cost meaning.
- operational-health-review, "T-1 … T-5": skill step 7 does not require a ticket for every hotspot.
- sprint-planning-and-capacity, 15.0 committed: skill step 4 says to fit candidates up to the ceiling. The fixture leaves US-3 and US-2 uncommitted with 30.0 days free and only says to "pull" them next. Whether "Next in backlog" is committable needs deciding; both sum failures hang on it.
- standup-execution, round order: the input norm is "board order", the skill says "board order (in-progress first)", and the board lists ORD-101 before ORD-111.
- standup-execution, "carried or closed": the skill's skeleton allows status "open".
- pr-plan-and-rollback-notes, checklist: it expects tasks from other PRs inside a one-concern checklist. The fixture's expected artifact also labels T-4 "with its tests", which the input does not say.
- technical-design-and-breakdown: the fixture's expected artifact has Alternatives rows ("Show status only after login", "Ship as one PR") that its Input does not supply.
- record-decision: the SKILL.md Output skeleton has no `## Handoff` section, while the schema and the fixture require one.
