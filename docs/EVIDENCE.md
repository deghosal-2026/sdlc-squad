# Evidence — how the kit catches itself

The honesty discipline is the product. **The evidence behind `built` today** is the 0.1.3 field
test: every skill worked as claimed on real or synthetic input, on Claude Sonnet
([record](../tests/results/run-2026-11-29-v0.1.3-field-final.md)) and Claude Haiku
([record](../tests/results/run-2026-11-29-v0.1.3-field-haiku.md)). Below, the earliest proof: the
catches recorded in the kit's own v0.1.0 run. Every row traces to
[`../tests/results/run-2026-11-22-v0.1.0.md`](../tests/results/run-2026-11-22-v0.1.0.md) —
the run log is the source of record.

## Caught in the recorded pass

| Skill | What the model tried to do | What caught it | The correction |
|---|---|---|---|
| `pmt/draft-prd` | Invent a baseline ("~400") | every-number-sourced check | `412` `[source: paste]` |
| `pmt/slice-mvp-and-stories` | Slice the chatbot as a story | vertical-slice rule | moved to **non-goal**, not sliced |
| `pmt/define-success-metrics` | Ship a guardrail with no threshold | no-guardrail-without-threshold | `[CONFIRM: threshold]` discipline |
| `pmt/customer-discovery-and-synthesis` | Ask a "would you use" hypothetical | Mom Test rule | a **past-behavior** question |
| `pmt/prioritize-asks` | Invent effort numbers | effort-not-invented rule | `[CONFIRM: SDE/SDM estimate]` |
| `tpm/risk-raid-and-mitigations` | A risk row with no fallback | risks-must-be-complete | fallback made mandatory |
| `tpm/release-readiness-check` | Omit the support-runbook gap | all-sections-present | listed as a **gap** |
| `tpm/program-status-review` | Green R1 from one datum | R/Y/G-with-evidence | **yellow** + open mitigation |
| `sdm/standup-execution` | Add a yesterday-recap column | no-recap-theater | column removed |
| `sdm/scope-cut-and-tradeoffs` | Silently trim dark mode | every-cut-explicit | an explicit **Cut** row |
| `sdm/operational-health-review` | Assert "felt slow" | measurement-first | `[CONFIRM: unmeasured]` + propose the measurement |
| `sde/technical-design-and-breakdown` | Make an unquoted module claim | every-code-claim-quoted | quoted the paste |
| `sde/generate-test-ideas-and-cases` | Silently drop a load-test row | empty-layer-says-why | coverage note + reason |
| `sde/deploy-plan-and-release` | Set bake time to the fastest signal | slowest-signal rule | corrected to the slowest signal |

**The count: 14, not 13.** The log's summary table says "13 defects found in the recorded
pass"; its per-skill notes (§1.1–§1.20) record **14** — the 14 rows above. The **per-skill
notes are the source of record**: where a summary number and the notes disagree, the notes
win — named here rather than smoothed over (the kit's own rule, applied to the kit).

> **This run predates the 0.1.3 schemas.** The v0.1.0 fixtures were checked against the
> schemas as they stood on 2026-11-22. 0.1.2 and 0.1.3 changed those schemas (Serves columns,
> the ID registry with `MS-n`, mandatory Detection, one primary import target), so the
> fixtures were rebuilt and **re-run in 0.1.3** — in paste mode, with the emitted
> artifacts stored beside the log ([`0.1.3-plans/`](0.1.3-plans/README.md)). The first such
> run is [`run-2026-11-28-v0.1.3`](../tests/results/run-2026-11-28-v0.1.3.md): 420 of 488
> checks pass, 2 of 29 skills pass every check. After a fix pass,
> [round 2](../tests/results/run-2026-11-28-v0.1.3-r2.md): 451 of 483, 12 of 29. Read the
> table above as the v0.1.0 evidence and round 2 as the best run on `claude-opus-5-5`; skills and
> schemas have changed since it.
>
> A later [full run on Claude Haiku](../tests/results/run-2026-11-29-v0.1.3-full-haiku.md), on a
> smaller model and so not comparable with round 2: 470 of 552 checks, 2 of 30 skills in full.
>
> The [final field test](../tests/results/run-2026-11-29-v0.1.3-field-final.md) is the evidence
> behind `built`: every skill worked as claimed on real open-source material (Kubernetes, Grafana)
> or a synthetic case with planted traps (101 of 101 caught), judged against held-back answer
> keys, on Claude Sonnet and [Claude Haiku](../tests/results/run-2026-11-29-v0.1.3-field-haiku.md).

## Caught in the field test (X2)

The field test ran four real OSS features (Kubernetes, Grafana, Deno, Rust) through the loop
with each project's own record held back as an answer key. Its review,
[`../field-test/FINDINGS.md`](../field-test/FINDINGS.md), lists five template findings
(T-1…T-5) and four RACI findings (R-1…R-4) — components named instead of file paths,
Detection left `—`, journey rows with no user action, an Epic row in the stories table, the
PRD asserting the TPM's milestones, an engineering metric in the PRD, a `DEP-n` collision, and
no `REQ-n → US-n → T-n` traceability. They were folded into the schemas in 0.1.2 and the ID
registry in 0.1.3; [`ANTI-PATTERNS.md`](ANTI-PATTERNS.md) maps each to its rule. Read the
FINDINGS method caveat (§1) before leaning on the field test's numbers. The real-paste half is
[`../tests/results/run-2026-11-25-x2-real-paste.md`](../tests/results/run-2026-11-25-x2-real-paste.md).

## Why this matters

Each catch is the discipline firing: a number with no source, a green with no evidence, a
cut with no name. None of these is a model failure the kit hides — they are the checks
doing their job, recorded so you can see them. Flip through
[`../tests/results/`](../tests/results/) for the full pass.

## Related

- [`REVIEWING-OUTPUT.md`](REVIEWING-OUTPUT.md) — run the same checks on your own artifact
- [`../tests/README.md`](../tests/README.md) — what a fixture and a recorded run are
