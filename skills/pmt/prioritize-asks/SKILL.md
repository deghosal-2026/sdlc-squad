---
name: prioritize-asks
description: "Turns a pile of asks (tickets, sales and exec requests, survey themes, interview needs) into a deduplicated, clustered list ranked on a stated framework — RICE by default or the org's own — with the basis for every factor shown, effort from SDM/SDE or [CONFIRM], and an explicit tail of what was not ranked and why. Use when a PM says \"prioritize these requests\", \"rank the asks\", \"RICE score this\", or \"we have more asks than capacity\"."
metadata:
  role: pmt
  status: built
  created: 2026-11-22
  output-schema: none
---

# prioritize-asks — ranked ask list from any pile of requests

## What it produces

A **ranked ask list**: the pile normalized into `ASK-n` rows, deduped, clustered, scored on a
stated framework (RICE by default: Reach × Impact × Confidence ÷ Effort; or the org's own),
ranked with the basis for every factor — plus the explicit tail: what is not ranked, and why.

## RACI row

`Ask intake & prioritization` — **PMT A/R** (`shared/raci.md`); TPM C · SDM C · SDE C · UXD I · SRE I · SEC I · DAT I.

## Boundaries

- Never estimates effort — effort comes from SDM/SDE or stays `[CONFIRM: SDE/SDM estimate]`.
- Ranks; does not commit. Sequencing is `tpm/program-roadmap-and-deps`; sprint commitment is
  `sdm/sprint-planning-and-capacity`.
- Does not run discovery on vague asks — they go to the tail, pointed at
  `pmt/customer-discovery-and-synthesis`.

## Inputs required

- The raw pile: support tickets, sales requests, exec asks, survey themes, interview needs —
  verbatim, with source, who asked and date (paste-shaped, redacted)
- The ranking framework: the org's own, or RICE (user's choice)
- Effort per cluster from SDM/SDE (supplied, or the no-effort path below)
- Constraints: committed roadmap, deadlines (user's own facts)

## Clarifying questions when inputs are missing

Ask up to 3, then draft with `[CONFIRM]`:

1. Can you paste the asks verbatim, each with its source, who asked and the date?
2. Which framework does the org rank on — or shall I use RICE? Over what period is reach
   counted?
3. Do you have effort estimates from SDM/SDE? If not, I rank on a pre-score and mark effort
   `[CONFIRM: SDE/SDM estimate]`.

## Steps

0. **Redact first.** Never as a note outside the artifact: if the paste still carries personal data, add a `Q-n` inside the artifact asking the user to remove names, emails, account IDs and hostnames before
   pasting (`docs/EXPORTS.md` §Redaction); refer to people as P-1 … P-n.
1. **Normalize the pile.** One `ASK-n` row per raw ask: source · who asked · verbatim · date.
   Verbatim never overrides redaction: an email, phone or account ID inside an ask is masked
   (`[email]`), and "who asked" is the company or role, not a personal contact.
   Verbatim, not summarized — a paraphrase is PMT's opinion wearing a customer's shirt.
   *Who asked* is the name or `P-n` the input gives; an asker the input does not identify
   is `[CONFIRM: who asked]`, never a newly minted `P-n`.
2. **Dedupe and cluster.** Same ask in three costumes → one cluster, naming the `ASK-n` merged
   and the sources counted.
3. **State the framework.** The org's own if supplied; otherwise RICE (RICE, per Intercom; the
   org's own framework replaces it). Reach: people per [CONFIRM: period] from the pile. Impact
   per person: 3 massive / 2 high / 1 medium / 0.5 low / 0.25 minimal. Confidence: 100% high /
   80% medium / 50% low. Effort: person-months from SDM/SDE. Write the framework and this
   full legend, every factor's scale, on its own line before the Ranked list — labels inside
   score cells do not replace it.
4. **Label the moonshots.** Anything the user rates below 50% confidence is labeled
   "<50% — moonshot" and moved to the tail — labeled, not scored, not ranked into silence.
5. **Score with arithmetic shown.** Every R/I/C/E cell carries its basis ("reach: [n] per
   [period] from [paste]"), or `[CONFIRM]` if the pile does not carry it. Scores computed,
   never vibes.
6. **No-effort path.** If Effort is not supplied, compute R × I × C as a pre-score, mark E
   `[CONFIRM: SDE/SDM estimate]`, rank by pre-score, and label the ranking "final rank pending
   effort".
7. **Rank — and keep the ranking honest.** A high score ranks it, not ships it: dependencies
   and table-stakes are called out as out-of-order trade-offs, explicitly. RICE is a ranking,
   not a verdict.
8. **Write the tail.** What is not ranked and why — too vague, needs discovery, moonshot,
   needs SDM's cost estimate first — with the next step and its owner. Silence here is the
   failure mode.
9. **Read-back pass.** Every score traceable; every quote verbatim; the tail present; no effort
   invented; plus: every number sourced or `[CONFIRM]`; ISO dates; owners named or
   `[CONFIRM: owner]`; only the registered ID prefixes (`shared/system-conventions.md` §ID
   prefixes); every table per the Output skeleton.
10. **Hand over.** Emit the artifact ending with its Import-target block. Answer questions.
    Wait. Never auto-run the next role's skill.

## Output binding

No output schema yet (`metadata.output-schema: none`). The tables below are the binding, under
the `shared/system-conventions.md` Markdown standards; scores are arithmetic on user-supplied
inputs, shown.

## Output skeleton

Normalized pile:

| ID | Source | Who asked | Verbatim | Date |
|---|---|---|---|---|

Clusters:

| Cluster | Asks merged (ASK-n) | Sources |
|---|---|---|

Framework: [name] · Reach: [unit per period] · Impact: [scale] · Confidence: [scale] ·
Effort: [unit]

Ranked list:

| Rank | Cluster | R | I | C | E | Score | Basis per factor |
|---|---|---|---|---|---|---|---|

Out-of-order trade-offs: … · Ranking status: [final / final rank pending effort]

Tail:

| Cluster | Why not ranked | Next step | Owner |
|---|---|---|---|

Handoff, the `## Handoff` section just before the Import target:

To: [role/skill — e.g. tpm/program-roadmap-and-deps, or pmt/draft-prd for the top cluster] · Carries: [ASK-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target

Confluence — the intake / prioritization page for this product area.
Also: each ranked row can seed a Jira candidate ticket, copied by hand.

## Worked example

`tests/pmt/prioritize-asks/fixture.md` — full input + expected artifact (synthetic).
Recorded run: `tests/results/run-2026-11-22-v0.1.0.md`.
