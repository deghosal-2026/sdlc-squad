---
name: record-decision
description: "Produces one architecture decision record (ADR) for one technical decision: the context and forces with their sources, the choice in one or two sentences (or \"pending: the user decides\" when the decision is still open), its consequences, and every alternative with the reason it was not chosen. Use when a design choice deserves its own record, or an SDE says \"write an ADR\", \"record this decision\", \"decision log entry\", or \"why did we pick X over Y\"."
metadata:
  role: sde
  status: planned
  created: 2026-11-28
  output-schema: shared/output-schemas/decision-record.md
---

# record-decision — one architecture decision record (ADR)

## What it produces

One decision record bound to `shared/output-schemas/decision-record.md`, for **one**
technical decision: Context · Decision · Consequences · Alternatives considered, ending in its
Import target. It omits the schema's **Options** table, which is for costed scope cuts
(`sdm/scope-cut-and-tradeoffs`). A decision to do nothing is still a decision and gets a
record. Two decisions are two runs: ask which one this run records before drafting.

## RACI row

`Technical design & breakdown` — **SDE A/R** (`shared/raci.md`); PMT C · TPM I · SDM C · UXD I · SRE C · SEC C · DAT I.

## Boundaries

- Records a decision; does not take it. The user decides; the record says who the deciders
  are, by name or `[CONFIRM: names]`.
- Adds no decision right. It covers decisions the `Technical design & breakdown` row already
  gives SDE. A decision another row governs (requirements and non-goals, scope cuts,
  dependency commitments) is that role's record: requirements go to `pmt/draft-prd`, costed
  scope options to `sdm/scope-cut-and-tradeoffs`, dependency dates to
  `tpm/program-roadmap-and-deps`.
- Does not write the design. The design (`sde/technical-design-and-breakdown`) lists
  alternatives in its own table; this skill takes one of those choices and records it on its
  own. It mints no `FM-n` or `T-n`; it cites the design's IDs verbatim.
- Does not investigate. When the options still need evidence gathered, the record stays
  "pending: the user decides" and names the missing evidence as `[CONFIRM]`.

## Inputs required

- The decision: the question being decided, and the choice taken if it was taken (user's
  facts)
- The forces: the requirements (`REQ-n`), constraints and dates behind the decision, with
  their sources (paste)
- The alternatives the team weighed, each with its reason, where they exist (user's facts or
  the design's Alternatives table, pasted)
- The consequences the team expects: what gets easier, what gets harder, the follow-ups
  (user's facts or the design's Rollback and Open questions, pasted)
- Owner and deciders, by name (user's facts)
- Where the team keeps ADRs: the Confluence decision log, or Git as `docs/adr/NNNN-<slug>.md`
  with its number (user's facts)

## Clarifying questions when inputs are missing

Ask up to 3, then draft with `[CONFIRM]`:

1. Which single decision does this record cover, and has a choice been taken yet?
2. Which alternatives were weighed, and what was the reason each was not chosen?
3. Who owns the record and who decides, and do you keep ADRs in Confluence or in Git?

## Steps

0. **Redact first.** Never as a note outside the artifact: if the paste still carries
   personal data, credentials or internal hostnames, write a `[CONFIRM: redact before
   sharing]` in the Context asking the user to remove them before the record is shared
   (`docs/EXPORTS.md` §Redaction). The schema has no Open questions section, so the request
   goes where the fact sits.
1. **Pin the one decision.** State the question in the title as `Decision: [title]`. If the
   input carries two decisions, record the one the user named and leave the other out; a
   second decision is a second run.
2. **Name the mode.** A choice the input names → the Decision states it. Options with no
   choice → the Decision reads "pending: the user decides". Status is `Proposed` unless the
   input states another status; the user ratifies.
3. **Write the Context.** The forces: the requirement served, the constraints, the dates, and
   what forced a decision now. Each force names its source (`REQ-n`, the design, the
   roadmap, the paste). A force the input does not give is not written.
4. **Write the Decision.** One or two sentences naming what was chosen over what. Restating
   the goal is not a decision: if the input gives no choice between options, list the options
   it implies as `Proposed:` alternatives and read "pending: the user decides". The why lives in the Context, not here.
5. **Write the Consequences.** What becomes easier, what becomes harder, the follow-ups —
   only those the input supplies. Text the input gives verbatim (a design's Rollback, an
   upstream ID) is copied character for character. An open question that bears on the
   decision is a follow-up with its `[CONFIRM: ...]`, never answered here.
6. **Fill Alternatives considered.** One row per alternative the input names, with the reason
   it was not chosen, from the input. Add no alternative the input does not name. With none
   named, write a single row saying none was considered in the input.
7. **Fill the header line.** Date from the input or `[CONFIRM: date]`; Owner and Deciders by
   name or `[CONFIRM: name]` / `[CONFIRM: names]`, never a role title.
8. **Read-back pass.** One decision; the Decision is one or two sentences or "pending: the
   user decides"; no Options table; every alternative carries a reason; every force and
   consequence traces to the input or is `[CONFIRM]`; verbatim copies unchanged. Plus: every
   number sourced or `[CONFIRM]`; ISO dates; owners are people or `[CONFIRM: owner]`; only the
   registered ID prefixes (`shared/system-conventions.md` §ID prefixes); every table per the
   Output skeleton.
9. **Hand over.** Write the `## Handoff` line (To · Carries · Open, every `[CONFIRM]` once), then
   emit the record ending with its Import-target block. Answer questions.
   Wait. Never auto-run the next role's skill.

## Output binding

`shared/output-schemas/decision-record.md` — a technical decision, without the Options
table (the schema's "Otherwise omit this section and use Alternatives considered").

## Output skeleton

```markdown
# Decision: [title]

Kit 0.1.3 · Skill sde/record-decision · Schema decision-record@0.1.3

> Status: Proposed · Date: YYYY-MM-DD · Owner: [CONFIRM: name] · Deciders: [CONFIRM: names]

## Context
[The forces, each with its source; what forced a decision now.]

## Decision
[The choice in one or two sentences, or "pending: the user decides".]

## Consequences
[What becomes easier; what becomes harder; follow-ups.]

## Alternatives considered
| Option | Why not |
|---|---|

## Handoff
To: [role/skill — the deciding role, or the skill that acts on the choice] · Carries: [the IDs the decision moves] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
Confluence — the decision log.
```

## Import target

Confluence — the decision log.

A team that keeps ADRs in Git names `docs/adr/NNNN-<slug>.md` instead (the number from the
user, or `[CONFIRM: ADR number]`). One target per run either way.

## Worked example

`tests/sde/record-decision/fixture.md` — full input + expected artifact (synthetic, from the
canonical story). Recorded run: none yet; the skill stays `planned` until one is logged under
`tests/results/`.
