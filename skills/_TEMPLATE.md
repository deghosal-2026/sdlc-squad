---
name: [kebab-case-skill-name]
description: [Third person — what one run produces AND when to use it, with trigger phrases a user would type. ≤ 1024 chars.]
metadata:
  role: [pmt | tpm | sdm | sde | uxd | sre | sec | dat]
  status: [planned | in-progress | built]
  created: YYYY-MM-DD
  output-schema: [shared/output-schemas/<schema>.md | none]
---

<!--
SKILL TEMPLATE — the canonical skill format.

To add a skill: create skills/<role>/<skill-name>/SKILL.md from this file, fill
every [bracketed] slot, delete this comment block, then bind the skill to its
row(s) in shared/raci.md and add its prompt to usage/prompts-<role>.md.
A shipped skill contains no [brackets].

Standing rules for every SKILL.md:
- Frontmatter: CONVENTIONS.md §Frontmatter. name (kebab-case, matches the folder);
  description (third person: what one run produces AND when to use it, with the
  phrases a user would type; ≤ 1024 chars); under metadata: role, status, created,
  output-schema (the bound schema path, or none). It must start on line 1, so this
  comment sits below it.
- Steps live here; persona lives in roles/<role>.md. Never restate the persona.
- Output binds to the schema named in metadata.output-schema. A new skill
  adds its schema in the same change; "table rules" alone is not a binding.
  Never invent a second schema.
- status flips to built only when the skill's fixture exists AND its recorded
  run is logged under tests/results/.
-->

# [skill-name] — [one-line artifact name]

## What it produces

[One artifact per run, named and bound. If a run could produce two, it is two
skills or two runs — say which, and ask which run before drafting.]

## RACI row

`[row name from shared/raci.md]` — **[ROLE] A/R** (`shared/raci.md`); [other
roles' C/I cells, verbatim from the matrix — every cell, checked against it].

## Boundaries

[The neighbouring skill this one must not do, and where that work goes
(e.g. "Gates the launch; does not author the deploy sequence — that is
`sde/deploy-plan-and-release`").]

## Inputs required

- [Every input the skill needs before it can run; mark which are paste-shaped
  and which come from the user's own facts]

## Clarifying questions when inputs are missing

Ask up to 3, then draft with `[CONFIRM]`:

1. [A question that asks for a missing **input** — never for the skill's own
   analysis or conclusion]

## Steps

0. **Redact first.** [Only when inputs can carry customer or personal data:]
   never as a note outside the artifact — if the paste still carries personal data, add a `Q-n` inside it asking the user to remove names, emails, account IDs and hostnames before
   pasting (`docs/EXPORTS.md` §Redaction); refer to people as P-1 … P-n.
1. **[Verb.]** [One step. Each step is checkable. No numbers in step text —
   write `[target]` / `[CONFIRM: …]`, because examples in steps get copied
   into artifacts.]
[…]
N-1. **Read-back pass.** [The skill's own checks], plus: every number sourced
   or `[CONFIRM]`; ISO dates; owners named or `[CONFIRM: owner]`; only the
   registered ID prefixes (`shared/system-conventions.md` §ID prefixes); every
   table per the Output skeleton.
N. **Hand over.** Emit the artifact ending with its Import-target block.
   Answer questions. Wait. Never auto-run the next role's skill.

[A skill with two runs repeats the read-back / hand-over pair for each run.]

## Output binding

[The schema file named in `metadata.output-schema` — verbatim reference, never
a re-invention. A skill without a schema yet says so and lists its tables in
the Output skeleton below.]

## Output skeleton

[Every table the artifact emits, with its header row exactly as the schema
gives it, so the steps, the fixture and the schema cannot drift.]

## Import target

[One primary destination, per `shared/system-conventions.md` (one primary
import target); optionally one `Also:` line for a section pasted elsewhere.]

## Worked example

[`tests/<role>/<skill-name>/fixture.md`] — full input + expected artifact
(synthetic end to end). Recorded run:
[`tests/results/run-[date].md`] — updated whenever the bound schema changes.
