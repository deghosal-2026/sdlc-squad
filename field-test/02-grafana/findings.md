# Findings — kit vs. answer key (grafana #77704)

> **Field test 02** — the kit's six artifacts in [`artifacts/`](artifacts/) scored against the
> real record in [`answer-key.md`](answer-key.md). Input: [`input.md`](input.md).

> **Resolution (2026-11-28).** The original 2026-11-25 text is kept; dated corrections follow it.
> **These artifacts predate the 0.1.2 schemas** and were not regenerated. The C-2 fix is in the
> sample: `pmt-stories.md` lists US-1…US-4, and "Show history" is in a "Companion epic (not a
> story)" section. **Leakage: not scoreable.** `input.md` and `answer-key.md` hold the same
> decision, so a match against the answer key proves nothing. No Handoff Blocks were emitted in
> 02. The design's Detection cells ("visual / e2e", "e2e") are tests, and the 0.1.2 schema says
> a test is not a detection path. See [`../FINDINGS.md`](../FINDINGS.md).

## Verdict

**Pass on discipline, weak on substance — because the input was thin.** The public record is a
**decision** ("build a 'Go back to x' button"), not a design. The kit did the right thing: it
**did not invent** the design, the milestone, the metric, or the team — it marked them
`[CONFIRM]` and, in `input.md`, flagged the inferred problem as inferred.

## What the kit got right

| Artifact | Matched the answer key |
|---|---|
| `pmt-prd.md` | The **goals** match the decision (a "Go back to x" control; a companion "Show history"); the problem framing is honestly flagged `[CONFIRM]` |
| `pmt-stories.md` | US-1…US-4 are the button; US-5 is the history epic — the same split the team decided → corrected 2026-11-28: US-5 no longer exists; the history epic is a "Companion epic (not a story)" section (C-2) |
| `tpm-roadmap.md` | Records the consensus milestone and the two workstreams; target/team are `[CONFIRM]` |
| `sde-design.md` | A plausible frontend design (back-target tracking, hide-on-deep-link) — but it is the kit's **inference**, since no design exists |
| `sde-tests.md` | Covers the button's edge cases (deep link, deleted target) |

## Where the kit diverged (and why it is correct)

- **The whole design is `[CONFIRM]`-marked or inferred** — the kit refused to present an invented
  design as fact. `sde-design.md` is the *only* artifact here that necessarily contains the
  kit's own reasoning, and it is labeled as such.

## Review against the templates

| Artifact | Bound schema | Conformance | Notes / Resolution (2026-11-28) |
|---|---|---|---|
| `pmt-prd.md` | `confluence-prd-or-rfc.md` | ✅ full | Unchanged |
| `pmt-stories.md` | `jira-epic-and-stories.md` | ⚠️ C-2, T-5 | **US-5 has a row but no block**; the row is typed `Epic` (§7.2). → corrected 2026-11-28: fixed in the sample; the epic moved out of the table. Against the 0.1.2 schema there is still no `Serves` column |
| `tpm-roadmap.md` | *(none)* | ⚠️ loose — T-2 recurs | `program-roadmap.md` now exists; not regenerated. `:19` "blocks US-5" corrected to the Show history epic |
| `sdm-sprint-plan.md` | `sprint-plan-and-capacity.md` | ✅ full (all `[CONFIRM]`) | Unchanged |
| `sde-design.md` | `technical-design-doc.md` | ⚠️ partial — no file paths/symbols (T-1) | Also T-3 under the 0.1.2 schema: the Detection cells are tests |
| `sde-tests.md` | `test-plan-and-cases.md` | ✅ full | Unchanged |

## Review against the RACI

- **R-1 — not present.** The PRD asserts **no milestone** (`[CONFIRM: no milestone…]`), so it
  does not over-reach into the TPM row.
- **R-2 — not present.** No product metric exists; the PRD says `[CONFIRM]` rather than placing
  an engineering metric.
- **R-4 (recurs)** — no **REQ-n → US-n → T-n** traceability.

## New finding (02-specific)

- **The SDM hop finally fits.** Unlike the cross-SIG features in 01/03/04, this is one team's UI
  work — the **only** run where "one squad's sprint plan" is the right shape. So the relay's
  "one squad" assumption is **not universally wrong**; it is wrong for **cross-team** features
  specifically. That sharpens the 0.2.0 recommendation: the relay needs a **cross-team mode**,
  not a redesign.
- **Input quality is a first-class variable.** The same kit, given a *decision* instead of a
  *design*, produced mostly `[CONFIRM]` — which is correct, but means the field test should
  **record input quality per run** so results are comparable.

## Result

**Pass, with caveats.** Same T-1/T-2 and R-1/R-2/R-4 issues as 01/03/04 — **four for four**, now
confirmed **systemic**. The distinct signal from 02: the relay's one-squad assumption is right
for single-team features and wrong for cross-team ones — it needs a **mode**, not a rewrite.
→ corrected 2026-11-28: this contradicts the RACI section above, which finds **R-1 and R-2 not
present** in 02. 02 has T-1, T-2 and R-4 (systemic), plus C-2/T-5 (now fixed in the sample). The
cross-team mode shipped in 0.1.2 (`usage/RELAY.md`, N-2).
