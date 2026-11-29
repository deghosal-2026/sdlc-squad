# User guide — running sdlc-squad in any AI chat

No account, no API key. The kit is a set of Markdown files; your chat is the runtime. The kit
sends nothing; what you paste goes to the chat you choose (a fully local model keeps
everything on your machine) — see [Data path](#data-path) below.

## Install

```bash
pipx install sdlc-squad && sdlc-squad   # prints the kit path + the load order
```

Or `pip install sdlc-squad` inside a virtual environment. Plain `pip install` into the system
Python fails on externally-managed Pythons (recent macOS/Homebrew and Linux distributions);
use `pipx` or a venv. The package is a file distribution — it only puts the Markdown on disk
([PyPI](https://pypi.org/project/sdlc-squad/)); there is no server, no runner, no telemetry.
To read or change the kit as a repo instead: `git clone https://github.com/deghosal-2026/sdlc-squad`.

Paths in these docs (`roles/sde.md`, `usage/bundles/…`) are inside the kit folder that
`sdlc-squad` prints, or the repo if you cloned it.

## Your org file, once

Every load includes an org glossary — Jira key, sprint length, on-call, service names. For a
trial, the shipped template `shared/glossary-and-org.md` is fine. For real work, run `sdlc-squad init ~/my-sdlc`: it
creates a `my-org.md` to fill in (and an `output/` folder) **outside the kit**. Keep that file and **use your filled `my-org.md` in place of
`shared/glossary-and-org.md`** at every load; upgrades then never clobber it
([`../docs/UPGRADING.md`](../docs/UPGRADING.md)). Everywhere this guide or the prompt books
say "the glossary", that rule applies.

## Quickstart — one skill, end to end (no real data needed)

The sample is fictional (Meridian Outfitters is invented), so a first run needs no real data.

1. Install (above).
2. Copy one skill's full session load to the clipboard and paste it into any AI chat:

   ```bash
   sdlc-squad prompt --role sdm --skill sprint-planning-and-capacity | pbcopy
   ```

   macOS shown; on Windows end with `| clip`, on Linux with `| xclip -sel c`. The output is
   the five files in load order — `shared/system-conventions.md`, the glossary,
   `roles/sdm.md`, `skills/sdm/sprint-planning-and-capacity/SKILL.md`, and the bound schema
   `shared/output-schemas/sprint-plan-and-capacity.md`.
3. Paste the sample input:

   ```bash
   sdlc-squad example --role sdm --skill sprint-planning-and-capacity | pbcopy
   ```

   (the same text as [`prompts-sdm.md`](prompts-sdm.md) §1). Delete its `[PASTE: …]` line —
   the sample is self-contained.
4. Answer the questions (see [Clarifying questions](#clarifying-questions)). On a first run the
   model may also ask once for your org facts (Jira key, sprint length); for the sample, say
   "use the sample". You get one
   sprint-plan artifact, ending with an **Import target** block.
5. Resolve its `[CONFIRM]`s with real facts, then paste it where the Import target names.

[`WALKTHROUGH.md`](WALKTHROUGH.md) shows this run, input to the reference artifact (what a good
reply looks like; your chat's will differ).

**Pre-flight for real runs:** the full load in order, schema included · your `my-org.md` in
place of the template glossary · inputs redacted (recipe:
[`../docs/EXPORTS.md`](../docs/EXPORTS.md) §Redaction).

## Ways to run

| Route | What you paste or do | When |
|---|---|---|
| `sdlc-squad prompt` (primary) | `sdlc-squad prompt --role <role> --skill <skill> \| pbcopy`, then paste once | Any install; always matches the installed kit |
| Bundle | `usage/bundles/<role>-<skill>.md` — the same load as one pre-built file | No CLI handy; pip users get bundles pre-built (`make bundles` regenerates them in a clone) |
| Hand paste | Five files (four plus the bound schema), in order: `shared/system-conventions.md` → the glossary → `roles/<role>.md` → `skills/<role>/<skill>/SKILL.md` → `shared/output-schemas/<schema>.md` (named in the skill's frontmatter, `metadata.output-schema`; skills that declare `none` skip this file) | You want to see each file go in |
| Repo-reading agent | Open the cloned repo in an agent and ask; `.github/copilot-instructions.md` → `AGENTS.md` carry the load order | `git clone` only — `.github/` is not in the pip package |

## Clarifying questions

Each skill asks **up to 3** questions when its **Inputs required** are missing, then drafts
with `[CONFIRM]` for the rest. Separately, the glossary may ask **once** per session for the
org slots it is missing (Jira key, sprint length…) — that is not one of the skill's three.

## Who decides what

Each artifact has one owning role that writes it and recommends, roles it consults first, and
roles it informs; you ratify every decision. The README's
[RACI section](../README.md#who-decides-what-raci) gives examples, and
[`shared/raci.md`](../shared/raci.md) has the full matrix. When a skill's work crosses roles
(a design that changes a milestone date), it names the role to consult in its Handoff line.

## Data path

The kit transmits nothing: no network, no telemetry. It writes files only when you ask
(`init`, `--out`, `pack --out`).
The **runtime is the chat you choose** — if it is a hosted service, that provider's data
handling applies to whatever you paste. For sensitive input, use a fully local model, or
redact first (recipe: [`../docs/EXPORTS.md`](../docs/EXPORTS.md) §Redaction). Rosters,
backlogs and designs are fine to paste; customer personal data is not — the chat will ask
you to redact, not to skip. (This is the full statement; [`../SECURITY.md`](../SECURITY.md)
links here rather than repeat it.)

## Import target = the paste destination

Every artifact ends with an `## Import target` block naming **one** destination, plus at most
one `Also:` line for a section pasted elsewhere by hand. You are the import mechanism — the
chat pushes nothing anywhere.

- **GitHub, the Jira editor and Confluence** take the paste as-is.
- **Jira CSV import:** the structure imports; field mapping is a manual step; a re-import
  duplicates. See [`../shared/destinations/jira.md`](../shared/destinations/jira.md).

How these were checked: [`../docs/EVIDENCE.md`](../docs/EVIDENCE.md).

## Copy-paste prompts for every task

[`prompts-pmt.md`](prompts-pmt.md) · [`prompts-tpm.md`](prompts-tpm.md) ·
[`prompts-sdm.md`](prompts-sdm.md) · [`prompts-sde.md`](prompts-sde.md) ·
[`prompts-uxd.md`](prompts-uxd.md) · [`prompts-sre.md`](prompts-sre.md) ·
[`prompts-sec.md`](prompts-sec.md) · [`prompts-dat.md`](prompts-dat.md) — one ready-to-paste
prompt per skill (all 30), with sample input and the import target. Start from the sample,
swap in your real (redacted) facts.

## Choosing a role

- You have a fuzzy problem statement and need requirements → **PMT**.
- You have multiple teams and need a roadmap, dependency plan, RAID, status review, or launch
  checklist → **TPM**.
- You need a sprint commitment that survives PTO, on-call, and carry-over — or standups,
  retros, scope cuts, ops health → **SDM**.
- You need a design, a task breakdown, tests, a PR plan, review checklists, or a deploy
  plan → **SDE**.
- You need user flows, interaction and accessibility specs, or a usability test → **UXD**.
- You need SLOs and error budgets, a postmortem, a runbook or an on-call handoff → **SRE**.
- You need a threat model or a privacy review → **SEC**.
- You need an experiment design or read-back, or an instrumentation and dashboard spec →
  **DAT**.

Not sure? Paste [`../README.md`](../README.md) and ask the chat. It lists all eight with their
ownership.

## While you work

- Watch for `[CONFIRM: ...]` in the artifact — every one is a fact the kit needed and you
  still owe it. An artifact with no `[CONFIRM]`s and no inputs from you probably invented
  something.
- One role per session. Two personas in one context blur each other; run the relay instead —
  PMT → TPM → SDE (design, sizes) → SDM (commit) → SDE (tests, PR, deploy) → TPM (launch),
  each hop a fresh session ([`RELAY.md`](RELAY.md)).

## Saving your work

Artifacts are yours. Save them wherever your work lives; if you keep them inside a local copy
of this repo, use the git-ignored `output/` folder — its contents are never committed.

## Skill status

All thirty skills are `built` (`metadata.status` in each `SKILL.md`; `sdlc-squad list` shows them).

## Extending and customizing

Filling the kit for your org, adding a skill, adding a role, or changing an artifact schema —
see [`../docs/EXTENDING.md`](../docs/EXTENDING.md): the four paths, the standing rules, and the
failure modes each path is prone to.
