# sdlc-squad

[![PyPI](https://img.shields.io/pypi/v/sdlc-squad)](https://pypi.org/project/sdlc-squad/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://github.com/deghosal-2026/sdlc-squad/blob/main/LICENSE)
[![100% Markdown](https://img.shields.io/badge/100%25_Markdown-2ea44f)](https://github.com/deghosal-2026/sdlc-squad#what-it-does)
[![Privacy](https://img.shields.io/badge/Privacy-local_only,_no_telemetry-8b5cf6)](https://github.com/deghosal-2026/sdlc-squad#what-it-does)

A software team in a box. Eight AI personas — **PMT (Product Manager, Technical), TPM, SDM, SDE**,
plus **UXD, SRE, SEC, DAT** (new in 0.1.3) — each with a playbook of skills, run
in any AI chat. Each skill turns fuzzy input into one clean
Markdown contract — a PRD, a program roadmap, a sprint capacity plan, a technical design, a test
matrix, a PR description — copy-paste ready for **Confluence, Jira, and GitHub**.

## Install

```bash
pip install sdlc-squad
sdlc-squad
```

The package is a **file distribution**: `pip install` puts the whole kit on disk, and
`sdlc-squad` prints where it landed plus the per-session load order;
`sdlc-squad prompt --role <role> --skill <skill>` prints one skill's whole session load,
ready to paste. Nothing else — no server, no network call, no telemetry. Upgrade with
`pip install --upgrade sdlc-squad`, or skip the package entirely and clone the repo: the kit
is the Markdown, not the install. Upgrades replace the kit files — keep your filled org
glossary **outside** the kit (`my-org.md`; see [`docs/UPGRADING.md`](https://github.com/deghosal-2026/sdlc-squad/blob/main/docs/UPGRADING.md)) so it survives.

## Run a session

1. Open any chat, including a local model (unverified — certify yours: [`docs/MODELS.md`](https://github.com/deghosal-2026/sdlc-squad/blob/main/docs/MODELS.md)).
2. Paste one session load: `sdlc-squad prompt --role <role> --skill <skill>` prints it. By hand:
   `shared/system-conventions.md`, your own `my-org.md` kept outside the kit (or the shipped
   `shared/glossary-and-org.md` template), the role
   file (`roles/<role>.md`), the skill (`skills/<role>/<skill>/SKILL.md`), then the skill's bound
   schema (`shared/output-schemas/<schema>.md`, named in its frontmatter, when it declares one).
3. Paste the skill's inputs — redact personal data first — and answer its ≤3 clarifying questions.
   To try it first on fictional data, one paste: `sdlc-squad prompt --role <role> --skill <skill> --example`
   prints the load plus a sample request. `sdlc-squad list` shows all 30 skills.
4. Review the artifact: fill each `[CONFIRM: …]` (a missing fact) and accept or reject each
   `Proposed:` item (a suggestion). Then paste it where its **Import target** block says.

[`usage/WALKTHROUGH.md`](https://github.com/deghosal-2026/sdlc-squad/blob/main/usage/WALKTHROUGH.md) — one full run, start to finish. `usage/prompts-<role>.md`
([PMT](https://github.com/deghosal-2026/sdlc-squad/blob/main/usage/prompts-pmt.md) · [TPM](https://github.com/deghosal-2026/sdlc-squad/blob/main/usage/prompts-tpm.md) · [SDM](https://github.com/deghosal-2026/sdlc-squad/blob/main/usage/prompts-sdm.md) ·
[SDE](https://github.com/deghosal-2026/sdlc-squad/blob/main/usage/prompts-sde.md) ·
[UXD](https://github.com/deghosal-2026/sdlc-squad/blob/main/usage/prompts-uxd.md) · [SRE](https://github.com/deghosal-2026/sdlc-squad/blob/main/usage/prompts-sre.md) · [SEC](https://github.com/deghosal-2026/sdlc-squad/blob/main/usage/prompts-sec.md) ·
[DAT](https://github.com/deghosal-2026/sdlc-squad/blob/main/usage/prompts-dat.md)) — a ready-to-paste prompt for **every** skill (all 30 built; limits in
[`docs/LIMITATIONS.md`](https://github.com/deghosal-2026/sdlc-squad/blob/main/docs/LIMITATIONS.md)).
[`docs/START-HERE.md`](https://github.com/deghosal-2026/sdlc-squad/blob/main/docs/START-HERE.md) — find your skill by task. [`docs/REVIEWING-OUTPUT.md`](https://github.com/deghosal-2026/sdlc-squad/blob/main/docs/REVIEWING-OUTPUT.md) — the
pre-paste checklist. [`docs/EVIDENCE.md`](https://github.com/deghosal-2026/sdlc-squad/blob/main/docs/EVIDENCE.md) — how the kit catches itself.
[`docs/LIMITATIONS.md`](https://github.com/deghosal-2026/sdlc-squad/blob/main/docs/LIMITATIONS.md) — what it does not do. [`docs/PILOT.md`](https://github.com/deghosal-2026/sdlc-squad/blob/main/docs/PILOT.md) — a 2-week trial.
[`docs/EXTENDING.md`](https://github.com/deghosal-2026/sdlc-squad/blob/main/docs/EXTENDING.md) — customize for your org, add skills, roles, and schemas. Upgrade
safely: [`docs/UPGRADING.md`](https://github.com/deghosal-2026/sdlc-squad/blob/main/docs/UPGRADING.md). The field test — four real projects run end-to-end — is
[`field-test/`](https://github.com/deghosal-2026/sdlc-squad/tree/main/field-test).

## What it never does

- Never pushes to Jira, Confluence, or GitHub — you import the Markdown.
- Never invents ticket keys, dates, or owner names — unknowns are `[CONFIRM: ...]`.
- Never fetches, calls, or transmits anything — the kit sends nothing; what you paste into a
  hosted chat is governed by that provider ([SECURITY.md §Data path](https://github.com/deghosal-2026/sdlc-squad/blob/main/SECURITY.md#data-path)).

30 skills (all built) · 8 roles · 30 RACI rows · MIT — [github.com/deghosal-2026/sdlc-squad](https://github.com/deghosal-2026/sdlc-squad)