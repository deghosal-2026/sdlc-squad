# Judge — Grafana field test, run 0.1.3

Judged as a Grafana PM / UX designer. Inputs: `input.md`, `answer-key.md`, the 4 artifacts. The answer key holds a decision only (button now; "Show history" to a new epic), no design, no PRs, no milestone. The input already contains that decision, so the PRD is judged on usefulness, not inference.

## Summary

| Artifact | Verdict | Reason |
|---|---|---|
| pmt-draft-prd.md | Light edits | Faithful, with the decision, the non-goal and Q-1..Q-4 correct. The [CONFIRM] load is justified, because input.md has no problem, users, metric or design, but it is heavy. A PM fills the blanks. |
| sde-record-decision.md | Use | Records exactly the decision, scopes itself to one decision and names the second as a separate run. Its [CONFIRM] items are honest gaps (deciders, alternatives, consequences). |
| uxd-design-flows-and-specs.md | Light edits | Sound state inventory and good open questions (Q-3..Q-5 are real design questions). Several states are placeholders with [CONFIRM: copy]. It is a scaffold, not a spec, and one invented failure path needs a source. |
| uxd-plan-usability-test.md | Light edits | Goal-only scenarios, observable criteria, a probe task and honest counts-only rule. Method, participants and decision are all blank. This is correct but leaves little to run. |

## 2. Against the answer key

Matches:
- "Go back to x" button as the build item. PRD, SDE, flows and test plan all centre on it.
- "Show history" is a separate epic. PRD Non-goals, SDE Follow-up and Alternatives, and flow-spec Interaction rules all keep it out. Flow Q-5 notices that a multi-step trail drifts into it.
- The kit marks the missing design as [CONFIRM] and does not invent one. This is the "thin input" test the answer key sets, and it passes: no label, placement, restore scope or alternatives were made up.

