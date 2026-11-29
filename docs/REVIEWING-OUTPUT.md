# Reviewing an artifact before you paste it

A skill hands you one Markdown artifact. Your job before it ships is a short,
mechanical review — the same discipline the kit applies to itself. Think of it as a
**scorecard you run locally, for free, with nothing leaving your machine**.

## 0. Run the linter (one command)

Needs a clone of the repo (`git clone https://github.com/deghosal-2026/sdlc-squad`); the scripts
are not in the pip package. Save the reply as `reply.md`, then from the clone:

```
python3 scripts/lint-artifact.py reply.md --skill <role>/<skill>
```

A clean run prints only the marker count and exits 0:

```
reply.md:0: U-CONFIRM 5 [CONFIRM] marker(s)
```

A finding names the line and the rule, and exits 1:

```
reply.md:29: U-CONFIRM malformed marker: [slot: CONFIRM]
```

It reports shape problems by line: chat text before the title or after the Import target,
table headers that differ from the schema, non-ISO dates, unhyphenated IDs, malformed
`[CONFIRM]` markers, HTML, emoji, and owner cells holding a role title. It also counts the
`[CONFIRM]` markers. Clean output means the shape is right, not that the content is true;
the steps below are still yours.

## 1. Triage every `[CONFIRM]`

Markers are not failures — they are the kit refusing to invent. Sort them:

| Bucket | Meaning | Action |
|---|---|---|
| **Blocks a decision** | The recommendation can't be made without it (a size, a date, an owner) | Resolve now, or the artifact isn't decision-ready |
| **Needed before implementation** | Fine for review, fatal for build | Resolve before the work starts |
| **Can be filled later** | Formatting-completion, non-load-bearing | Fill whenever — or leave it |

An artifact with **zero `[CONFIRM]`s and zero user-supplied inputs** is a defect — something
was invented (`../CONVENTIONS.md`, honesty discipline). Go find it before you trust it.

**The converse is also true — a clean artifact is sometimes correct.** Zero markers is the
*right* answer when you supplied every fact (a structured backlog export, a filled roster, a
prior artifact) and the artifact used them. The defect rule flags **unexplained** cleanliness
over thin notes, not cleanliness itself. Ask one question: *did I paste the facts this
artifact claims?* If yes, clean is fine. If you pasted raw notes and still got zero markers,
something was invented.

## 1b. Accept or reject every `Proposed:` item

Where your input had no design choice (a mechanism, a state, a metric definition, a rollout
method), the skill proposes one and labels it `Proposed:` with a reason. Decide each: keep it
(delete the label), change it, or remove it. Nothing labelled `Proposed:` is a fact or a
decision until you make it one. If a proposal reads as fact anywhere else in the artifact,
treat that as a defect.

## 2. Verify the high-impact facts

Before pasting, check the cells that would hurt if wrong:

- **Dates** are ISO (`YYYY-MM-DD`) and come from your input, not the model.
- **Owners** are real names — never a role title wearing a person's clothes.
- **Numbers** each carry a source (a paste, a quote) or a `[CONFIRM]`. Arithmetic is
  *shown*, not asserted (the capacity tables are the exemplar).
- **High-impact claims** — value, risk ratings, milestone dates — are the first things to
  inspect. A polished artifact can still be wrong.

## 3. Schema checks

The artifact is bound to a schema — the skill's bound file in
[`../shared/output-schemas/`](../shared/output-schemas/), or, for a skill that declares
`output-schema: none`, its own `## Output skeleton`. Check the shape before the content:

- **Columns exactly per the bound schema or Output skeleton** — same headers, same order, no
  added or dropped columns.
- **IDs use registered, hyphenated prefixes** (`REQ-1`, `MS-2`, `DEP-3` — not `REQ1`, not an
  unregistered prefix), per [`../shared/system-conventions.md`](../shared/system-conventions.md)
  §ID prefixes.
- **The `## Import target` block is present** and names one primary destination (plus at most
  one `Also:` line).
- **Failure-mode Detection is never `—` and never just a test** — each row names a metric,
  condition, log, or event.
- **The stories table holds stories only**, and every row's *Serves* cell is filled (the
  `REQ-n` it serves, or `[CONFIRM: source]`). An Epic goes in the epic record, not a row.
- **The PRD references the roadmap's `MS-n` and asserts no dates** — milestone sequence is the
  TPM's call.
