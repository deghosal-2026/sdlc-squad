# Destination contracts — GitHub · Jira · Confluence

The **paste-destination** contracts behind every skill's `## Import target` block: what
each destination renders, what the kit's Markdown artifacts do when they land there, and
what to keep out. This is the "compatible format" half of the kit's native-compatibility
story.

## Status (honesty first)

- **Partly observed.** The rows marked *Observed* in the ledger below were pasted for real
  into Cloud instances (the G3 run, 2026-11-23, and the X2 field-test run, 2026-11-25); every
  other statement is **derived from vendor documentation** (retrieved 2026-11-23) and carries
  `[CONFIRM: verify against your instance]`. Behavior varies by plan, editor and admin
  configuration, so test against your own instance first.
- **Binding is deferred.** The output schemas stay canonical; skills begin *emitting
  per-contract* (for example, `slice-mvp-and-stories` emitting a CSV block shaped by
  `jira.md`) only in a later minor — schema-shape work is a minor version
  (`CONVENTIONS.md` §Versioning).

## What is observed — the validation ledger

Which paths have been pasted for real, and which are still doc-derived. Every *observed*
row cites the recorded paste; every *unobserved* row is a `[CONFIRM]` until it is.

| Destination path | State | Evidence |
|---|---|---|
| GitHub issue body (GFM) | **Observed** — headings, tables, bold, lists, inline code | [`run-2026-11-23-g3-real-paste.md`](../../tests/results/run-2026-11-23-g3-real-paste.md); [`run-2026-11-25-x2-real-paste.md`](../../tests/results/run-2026-11-25-x2-real-paste.md) |
| GitHub PR description | Unobserved (only an issue body was pasted) | `[CONFIRM: paste one PR description]` |
| Jira Cloud editor paste | **Observed** — headings, bold, lists, tables; **inline code arrives as plain text** | [`run-2026-11-23-g3-real-paste.md`](../../tests/results/run-2026-11-23-g3-real-paste.md); [`run-2026-11-25-x2-real-paste.md`](../../tests/results/run-2026-11-25-x2-real-paste.md) |
| Jira CSV bulk import | **Observed** — structure imports (G3 3/3, X2 8/8); **field mapping is manual**: priority needs the instance's names, `Size` needs a custom field, dependencies drop; **a re-import duplicates** | [`run-2026-11-23-g3-real-paste.md`](../../tests/results/run-2026-11-23-g3-real-paste.md); [`run-2026-11-25-x2-real-paste.md`](../../tests/results/run-2026-11-25-x2-real-paste.md) |
| Confluence Cloud page paste | **Observed** — headings, lists, tables (G3, text extraction); bold, lists and inline code confirmed visually on one page (X2, field test 01) | [`run-2026-11-23-g3-real-paste.md`](../../tests/results/run-2026-11-23-g3-real-paste.md); [`run-2026-11-25-x2-real-paste.md`](../../tests/results/run-2026-11-25-x2-real-paste.md) |
| Jira Data Center | Unobserved | `[CONFIRM: verify on your instance]` |
| Confluence storage format (scripted pages) | Unobserved | `[CONFIRM: out of scope for a manual paste]` |
| Confluence code-block paste | Unobserved | `[CONFIRM: verify on your instance]` |

A row moves from *unobserved* to *observed* only when a real paste is recorded under
[`../../tests/results/`](../../tests/results/) — never on a doc read. The **X2** run
([`run-2026-11-25-x2-real-paste.md`](../../tests/results/run-2026-11-25-x2-real-paste.md))
re-observed GitHub, Jira (editor + CSV), and Confluence. Its apparent Confluence "styling loss"
was a **PDF-export / extraction artifact, not a render defect**: a visual check of the live
page showed bold, lists and inline code rendering correctly. That visual check covers one page
(field test 01); the other field-test pages were owner-reported, not observed.

## The files

| File | Destination | Covers |
|---|---|---|
| [`github.md`](github.md) | GitHub | Issue and PR bodies (GFM) |
| [`jira.md`](jira.md) | Jira | Ticket descriptions (editor) and bulk import (CSV) |
| [`confluence.md`](confluence.md) | Confluence | Pages (editor paste; storage format) |

## How these relate to the schemas

- `shared/output-schemas/*` define **what** an artifact contains (sections, columns, ID
  prefixes).
- `shared/destinations/*` define **how the destination renders it** (what converts, what
  breaks).
- They must agree. A schema change that alters a table or heading should be checked against
  the destination contract for the skills bound to it.

## Whoever pastes is the importer

The kit never pushes anywhere (`WHAT-THIS-IS.md`). These contracts exist so the **user's**
paste is predictable — and so the kit never claims a compatibility it has not observed.
