# 02 — grafana/grafana

Observability & data visualization (product). A user-facing platform with visible release
milestones and a rich issue tracker — good for the PMT/TPM half of the loop.

| Field | Value |
|---|---|
| Repo | `grafana/grafana` |
| Stars | 78,151 |
| License | **AGPL-3.0** |
| Language | Go / TypeScript |
| Last push | 2026-11-25 |
| Open issues | 3,313 |

*(Live metadata fetched 2026-11-25 via the GitHub API.)*

## Why it qualifies

- **Popular & active** — 78k stars, pushed the day this field test was created.
- **Milestones (PMT/TPM material)** — release milestones such as `11.6.x` (open), plus
  many closed release milestones.
- **Product features** — a UI/product surface, so the PRD and roadmap hops have real
  user-facing goals, not only infrastructure.

## License note

Grafana is **AGPL-3.0**. In this field test, **quote only short excerpts** and link to the
source; do not copy bulk content. `[CONFIRM: license terms before publishing.]`

## The feature

`[CONFIRM: select a user-facing feature with an issue/discussion (problem) plus a design
or proposal and merged PRs.]`
→ corrected 2026-11-28: selected — **grafana#77704, "Go back to x" navigation** (a decision; no
design or PRs exist in the public record).

Selection criteria:
- a user-facing goal with a success metric (PMT);
- cross-team or cross-plugin work (TPM);
- a design discussion + implementation PRs (SDE).

## Input quality & leakage

- **Input quality: thin.** The public record is a **decision** ("build a 'Go back to x' button"), not a problem statement or a design; the problem framing in `input.md` is inferred and flagged.
- **Leakage risk: low.** The input *is* the decision — there is no held-back design to leak.
  → corrected 2026-11-28: **not scoreable.** The input and `answer-key.md` hold the same decision, so a match against the answer key proves nothing.

## Sources

- Repo: https://github.com/grafana/grafana
- Issues: https://github.com/grafana/grafana/issues
- Milestones: https://github.com/grafana/grafana/milestones

## Files (to fill during the run)

→ corrected 2026-11-28: filled — all four files and the six artifacts exist.

- `input.md` — the raw problem (issue/discussion, cited, redacted)
- `answer-key.md` — the merged design/PRs (cited) → corrected 2026-11-28: no design or PRs exist; the key is the decision recorded in the issue
- `artifacts/` — the kit's six artifacts
- `findings.md` — kit vs. answer key