- **`DEP-n` come from the TPM roadmap** — a story, design or RAID references them verbatim and
  never mints its own; a missing one is `[CONFIRM: DEP-n from the program roadmap]`.
- **Sums re-added** — re-add every total (capacity, effort, counts) yourself; a total that does
  not match its rows is a defect.

## 4. Facts, assumptions, and the claims behind them

Each material statement is one of four kinds. The playbook's read-back separates them; your
review enforces it:

- **Source-backed fact** — carries its paste or quote. (Trust it; the source is visible.)
- **Calculation** — arithmetic shown from inputs. (Check the inputs once; re-add the sum.)
- **Assumption / inference** — the model's judgment, a guess that changes execution if it is
  wrong. Labeled as such, never dressed as a fact.
- **Open question** — a `Q-n`. (A deliverable, not an apology.)

High-impact guesses must be **inline-marked, not buried in prose**: a target release date, a
dependency owner, a migration/lock behavior, a capacity assumption. If you can't tell which
kind a sentence is, treat it as an assumption and mark it — a fact with no visible source is
an assumption wearing a fact's clothes.

### Tag what backs each claim (review by exception)

For a long or high-stakes artifact, annotate as you read with one tag syntax,
`[source: …]` — then read only the claims that lack one:

| Tag | Means |
|---|---|
| `[source: notes]` | came from the input you pasted |
| `[source: prd-draft]` | came from another artifact — name it |
| `[source: org-glossary]` | came from your `my-org.md` / the glossary |
| `[CONFIRM: missing from input]` | nothing backs it yet |

Review by exception: the claims to inspect are exactly those **without a valid tag**, or
carrying `[CONFIRM: missing from input]`. (A schema-level provenance field is future work;
the tag is a reviewer's habit today.)

## 5. Resolving a `[CONFIRM]` on revision

When you fill one in:

1. Replace the marker with the **fact and its source** — not just the value.
2. Keep a short "**resolved in this revision**" list at the bottom of the artifact.
3. Leave the still-unresolved markers triaged by bucket (step 1).

A schema-level marking convention is future work; the practice above is yours to keep now.

## 6. Check for PII before it leaves your session

The artifact may carry facts that should not travel. Scan it before it goes anywhere:

| Replace | With |
|---|---|
| Real names | `PERSON-A`, `PERSON-B`, … |
| Email addresses | `[EMAIL]` |
| Tokens, keys, connection strings | `[REDACTED]` |
| Customer / account identifiers | `CUST-1`, `CUST-2`, … |
| Internal hostnames / URLs | `[INTERNAL-URL]` |

Full recipe: [`EXPORTS.md`](EXPORTS.md#redaction--make-it-mechanical) §Redaction. `scripts/scrub.py` flags common
shapes (emails, phone numbers, keys, your deny-list), but a clean result is not proof: this
check stays yours. Redact, don't drop: a missing row
becomes a `[CONFIRM]` about the plan, not about a person.

## 7. Why every playbook ends with a read-back

Each skill runs a **read-back pass** on itself before handing over — every number sourced,
tables shaped, `[CONFIRM]`s placed. Your review is the second pass: the model checked
itself against the schema; you check it against **your reality**.

Before pasting source material *into* a chat, run the scrubber:
[`EXPORTS.md`](EXPORTS.md) §Redaction.

## Optional: lint your saved artifacts before each commit

If you keep artifacts in your own Git repo and have a clone of this kit, save this as
`.git/hooks/pre-commit` in **your** repo, make it executable, and edit the three values. The
kit installs nothing.

```sh
#!/bin/sh
KIT=$HOME/sdlc-squad                      # your clone of the kit
FILE=docs/standup.md                      # the artifact you keep
SKILL=sdm/standup-execution               # the skill that produced it
python3 "$KIT/scripts/lint-artifact.py" "$FILE" --skill "$SKILL" --quiet
```

A finding stops the commit. The linter checks shape only, not whether a number is right.
`python3 "$KIT/scripts/confirm-ledger.py" docs/` lists what is still `[CONFIRM]`.

## Related

- [`../CONVENTIONS.md`](../CONVENTIONS.md) — the honesty discipline in full
- [`ANTI-PATTERNS.md`](ANTI-PATTERNS.md) — the failure modes these checks catch
- [`EXPORTS.md`](EXPORTS.md#redaction--make-it-mechanical) §Redaction — the PII check in full, so what you paste back is safe
- [`TROUBLESHOOTING.md`](TROUBLESHOOTING.md) — when the artifact is malformed, not just incomplete
