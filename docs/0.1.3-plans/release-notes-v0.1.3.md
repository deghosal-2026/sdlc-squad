# Release notes — v0.1.3 (draft for the GitHub release)

`[CONFIRM: owner approves the wording]` (R6)

**Eight roles, 30 skills (24 built, 6 planned), and a kit that checks its own output.**

## What's new

- Four roles join PMT, TPM, SDM and SDE: **UXD, SRE, SEC, DAT**. All 30 skills are built.
- **One-paste first run:** `sdlc-squad prompt --role <role> --skill <skill> --example` gives the
  session load plus a sample request. `sdlc-squad example` prints the sample alone.
- **Propose, don't blank:** where your input lacks a design choice, a skill proposes one, labelled
  `Proposed:`, for you to accept or reject. `[CONFIRM: …]` is now for facts only, asked once.
- Every session loads the skill's output schema; every artifact carries a version stamp, a
  `## Handoff` line and one import target. One ID registry (`MS-n`, `DEP-n`, `R-n`, …).
- "Who decides what" (RACI) explained in the README and user guide.
- Checks you can run from a clone: artifact lint, `[CONFIRM]` ledger, cross-artifact trace, an
  input scrubber, and RICE, date, capacity and throughput calculators. `sdlc-squad pack` refuses
  common secret formats.

## Evidence

- **Field test, all 30 skills:** real open-source material (Kubernetes KEP-1287, Grafana #77704)
  and 13 synthetic cases with 101 planted traps, judged against held-back answer keys. Every skill
  worked as claimed on Claude Sonnet and on Claude Haiku (Haiku after five rule fixes).
  `tests/results/run-2026-11-29-v0.1.3-field-final.md`, `…-field-haiku.md`.
- Limits: one run per skill per model; on thin input, designs propose the core mechanism but not
  every detail; no real team has used 0.1.3 on its own work yet; no head-to-head benchmark.
  Read `docs/LIMITATIONS.md` before relying on an artifact.

## Corrections

- PyPI 0.1.2 carries a retracted claim ("Confluence drops bold, bullet lists and inline code").
- The sprint-planning capacity total was wrong (39.0 stated; its rows sum to 43.0).
- 0.1.2's UPGRADING said no schema, skill or CLI behaviour changed; that was false.
- "Nothing leaves your machine", "deterministic Markdown" and "a fully local model works" were
  overstated and are reworded; "13 defects" is 14.
- The field test's held-back answer keys leaked into artifacts in tests 01, 03 and 04.

## Upgrading

Breaking changes and migrations: `docs/UPGRADING.md` § 0.1.3.