Missed (the answer key gives no answer, so this is mostly input-bound):
- No concrete handling of the likely design axes. Q-2 asks about time range, variables and scroll, which is good, but nothing proposes a default. A designer would want a recommended default for the first slice (for example "x" is the previous view's name, and restore keeps the time range and variables). The kit refuses to propose, which is safe but lowers usefulness.
- There is no relation to browser back. The PRD lists it as a "workaround" [CONFIRM], but the central design question for a Grafana in-app back button, "why not browser back?", is never made an open question.

Contradictions: none found. The PRD's "Status: Draft" and SDE's "Proposed" are consistent with the answer key. The SDE record is dated 2023-11-17, the consensus date from the input.

## 3. Invented facts stated as fact

Mostly clean. Items to check:
- uxd-plan-usability-test.md, Method table: "the feature is not built yet", source "user message ('before we build it')". That wording is in neither input.md nor an upstream artifact. It is supported only if the session prompt said so. I could not verify it from the repo (grep finds it only in this artifact). Treat as `[CONFIRM]` unless the prompt log shows it. The same applies to "none recruited yet (user message)" in the Participants table.
- uxd-design-flows-and-specs.md, FL-1: "If the return fails → ST-6" and ST-6/ST-7 "The return does not complete". These are failure paths the PRD never states. They are framed as states, not facts, and ST-6 cites "cause not supplied", so this is mild. They come from the schema's one-row-per-state rule, not from the input.
- pmt-draft-prd.md, REQ-1: "a 'Go back to x' button is shown" after any move. This is read from the decision's wording, and the "after the user moves" trigger is an inference. It is flagged with [CONFIRM: where the button appears].
- sde-record-decision.md: "The proposals the design doc compared" assumes a design doc with multiple proposals. The issue task says "what proposal we should implement", which does imply several, so this is supported. "Not rejected outright" for Show history is supported by the quote.
- uxd-plan-usability-test.md, Q-7 and the tasks assume a prototype can show the return-failed state. It is framed as [CONFIRM].

No invented names, dates, counts or metrics were found.

## 4. Connection

- REQ-1 carries from PRD to flows: "Serves: REQ-1" in the header, FL-1 and the interaction rules. REQ-2 and G-1 are not used downstream; that is fine, since REQ-2 is a non-functional placeholder.
- PRD Q-1 and Q-2 carry to flows Q-1 and Q-2 ("Carries PRD Q-1/Q-2"). Flow Q-3..Q-7 are new, each with a proposal for the PMT. However, the new PRD-level asks (Q-3 no-previous-view, Q-4 lost context, Q-5 one step only) are not back-linked to PRD IDs, because the PRD has no EC rows to attach them to.
- FL-1 and ST-n carry to the usability plan: "Tests: FL-1 / ST-2, ST-5, ST-6", UT-1..UT-3 tie to the states, and Q-2/Q-3 carry flow Q-1/Q-2.
- Gaps:
  - The test plan's Q-numbering restarts (its Q-3 is flow Q-2), so Q-n IDs are not stable across artifacts. This is only mildly confusing, since each is labelled "Carries".
  - The test plan does not cite REQ-1 directly, only FL/ST.
  - Flow-spec handoff says "Carries: FL-1, ST-1..ST-9" and omits REQ-1; the Handoff of the usability plan carries only UT-1..UT-3, not the FL/ST it tests.
  - The SDE record carries "no IDs" and is not linked to the PRD (the PRD does not hand off to it). That is correct given independent inputs, but the SDE and PRD are two parallel records with no cross-reference.

## 5. Kit defects (by skill)

- pmt/draft-prd and all four: the Handoff "Open:" line repeats every [CONFIRM] verbatim, including duplicates and the name/date boilerplate. It is long and low-signal: the PRD handoff lists about 20 items, and the flow-spec lists "[CONFIRM: copy]" once but covers many cells. Suggest dedupe and a "blocking first" cut. Skill instruction at fault: the shared Handoff rule ("every CONFIRM item in the artifact, verbatim"; see uxd/design-flows-and-specs SKILL.md line 125).
- uxd/design-flows-and-specs: its "one row per state, `none — [reason]` for impossible states" rule produced ST-8 and ST-9 as empty `none` rows, and ST-1/ST-4/ST-7 as pure [CONFIRM: copy] placeholders. These are noise with thin input. They should be collapsed when nothing is known (for example a single "States not yet specified" line) rather than padded. The skill also asks for "screens" where the input has no screens, which forced two generic ones ("Arrived view", "Previous context").
- uxd/design-flows-and-specs: its Open questions section produced real value (Q-3..Q-5), but the skill does not say to back-propose them to the PRD as REQ/EC IDs, leaving the PRD out of sync. It also lists an accessibility section with a single "none supplied" row, which is acceptable and honest.
- uxd/plan-usability-test: with no decision, method or participants, the plan is mostly blanks (13 [CONFIRM] fields in the tables). The skill asks "which run" and one-decision-per-test, but does not set a minimum-input gate ("ask for the decision and the prototype before drafting"). A plan whose Objective is itself a [CONFIRM] is of little use. The skill cites "user message" as a source, which invites unverifiable provenance. The handoff "To: uxd/plan-usability-test (read-back run...)" is a self-handoff, which is sensible for the next run but unusual.
- pmt/draft-prd: the PRD is shaped for a problem statement and has nothing to say when the input is the decision. A skill note could say "when input is a decision, mark Problem/Users/Goals as unsupported and shorten", which would cut the load.

Readiness of the two UX skills (both `status: planned`):
- uxd/design-flows-and-specs: close to ready. It stays honest on thin input and connects to the PRD (REQ/Q). Fix before flipping: the placeholder-state padding and the handoff verbosity.
- uxd/plan-usability-test: not ready on this evidence. The plan run on thin input degenerates into a form. It needs a minimum-input gate and a stance on provenance of "user message". It has been exercised only on the synthetic Meridian case plus this one, and the status flip rule in AGENTS.md says "only when acceptance is actually exercised".

## Overall verdict

1. The kit passes the thin-input honesty test: it matches the decision (button now, "Show history" separate), invents no design, and the IDs connect PRD to flows to test plan.
2. Usefulness is limited by [CONFIRM] volume and padding (placeholder states, a 20-item handoff), not by wrongness. Two items need checking: the "user message" provenance in the test plan, and the invented failure path.
3. design-flows-and-specs could be flipped to `built` after trimming placeholder states; plan-usability-test should stay `planned` until it gets a minimum-input gate.
