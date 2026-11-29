# Release notes — v0.1.3 (draft for the GitHub release)

`[CONFIRM: owner approves the wording]` (R6)

**Eight roles, 30 skills (24 built, 6 planned), and a kit that checks its own output.**

## What's new

- Four roles join PMT, TPM, SDM and SDE: **UXD, SRE, SEC, DAT**. Four of their nine skills are
  built (SLOs, postmortems, threat models, instrumentation specs).
- Every session loads the skill's output schema; every artifact carries a version stamp, a
  `## Handoff` line and one import target.
- One ID registry (`MS-n` milestones, `DEP-n`, `R-n`, …), minted once and referenced downstream.
- Checks you can run: artifact lint, `[CONFIRM]` ledger, cross-artifact trace with a ready set and
  diagrams, an input scrubber, and RICE, date, capacity and throughput calculators.
- CLI: `list`, `init`, `pack`, `--org`, `--out`.

## Evidence

- All 30 skills run on Claude Haiku: 470 of 552 fixture checks, 2 of 30 skills passing every check
  (`tests/results/run-2026-11-29-v0.1.3-full-haiku.md`). Six rule fixes from that run were rerun
  and changed as intended. Read `docs/LIMITATIONS.md` before relying on an artifact.
- No head-to-head benchmark yet; it is planned for the next release.

## Corrections

- PyPI 0.1.2 carries a retracted claim ("Confluence drops bold, bullet lists and inline code").
- The sprint-planning capacity total was wrong (39.0 stated; its rows sum to 43.0).
- 0.1.2's UPGRADING said no schema, skill or CLI behaviour changed; that was false.
- "Nothing leaves your machine", "deterministic Markdown" and "a fully local model works" were
  overstated and are reworded; "13 defects" is 14.
- The field test's held-back answer keys leaked into artifacts in tests 01, 03 and 04.

## Upgrading

Breaking changes and migrations: `docs/UPGRADING.md` § 0.1.3.
