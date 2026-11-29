---
name: customer-discovery-and-synthesis
description: "Produces either a customer-discovery interview guide (decision, screening, past-behavior questions, no leading or hypothetical prompts) or a synthesis of pasted interview notes, transcripts or support threads into themes with counts, verbatim quotes, underlying needs and signal-vs-anecdote labels — one artifact per run. Use when a PM says \"write an interview guide\", \"what should I ask customers\", \"synthesize these notes\", or \"find themes in this feedback\"."
metadata:
  role: pmt
  status: built
  created: 2026-11-22
  output-schema: none
---

# customer-discovery-and-synthesis — interview guide or feedback synthesis

## What it produces

One artifact per run, in one of two runs. Ask which run before drafting.

- **Guide run** — a customer-discovery interview guide: the decision it informs, screening
  criteria, the conversation flow, and open past-behavior questions (never leading or
  hypothetical ones).
- **Synthesis run** — a feedback synthesis of notes the user pastes: `TH-n` themes with
  source counts, `QT-n` verbatim quotes, the underlying need per theme, and each theme
  labeled signal or anecdote.

## RACI row

`Customer discovery & synthesis` — **PMT A/R** (`shared/raci.md`); TPM I · SDM I · SDE C · UXD I · SRE — · SEC — · DAT —.

## Boundaries

- Produces evidence, not requirements: themes and quotes feed `pmt/draft-prd` §Problem &
  context. It writes no `REQ-n`, goals or solutions.
- Does not rank what it finds — that is `pmt/prioritize-asks`.
- Does not design a survey or read one back — that is `pmt/survey-design`.

## Inputs required

- Which run: guide or synthesis (user's choice)
- The decision this research informs: feature, problem or segment (user's own facts)
- Who is reachable: customers, prospects, churned users, support threads (user's own facts)
- The window that counts as recent for signal (user-stated, or `[CONFIRM: window]`)
- Synthesis run only: pasted interview notes, call transcripts or support threads, each with
  its source type and date (paste-shaped, redacted)

## Clarifying questions when inputs are missing

Ask up to 3, then draft with `[CONFIRM]`:

1. Which run is this — an interview guide, or a synthesis of notes you already have?
2. What decision changes depending on what we hear, and who can we reach?
3. (Synthesis) Can you paste the notes, transcripts or threads, with a date per source and the
   window you count as recent? I quote; I never paraphrase from memory.

## Steps

0. **Redact first.** Never as a note outside the artifact: if the paste still carries personal data, add a `Q-n` inside the artifact asking the user to remove names, emails, account IDs and hostnames before
   pasting (`docs/EXPORTS.md` §Redaction). Interviewees are P-1 … P-n in both runs.

### Guide run

1. **Pin the decision.** One line: what this research changes. No decision named → ask before
   drafting anything.
2. **Screening criteria.** Who is in, who is deliberately out (a happy user is not a churned
   user), and how to find them.
3. **The flow.** Open → their life → the problem → the past → close. Mom Test rules throughout
   (Fitzpatrick, The Mom Test): their life, not your idea; specifics in the past, not
   hypotheticals; listen more than talk.
4. **Open questions only.** "Tell me about the last time…" / "How do you handle it today?" /
   "What did that cost you?" Never "Would you use X?" — hypotheticals flatter, history is
   evidence. Compliments and pitches get deflected with "what did you try then?"
   Each question is open (not yes/no), asks one thing (one question mark), asks about a past
   episode (not "usually"), and does not presuppose the answer ("where did it stop working?"
   assumes it stopped). Logistics lines (consent, follow-up) are statements, not questions.
5. **Read-back pass.** Check every question against step 4, one by one; rewrite any that
   fails, and never write that the guide passes a rule it breaks. No leading, hypothetical
   or double-barreled questions; the guide is
   runnable by someone who was not in the room when it was written; plus: every number
   sourced or `[CONFIRM]`; ISO dates; owners named or `[CONFIRM: owner]`; only the registered
   ID prefixes (`shared/system-conventions.md` §ID prefixes); every table per the Output
   skeleton.
6. **Hand over.** Emit the guide ending with its Import-target block. Answer questions. Wait.
   Never auto-run the synthesis run or the next role's skill.

### Synthesis run

1. **Paste in, quote out.** Every claim about a customer carries a `QT-n` verbatim quote from
   the paste, with its source (P-n, date). No paraphrase-as-evidence.
2. **Cluster into themes.** Each `TH-n` carries its count as "N of M sources (by type:
   interview / ticket / thread)" — counts from the paste only.
3. **Needs, not solutions.** Each theme names the underlying need; a customer's proposed
   solution is recorded as their words, not adopted as the requirement — nor as the need
   ("to get the tracking number" is a solution; "to know where the order is without
   contacting us" is a need).
4. **Signal vs. anecdote.** Signal = ≥ [CONFIRM: minimum independent sources] (the user's definition), each describing a concrete past
   episode, within the window the user stated (`[CONFIRM: window]` if not stated). Anything
   else — single source, vague, hypothetical, or outside the window — is anecdote, labeled.
   When a counted source is unconfirmed (not quoted in the paste), state both counts — with
   and without it — and the label each count earns.
5. **Hand to the PRD.** Themes become §Problem & context evidence in `pmt/draft-prd`; quotes
   are cited inline there by `QT-n`, never re-numbered.
6. **Read-back pass.** Every quote verbatim from the paste; every count traceable; every theme
   labeled signal or anecdote against the stated definition; plus: every number sourced or
   `[CONFIRM]`; ISO dates; owners named or `[CONFIRM: owner]`; only the registered ID
   prefixes; every table per the Output skeleton.
7. **Hand over.** Emit the synthesis ending with its Import-target block. Answer questions.
   Wait. Never auto-run the next role's skill.

## Output binding

No output schema yet (`metadata.output-schema: none`). The tables below are the binding, under
the `shared/system-conventions.md` Markdown standards; quotes verbatim or `[CONFIRM: source]`.

## Output skeleton

Guide run — screening, then the flow:

| Criterion | In / Out | How to find |
|---|---|---|

| Section | Question | Probe / follow-up | Why we ask |
|---|---|---|---|

Synthesis run — themes, then quotes:

| ID | Theme | Underlying need | N of M (by type) | Signal / anecdote | Quote IDs |
|---|---|---|---|---|---|

| ID | Source (P-n, date) | Verbatim | Theme |
|---|---|---|---|

Handoff, the `## Handoff` section just before the Import target — one per run:

- (guide run) To: pmt/customer-discovery-and-synthesis, synthesis run — with the session notes · Carries: none · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]
- (synthesis run) To: [role/skill — e.g. pmt/draft-prd for problem & context, or uxd/design-flows-and-specs as trust evidence] · Carries: [TH-n / QT-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target

Confluence — the research page for this initiative.

## Worked example

`tests/pmt/customer-discovery-and-synthesis/fixture.md` — full input + expected artifact
(synthetic, both runs). Recorded run: `tests/results/run-2026-11-22-v0.1.0.md`.
