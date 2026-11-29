# Findings — kit vs. answer key (RFC 3137 `let-else`)

> **Field test 04** — the kit's six artifacts in [`artifacts/`](artifacts/) scored against the
> real RFC in [`answer-key.md`](answer-key.md). Input: [`input.md`](input.md).

> **Resolution (2026-11-28).** The original 2026-11-25 text is kept; dated corrections follow it.
> **These artifacts predate the 0.1.2 schemas** and were not regenerated. The C-1 fix is in the
> sample: `pmt-stories.md:54-60` now has the US-3 block. No Handoff Blocks were emitted in 04.
> **Leakage is high:** the two expression restrictions, the `irrefutable_let_patterns` lint, the
> or-pattern rule, the desugaring, the non-goals and issue #87335 are in `answer-key.md`, not
> `input.md`, which holds only the Motivation. Unsourced specifics: the roadmap's "RFC accepted —
> 2021" and the PRD non-goal "Any new negation pattern-matching rules" are in neither file. See
> [`../FINDINGS.md`](../FINDINGS.md).

## Verdict

**Pass, with the same structural caveats as 01.** The kit reproduced the feature's shape from
the Motivation alone and refused to invent team data — but the same two failure classes
recurred: **cross-owner data duplication** and **a schema gap for the roadmap**.
→ corrected 2026-11-28: not "from the Motivation alone". The restrictions, lints and non-goals the
artifacts carry are in `answer-key.md` only.

## What the kit got right

| Artifact | Matched the answer key |
|---|---|
| `pmt-prd.md` | Problem (rightward drift, nesting, conditional/error gap), goals, non-goals, and the **two expression restrictions** all trace to the RFC |
| `pmt-stories.md` | The slice covers parser, desugaring, divergence, lints, rustfmt, docs — the RFC's moving parts |
| `tpm-roadmap.md` | Milestones (RFC → implementation → stabilization) and the lang/rustfmt/compiler dependencies are right |
| `sde-design.md` | The desugaring (`match` + diverging arm), the restrictions, and the `!` divergence rule match the RFC's Reference-level explanation |
| `sde-tests.md` | The matrix covers the restrictions, divergence, lints, or-patterns, and rustfmt idempotence |

## Where the kit diverged (and why it is correct)

- **Capacity, estimates, slack are all `[CONFIRM]`** — the RFC has no team data.
- **Stabilization version left `[CONFIRM]`** — the RFC does not state it; the kit did not guess.

## Review against the templates

| Artifact | Bound schema | Conformance | Notes / Resolution (2026-11-28) |
|---|---|---|---|
| `pmt-prd.md` | `confluence-prd-or-rfc.md` | ✅ full | **⚠️ T-4** — journey rows at `:40-42` are system behavior, not user actions. Not fixed |
| `pmt-stories.md` | `jira-epic-and-stories.md` | ⚠️ C-1 | **US-3 has a row but no block** (§7.2). → corrected 2026-11-28: fixed in the sample (`:54-60`). Against the 0.1.2 schema there is still no `Serves` column |
| `tpm-roadmap.md` | *(none)* | ⚠️ loose — same gap as 01 (T-2) | `program-roadmap.md` now exists; not regenerated |
| `sdm-sprint-plan.md` | `sprint-plan-and-capacity.md` | ✅ full (all `[CONFIRM]`) | Unchanged |
| `sde-design.md` | `technical-design-doc.md` | ⚠️ partial — names crates, not file paths/symbols (T-1) | Unchanged |
| `sde-tests.md` | `test-plan-and-cases.md` | ✅ full | Unchanged |

## Review against the RACI

- **R-1 (recurs)** — the PRD's "Rollout" carries the **milestone sequence** (RFC → impl →
  stabilization), which is **TPM A/R**; the PRD should reference it.
- **R-2 — not present.** "Success metrics & guardrails" is **PMT A/R**, but a language feature
  has **no product metric**; the PRD says so honestly (`[CONFIRM: no metric published]`) rather
  than placing an engineering metric.
- **R-4 (recurs)** — no **REQ-n → US-n → T-n** traceability.

## New finding (04-specific)

- **A language feature has no product layer.** For an RFC, the **PMT PRD and the SDE design
  collapse into one document** even more than for the KEP — the "success metric" has no
  product meaning. This strengthens the 01 recommendation: the kit needs a **design-led mode**
  (SDE-first, PRD optional) for features that *are* specifications.

## Result

**Pass, with caveats.** Same template (T-1, T-2) and RACI (R-1, R-2, R-4) issues as 01 —
which suggests they are **systemic**, not specific to one feature. The cross-feature
recurrence is the real signal.
→ corrected 2026-11-28: this contradicts the RACI section above, which finds **R-2 not present**
in 04. 04 has T-1, T-2, T-4, C-1 (now fixed in the sample), R-1 and R-4.
