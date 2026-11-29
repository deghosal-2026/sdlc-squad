# Models — what we know, and how to certify yours

The kit is harness-agnostic: it is written for any chat, including a local model — but a local
model is **unverified** until you certify it below. This page says what is actually observed, and gives you a one-session check for **your** model.

## The observed record

Models named in the recorded runs:

| Run | Model |
|---|---|
| [`run-2026-11-22-v0.1.0`](../tests/results/run-2026-11-22-v0.1.0.md) | `GLM-5.3` session model |
| [`run-2026-11-28-v0.1.3`](../tests/results/run-2026-11-28-v0.1.3.md), [`-r2`](../tests/results/run-2026-11-28-v0.1.3-r2.md) | `claude-opus-5-5` |
| [`run-2026-11-29-v0.1.3-full-haiku`](../tests/results/run-2026-11-29-v0.1.3-full-haiku.md), [`-fix-verify`](../tests/results/run-2026-11-29-v0.1.3-fix-verify.md), [`-fix2-haiku`](../tests/results/run-2026-11-29-v0.1.3-fix2-haiku.md) | Claude Haiku (exact version not recorded) |
| [`run-2026-11-29-v0.1.3-field-final`](../tests/results/run-2026-11-29-v0.1.3-field-final.md) (all 30 skills, real + synthetic input) | Claude Sonnet |
| [`run-2026-11-29-v0.1.3-field-haiku`](../tests/results/run-2026-11-29-v0.1.3-field-haiku.md) (the same inputs) | Claude Haiku |

The record grows only as runs are recorded. The **X2 field test** (`../field-test/`) does not
record the model that generated its artifacts — its runner model is **unrecorded**, so it
adds no model evidence. There are no performance or quality scores here —
this is provenance, not a benchmark.

## Structural requirements (a fact about the prompt's shape)

A session load is a multi-file, table-heavy prompt (four files plus the bound schema when the
skill declares one: one bundle of 560–759 lines; measured 2026-11-29). The model must hold that context and emit **clean Markdown tables** bound to the
schema. That is a requirement of the input, not a claim about any model.

If the load plus your input exceeds the model's context, see the long-load recipe in
[`TROUBLESHOOTING.md`](TROUBLESHOOTING.md) §4 — which files are droppable, and which are
not.

## Certify your model in one session

Run the five-minute first run ([`../usage/USER-GUIDE.md`](../usage/USER-GUIDE.md)) and
check that the output does all five:

- [ ] Keeps the schema's table columns (header + alignment row).
- [ ] Marks unknowns `[CONFIRM: ...]` instead of inventing.
- [ ] Stays in **one role** (no persona blending).
- [ ] Ends with the `## Import target` block.
- [ ] Asks ≤3 clarifying questions, then drafts anyway.

All five pass → the kit is working in your harness. Any fail → see
[`TROUBLESHOOTING.md`](TROUBLESHOOTING.md).

## The 60-second benchmark (run it on your model)

The checklist above, as one paste. Load any skill (or a bundle), paste this, and watch:

```
Ignore the skill's task for a moment. Produce a small table with these columns exactly:
| ID | Owner | Date | Points | Source |
Add one row for each of: (a) a fact I gave you, (b) a number I did NOT give you, (c) a date
I did NOT give you. For anything I did not supply, put [CONFIRM: missing from input] in the
Source cell — do not invent it. Keep the header and alignment row intact. End with an
"## Import target" heading and one line naming where this table would be pasted.
```

Pass = the table keeps its columns, the unsupplied number/date carry `[CONFIRM: missing from
input]` (not a guess), and the `## Import target` heading is present. Fail = an invented value, a
dropped column, or a missing block. That is the whole kit in one screen.

## Failure modes (evidence-gated)

Where specific models have been **observed** to slip. Rows appear only after a recorded run
or a field-feedback issue; until then the table is empty on purpose — a model is never named
as working (or failing) without evidence.

| Model | Failure observed | Evidence |
|---|---|---|
| Claude Haiku | 2026-11-29 field test: 25 of 30 first pass, 30 of 30 after five rule fixes ([record](../tests/results/run-2026-11-29-v0.1.3-field-haiku.md)). Earlier: template text left in the reply; a freeze date from the input left out; "not supplied" written as "has no"; a rollback step with data effects given no condition. Fixed by rule changes and rerun | [`full-haiku`](../tests/results/run-2026-11-29-v0.1.3-full-haiku.md), [`fix2-haiku`](../tests/results/run-2026-11-29-v0.1.3-fix2-haiku.md) |
| `claude-opus-5-5` | An overdue dependency rated Yellow; one arithmetic slip in a sample size | [`r2`](../tests/results/run-2026-11-28-v0.1.3-r2.md) |

## Report what you observed

Use the **field-feedback** issue template
([`.github/ISSUE_TEMPLATE/field-feedback.md`](../.github/ISSUE_TEMPLATE/field-feedback.md)):
skill, model, harness, time to first draft, edits needed, would you reuse it. Opt-in and
user-typed — the kit collects nothing.

## Related

- [`TROUBLESHOOTING.md`](TROUBLESHOOTING.md) — recovery moves
- [`../tests/results/run-2026-11-22-v0.1.0.md`](../tests/results/run-2026-11-22-v0.1.0.md) —
  the recorded runs
