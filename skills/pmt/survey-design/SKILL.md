---
name: survey-design
description: "Produces either a survey instrument (one objective, audience and sampling plan with self-selection risk, typed questions each bias-checked, order, pre-written analysis plan) or a read-back of pasted results as counts, distributions and verbatim open-ends, never extrapolated beyond the sample — one artifact per run. Use when a PM says \"design a survey\", \"check my survey for bias\", or \"summarize these survey results\"."
metadata:
  role: pmt
  status: built
  created: 2026-11-22
  output-schema: none
---

# survey-design — survey instrument or results read-back

## What it produces

One artifact per run, in one of two runs. Ask which run before drafting.

- **Instrument run** — a survey instrument: one objective, audience and sampling plan with
  its biases, a consent/data-use line, estimated completion time, `SQ-n` typed questions each
  bias-checked, the order, a pilot step, and a pre-written analysis plan.
- **Read-back run** — a read-back of pasted results: counts and distributions per `SQ-n`,
  verbatim open-ends with counts, and what the data cannot say — never extrapolated beyond
  the sample.

## RACI row

`Survey design & results read-back` — **PMT A/R** (`shared/raci.md`); TPM I · SDM I · SDE I · UXD I · SRE — · SEC — · DAT I.

## Boundaries

- Does not interview — open-ended discovery is `pmt/customer-discovery-and-synthesis`.
- Does not rank what the results show — that is `pmt/prioritize-asks`.
- Never fields the survey or contacts respondents — the user does; the kit is offline.

## Inputs required

- Which run: instrument or read-back (user's choice)
- The one decision the survey informs (user's own facts, stated before any question is written)
- Audience and sample: who, reached how, expected n (user's own facts)
- The org's data-use and consent terms (user's own facts, or `[CONFIRM: data-use policy]`)
- Read-back run only: pasted results keyed to the instrument's `SQ-n` (paste-shaped,
  redacted); population size and sampling method only if the user wants margins

## Clarifying questions when inputs are missing

Ask up to 3, then draft with `[CONFIRM]`:

1. Which run is this — a new instrument, or a read-back of results you have?
2. What one decision does this survey inform, and who is sampled, reached how, at what
   expected n?
3. (Read-back) Can you paste the results keyed to the questions — and, only if you want
   margins of error, the population size and sampling method?

## Steps

0. **Redact first.** Never as a note outside the artifact: if the paste still carries personal data, add a `Q-n` inside the artifact asking the user to remove names, emails, account IDs and hostnames before
   pasting results or open-ends (`docs/EXPORTS.md` §Redaction); respondents are P-1 … P-n.

### Instrument run

1. **State the objective, singular.** One question this survey answers. Two objectives → two
   surveys, run separately. When the input carries two, this instrument states one and
   raises the second as a `Q-n` (a separate survey); never join them with "and".
2. **Audience and sampling.** Who, how reached, expected n (user's or `[CONFIRM: n]`). Name
   the sampling biases and what offsets each: self-selection (who answers surveys is already
   an unrepresentative slice) and survivorship (sampling only current or happy users misses
   the churned).
3. **Typed questions.** Each `SQ-n` with its type — single-select / multi-select / rating
   scale / open text — and a **bias check** line: leading framing, double-barrelled ("fast
   *and* easy" answers nothing), loaded assumptions. Rating scales state both endpoints
   ("[low endpoint] = …, [high endpoint] = …"). A question that asks about a time window
   ("last month", "in the past year") is flagged in its bias check as a recall-bias risk
   (respondents misremember over the window).
4. **Order.** Screeners first — when the objective names a target group and the input gives
   no screener, write one (`Proposed:`) that admits only that group; easy before sensitive, non-screening demographics last
   (answers change once the respondent knows what the survey wants). A question used to cut
   the results (not to screen anyone out) is named a segmenting question, in those words.
5. **Consent and length.** A consent/data-use line at the top — what is collected, who sees it,
   how long it is kept (user's terms or `[CONFIRM: data-use policy]`) — and the estimated
   completion time (`[CONFIRM: timed in pilot]` until piloted).
6. **Pilot / soft launch.** Field to a small group first (`[CONFIRM: pilot size]`); check
   completion time, confusing wording and drop-off points; revise before full launch.
7. **Analysis plan.** Which cuts answer the objective; how missing data is treated. Written
   before fielding — a survey analyzed ad hoc answers whatever the cutter wanted. No margins
   of error or significance unless the user supplies population size and sampling method.
8. **Read-back pass.** Every question passes its bias check; nothing double-barrelled or
   leading; screeners first; consent line and completion time present; plus: every number
   sourced or `[CONFIRM]`; ISO dates; owners named or `[CONFIRM: owner]`; only the registered
   ID prefixes (`shared/system-conventions.md` §ID prefixes); every table per the Output
   skeleton.
9. **Hand over.** Emit the instrument ending with its Import-target block. Answer questions.
   Wait. Never auto-run the read-back run or the next role's skill.

### Read-back run

1. **Counts from the paste only.** Per `SQ-n`: n and the distribution as counts, and the
   cross-tabs the analysis plan named, as pasted — each traced to the paste. Never extrapolate a sample to a population.
2. **Quote the open ends** verbatim, with their counts.
3. **State the biases.** Self-selection and survivorship caveats, labeled in the artifact,
   plus the recall-bias risk of every question with a time window. No
   margins of error or significance unless the user supplied population size and sampling
   method.
4. **State what the data cannot say** — the survey's limits as a labeled section, not a
   footnote.
5. **Read-back pass.** Every count traces to the paste; every open end verbatim; no
   extrapolation; plus: every number sourced or `[CONFIRM]`; ISO dates; owners named or
   `[CONFIRM: owner]`; only the registered ID prefixes; every table per the Output skeleton.
6. **Hand over.** Emit the read-back ending with its Import-target block. Answer questions.
   Wait. Never auto-run the next role's skill.

## Output binding

No output schema yet (`metadata.output-schema: none`). The tables below are the binding, under
the `shared/system-conventions.md` Markdown standards; every result traces to the paste or
`[CONFIRM]`.

## Output skeleton

Instrument run:

| ID | Type | Wording | Options / endpoints | Bias check | Maps to objective |
|---|---|---|---|---|---|

Read-back run — response, distributions, cross-tabs, then open ends:

| Invited | Responded | Response rate |
|---|---|---|

| ID | n | Distribution (counts) | Source |
|---|---|---|---|

| Cut | Segment | n | Distribution (counts) | Source |
|---|---|---|---|---|

| ID | Verbatim | Count |
|---|---|---|

Handoff, the `## Handoff` section just before the Import target — one per run:

- (instrument run) To: pmt/survey-design, read-back run — with the responses export · Carries: [SQ-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]
- (read-back run) To: [role/skill — e.g. uxd/design-flows-and-specs or pmt/draft-prd as trust evidence] · Carries: [SQ-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target

Confluence — the research page for this initiative.
Also (instrument run): the instrument's question table is paste-ready for the survey tool.

## Worked example

`tests/pmt/survey-design/fixture.md` — full input + expected artifact (synthetic, both runs).
Recorded run: `tests/results/run-2026-11-22-v0.1.0.md`.
