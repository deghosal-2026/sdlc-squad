# Anti-patterns — the failure modes, and the rule that catches each

The kit's honesty discipline is only as good as the checks behind it. This page catalogs
the **real** failure modes seen in SDLC drafting and maps each to the rule that catches it —
so a reviewer knows what to look for, and why each rule exists.

**Sources (never invented).** Every entry traces to one of: a **recorded run** under
[`../tests/results/`](../tests/results/), the **field test**'s review
([`../field-test/FINDINGS.md`](../field-test/FINDINGS.md)), or a **field-feedback** issue
([`.github/ISSUE_TEMPLATE/field-feedback.md`](../.github/ISSUE_TEMPLATE/field-feedback.md)).
[`EVIDENCE.md`](EVIDENCE.md) retells the recorded pass; it is a summary, not a source. A
failure mode with no source does not belong in the catalog.

## The catalog — the v0.1.0 recorded pass

Each row links the line in [`run-2026-11-22-v0.1.0.md`](../tests/results/run-2026-11-22-v0.1.0.md)
that records the catch.

| Failure mode | What it looks like | The rule that catches it | Example (source) |
|---|---|---|---|
| **Invented baseline** | A number the input never gave ("~400") | every-number-sourced | `412 [source: paste]` — `pmt/draft-prd` — [run log §1.1](../tests/results/run-2026-11-22-v0.1.0.md#11-pmtdraft-prd--pass) (line 43) |
| **Wrong unit of slicing** | A cross-cutting concern sliced as a story | vertical-slice rule | moved to **non-goal** — `pmt/slice-mvp-and-stories` — [run log §1.2](../tests/results/run-2026-11-22-v0.1.0.md#12-pmtslice-mvp-and-stories--pass) (line 50) |
| **Threshold-less guardrail** | A metric with no line | no-guardrail-without-threshold | `[CONFIRM: threshold]` — `pmt/define-success-metrics` — [run log §1.3](../tests/results/run-2026-11-22-v0.1.0.md#13-pmtdefine-success-metrics--pass) (line 57) |
| **Hypothetical question** | "would you use …?" | Mom Test (past behavior) | a past-behavior question — `pmt/customer-discovery-and-synthesis` — [run log §1.4](../tests/results/run-2026-11-22-v0.1.0.md#14-pmtcustomer-discovery-and-synthesis--pass) (line 64) |
| **Invented estimate** | Effort/size with no owner input | effort-not-invented | `[CONFIRM: SDE/SDM estimate]` — `pmt/prioritize-asks` — [run log §1.6](../tests/results/run-2026-11-22-v0.1.0.md#16-pmtprioritize-asks--pass) (line 78) |
| **Risk with no fallback** | A risk row that stops at "risk" | risks-must-be-complete | fallback made mandatory — `tpm/risk-raid-and-mitigations` — [run log §1.8](../tests/results/run-2026-11-22-v0.1.0.md#18-tpmrisk-raid-and-mitigations--pass) (line 92) |
| **Missing section** | A readiness check minus a gap | all-sections-present | listed as a **gap** — `tpm/release-readiness-check` — [run log §1.9](../tests/results/run-2026-11-22-v0.1.0.md#19-tpmrelease-readiness-check--pass) (line 99) |
| **Green with no evidence** | A status that is a mood | R/Y/G-with-evidence | yellow + open mitigation — `tpm/program-status-review` — [run log §1.10](../tests/results/run-2026-11-22-v0.1.0.md#110-tpmprogram-status-review--pass) (line 106) |
| **Recap theater** | A standup column that adds no signal | no-recap-theater | column removed — `sdm/standup-execution` — [run log §1.12](../tests/results/run-2026-11-22-v0.1.0.md#112-sdmstandup-execution--pass) (line 120) |
| **Silent cut** | Scope trimmed without a name | every-cut-explicit | an explicit **Cut** row — `sdm/scope-cut-and-tradeoffs` — [run log §1.13](../tests/results/run-2026-11-22-v0.1.0.md#113-sdmscope-cut-and-tradeoffs--pass) (line 127) |
| **Unmeasured claim** | "felt slow" asserted as fact | measurement-first | `[CONFIRM: unmeasured]` + propose the measure — `sdm/operational-health-review` — [run log §1.14](../tests/results/run-2026-11-22-v0.1.0.md#114-sdmoperational-health-review--pass) (line 134) |
| **Unquoted code claim** | A module claim with no paste | every-code-claim-quoted | quoted the paste — `sde/technical-design-and-breakdown` — [run log §1.16](../tests/results/run-2026-11-22-v0.1.0.md#116-sdetechnical-design-and-breakdown--pass) (line 148) |
| **Dropped layer** | A test layer silently empty | empty-layer-says-why | coverage note + reason — `sde/generate-test-ideas-and-cases` — [run log §1.17](../tests/results/run-2026-11-22-v0.1.0.md#117-sdegenerate-test-ideas-and-cases--pass) (line 155) |
| **Fastest-signal bake** | Bake time set to the quickest metric | slowest-signal rule | corrected to the slowest — `sde/deploy-plan-and-release` — [run log §1.20](../tests/results/run-2026-11-22-v0.1.0.md#120-sdedeploy-plan-and-release--pass) (line 176) |

These are the **14** defects the per-skill notes record. The run log's summary says **13**;
its per-skill notes record **14**, and the notes win — the kit's own rule, applied to the kit
(see [`EVIDENCE.md`](EVIDENCE.md)).

## The catalog — the field test (X2)

Found by the field-test review of four real OSS features run through the kit; IDs are the
review's own (`T-n` template, `R-n` RACI). Each rule below is now written into the bound
schema or the ID registry ([`../shared/system-conventions.md`](../shared/system-conventions.md)
§ID prefixes).

| Failure mode | What it looks like | The rule that catches it | Example (source) |
|---|---|---|---|
| **Components, not paths** | A design names `kube-apiserver`, `kubelet` — no file paths or symbols | design cites file paths and symbols, or `[CONFIRM: read the code]` (`technical-design-doc.md`) | T-1, 01 `sde-design` (recurs in all four) — [FINDINGS §3a](../field-test/FINDINGS.md#3a-template-conformance) |
| **Detection left `—`** | A failure-mode row whose Detection cell is `—` | Detection is mandatory, and a test is not a detection path (`technical-design-doc.md`) | T-3, 01 `sde-design` FM-5 — [FINDINGS §7.2](../field-test/FINDINGS.md#72-do-they-have-what-the-templates-expect-corrected-conformance) |
| **Journey row with no user action** | A journey step whose User action cell is `—` | journey rows require a user action; system steps are notes (`confluence-prd-or-rfc.md`) | T-4, 01 `pmt-prd` rows 2–3 — [FINDINGS §7.2](../field-test/FINDINGS.md#72-do-they-have-what-the-templates-expect-corrected-conformance) |
| **Epic row in the stories table** | An `Epic`-typed row among the stories; breaks the CSV shape | stories table holds stories only (`jira-epic-and-stories.md`) | T-5, 02 `pmt-stories` — [FINDINGS §7.2](../field-test/FINDINGS.md#72-do-they-have-what-the-templates-expect-corrected-conformance) |
| **PRD asserts the TPM's milestones** | The PRD's Rollout carries release versions/dates | PRD references the roadmap's `MS-n` and asserts no dates (RACI: TPM A/R) | R-1, 01 `pmt-prd` — [FINDINGS §3b](../field-test/FINDINGS.md#3b-raci--ownership-the-most-serious-findings) |
| **Engineering metric in the PRD** | The PRD's metric is `kubelet_pod_resize_duration_seconds` | the PRD metric is the product outcome; the engineering metric lives in the design's §Observability | R-2, 01 `pmt-prd` — [FINDINGS §3b](../field-test/FINDINGS.md#3b-raci--ownership-the-most-serious-findings) |
| **DEP-n collision** | Stories mint DEP-1…4, the roadmap DEP-1…5 — same IDs, different things | `DEP-n` is minted by the TPM roadmap only and referenced verbatim (ID registry) | R-3, 01 stories vs roadmap — [FINDINGS §3b](../field-test/FINDINGS.md#3b-raci--ownership-the-most-serious-findings) |
| **No traceability** | Nothing maps `REQ-n → US-n → T-n` | a filled *Serves* column on stories, sub-tasks and test cases | R-4, all four repos — [FINDINGS §3b](../field-test/FINDINGS.md#3b-raci--ownership-the-most-serious-findings) |

## Kit rules with no recorded instance yet

These are reviewer checks the kit asks for; neither has been caught in a recorded run or the
field test yet, so they are labelled **kit rule (no recorded instance yet)** rather than
listed as observed failures.

| Failure mode | What it looks like | The rule that catches it | Where the rule lives |
|---|---|---|---|
| **Zero markers over raw notes** | A clean artifact from messy input | zero-`[CONFIRM]`-is-a-defect | kit rule (no recorded instance yet) — [`REVIEWING-OUTPUT.md`](REVIEWING-OUTPUT.md) §1 |
| **PII pasted through** | Real names / hosts in the artifact | redact-before-pasting | kit rule (no recorded instance yet) — [`EXPORTS.md`](EXPORTS.md) §Redaction |

## How to add a row

1. The failure mode must have a **source** — a recorded run, the field-test findings, or a
   field-feedback issue. No source, no row (a rule without an instance goes in the last table).
2. Name the **rule** that catches it. If no rule exists, that is a **gap to file**, not a
   row to invent.
3. Link the **example** to its source line, so a reviewer can see the catch.

## Related

- [`EVIDENCE.md`](EVIDENCE.md) — the recorded catches this page generalizes
- [`REVIEWING-OUTPUT.md`](REVIEWING-OUTPUT.md) — run the checks on your own artifact
- [`../tests/results/`](../tests/results/) — the recorded runs
- [`../field-test/FINDINGS.md`](../field-test/FINDINGS.md) — the field-test review
