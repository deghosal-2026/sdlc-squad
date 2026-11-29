# Findings — kit vs. answer key (deno #8327)

> **Field test 03** — the kit's six artifacts in [`artifacts/`](artifacts/) scored against the
> real resolution in [`answer-key.md`](answer-key.md). Input: [`input.md`](input.md).

> **Resolution (2026-11-28).** The original 2026-11-25 text is kept; dated corrections follow it.
> **These artifacts predate the 0.1.2 schemas** and were not regenerated. No Handoff Blocks were
> emitted in 03. **Leakage is high:** "align with the Node API", `Deno.loader`, `require(ESM)` in
> v2.0 and PRs #33763/#33849 appear only in `answer-key.md`. `input.md` names Node's loader as
> prior art, and its header discloses that the issue was "closed completed". So the "traces to the
> thread" rows below trace to the answer key. Unsourced specific: the roadmap's "Deno 2.x" target
> for the Node loader is in neither file. The design's Detection cells ("test", "benchmark") are
> tests, not detection paths, under the 0.1.2 schema. See [`../FINDINGS.md`](../FINDINGS.md).

## Verdict

**Pass, with the same systemic caveats.** The kit produced schema-shaped artifacts and refused
to invent team data — but the **decisive product decision** (adopt Node's API, no bespoke one)
is the kind of thing the loop is weakest at carrying, because it lives in a *conversation*, not
a design doc.

## What the kit got right

| Artifact | Matched the answer key |
|---|---|
| `pmt-prd.md` | The problem (no HMR, no cache invalidation, blocks mocking/ports) and the **"align to Node, not a bespoke API"** goal both trace to the thread |
| `pmt-stories.md` | The slice (Node hook surface, `require(ESM)`, gating, invalidation, fast path, docs) matches the shipped PRs |
| `tpm-roadmap.md` | Milestones (`require(ESM)` in v2.0; Node loader in 2.x) and the decision-gated critical path match the outcome |
| `sde-design.md` | Node API surface, invalidation-without-re-evaluation, and the fast path match the thread |
| `sde-tests.md` | HMR, mocking, invalidation, and the no-re-evaluation constraint are covered |

→ corrected 2026-11-28: the PRD's "align to Node" goal, the stories' Node-API/`require(ESM)` slice,
and the roadmap's milestones and PRs come from `answer-key.md`, not from the thread as given in
`input.md`.

## Where the kit diverged (and why it is correct)

- **Capacity, estimates, slack `[CONFIRM]`** — no team data exists.
- **The critical path was a *decision*, not engineering.** `tpm-roadmap.md` named this
  correctly ("the decision itself"), which is a genuinely good catch from a conversation-only
  input.

## Review against the templates

| Artifact | Bound schema | Conformance | Resolution (2026-11-28) |
|---|---|---|---|
| `pmt-prd.md` | `confluence-prd-or-rfc.md` | ✅ full | **⚠️ T-4** — journey rows at `:41-42` are not user actions ("A file changes"; "`require(ESM)` is used"). Not fixed |
| `pmt-stories.md` | `jira-epic-and-stories.md` | ✅ full | Against the 0.1.2 schema: no `Serves` column; `DEP-n` minted here (they align with the roadmap's) |
| `tpm-roadmap.md` | *(none)* | ⚠️ loose — T-2 recurs | `program-roadmap.md` now exists; not regenerated |
| `sdm-sprint-plan.md` | `sprint-plan-and-capacity.md` | ✅ full (all `[CONFIRM]`) | Unchanged |
| `sde-design.md` | `technical-design-doc.md` | ⚠️ partial — no file paths/symbols (T-1) | Also T-3 under the 0.1.2 schema: the Detection cells are tests |
| `sde-tests.md` | `test-plan-and-cases.md` | ✅ full | Unchanged |

## Review against the RACI

- **R-1 (recurs)** — the PRD's "Rollout" carries the milestone sequence (**TPM A/R**).
- **R-3 — not present.** The story and roadmap **DEP IDs align** (DEP-1 = Node API, DEP-2 =
  V8/deno_core in both); the genuine collision is 01 only.
- **R-4 (recurs)** — no **REQ-n → US-n → T-n** traceability.

## New finding (03-specific)

- **A decision-only input has no artifact home.** The whole feature hinged on *"adopt Node's
  API, not a bespoke one"* — a product/architecture **decision**. The kit has no first-class
  artifact for a *decision* (an ADR); it only appears as prose inside the roadmap's risk table.
  Candidate 0.2.0: an **ADR/decision-record** artifact, or a "decision" section carried by the
  relay.

## Result

**Pass, with caveats.** Same T-1/T-2 and R-1/R-3/R-4 issues as 01 and 04 — now **three for
three**, which confirms they are **systemic** to the kit, not artifacts of one feature. New
signal: the kit needs a **decision record**.
→ corrected 2026-11-28: this contradicts the RACI section above, which finds **R-3 not present**
in 03. 03 has T-1, T-2, T-4, R-1 and R-4. The decision record shipped in 0.1.2
(`shared/output-schemas/decision-record.md`, N-1).
