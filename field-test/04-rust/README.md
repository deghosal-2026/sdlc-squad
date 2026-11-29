# 04 — rust-lang/rust

The Rust language & compiler. An RFC-driven language project with release milestones —
the cleanest example of "problem statement → design → implementation".

| Field | Value |
|---|---|
| Repo | `rust-lang/rust` |
| Stars | 122,413 |
| License | Apache-2.0 / MIT |
| Language | Rust |
| Last push | 2026-11-25 |
| Open issues | 12,646 |

*(Live metadata fetched 2026-11-25 via the GitHub API.)*

## Why it qualifies

- **Popular & active** — 122k stars, pushed the day this field test was created.
- **Milestones (PMT/TPM material)** — release milestones (`1.x`) with due dates.
- **Design docs** — RFCs live in `rust-lang/rfcs` (Motivation, Guide-level explanation,
  Reference-level explanation, Drawbacks, Alternatives, Unresolved questions).
- **Ground truth** — the RFC + the tracking issue + the merged compiler PRs.

## The feature

`[CONFIRM: select an RFC that was accepted and implemented, so the design and the merged
PRs exist to score against.]`
→ corrected 2026-11-28: selected — **RFC 3137, `let-else`** (Rust issue #87335).

Selection criteria:
- a clear user-facing motivation (PMT);
- an implementation split across compiler crates (TPM/SDE);
- an RFC with test/edition implications (SDE tests).

## Input quality & leakage

- **Input quality: rich.** The raw input is the RFC's **Motivation** — a full problem statement with examples and a measured refactor.
- **Leakage risk: medium.** The Motivation is a section of the RFC (the design); the originating issue would be a cleaner input.
  → corrected 2026-11-28: **high.** The artifacts carry the RFC's expression restrictions, the `irrefutable_let_patterns` lint, the or-pattern rule, the non-goals, and issue #87335, all found only in `answer-key.md`.

## Sources

- Repo: https://github.com/rust-lang/rust
- RFCs: https://github.com/rust-lang/rfcs
- Milestones: https://github.com/rust-lang/rust/milestones

## Files (to fill during the run)

→ corrected 2026-11-28: filled — all four files and the six artifacts exist.

- `input.md` — the raw problem (the RFC's motivation + the originating issue, cited, redacted) → corrected 2026-11-28: `input.md` holds the RFC Motivation only; the originating issue was not used
- `answer-key.md` — the RFC design + merged PRs (cited)
- `artifacts/` — the kit's six artifacts
- `findings.md` — kit vs. answer key
