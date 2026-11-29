# Upgrading sdlc-squad — your file vs. the kit's

The kit has one customization point (the org glossary) and two distribution paths
(`pip` and clone). Both would overwrite a filled glossary **if** it lives inside the
kit. This page is the fix: keep your customization outside the kit, and upgrades never
touch it.

## The rule: your personalization lives outside the kit

- **Your** file: a filled copy of the org glossary, kept wherever you like —
  `my-org.md` (any name). At load step 2, paste **your** file in place of the shipped
  `shared/glossary-and-org.md`.
- **Why:** `pip install --upgrade sdlc-squad` replaces the installed tree (including a
  filled `shared/glossary-and-org.md` under `site-packages`); `git pull` conflicts with
  an edited tracked file. A file **outside the kit** survives both.
- The shipped `shared/glossary-and-org.md` stays the clean template; the filled example
  is `shared/glossary-and-org.EXAMPLE.md` (fictional org — copy its shape, not its facts).

## Upgrade paths

### pip (file distribution)

```bash
pip install --upgrade sdlc-squad   # replaces the kit files; your my-org.md is untouched
sdlc-squad                          # prints the new kit path + load order + version
```

Your `my-org.md` lives wherever you keep it — not under `site-packages` — so the
upgrade replaces the kit and nothing of yours.

### clone

```bash
git pull                            # fast-forwards the kit
```

Keep `my-org.md` **untracked** (add it to `.gitignore`) or outside the repo entirely.
Never edit the tracked kit files to hold org facts — that is the conflict you are
avoiding.

## Ownership table

| Yours | The kit's |
|---|---|
| Your filled org glossary (`my-org.md`) | Every file in the repo/package |
| Your destination profiles (`my-jira.md`, `my-confluence.md`, `my-github.md` — [`DESTINATION-PROFILES.md`](DESTINATION-PROFILES.md)) | The profile *templates* the kit ships |
| Generated artifacts and saved outputs (`output/`, git-ignored) | `shared/`, `roles/`, `skills/`, `usage/`, `docs/` |

- **Extend in place, never fork** the kit's files — the standing rules in
  [`EXTENDING.md`](EXTENDING.md) apply (one canonical copy; the RACI mirror rule).
- If you *do* customize more than the glossary (a schema, a role, a skill), you have a
  fork — and you own its upgrade and regression routine (EXTENDING Paths 2–4).

## What 0.1.2 changed

Upgrading from 0.1.1 to 0.1.2 changes **schemas** as well as docs; your `my-org.md` and any
destination profiles are untouched (they live outside the kit), but **artifacts made under
0.1.1 may not match** the 0.1.2 schemas:

- **Schema changes** (the field-test fold-in):
  - a **`Serves`** column — each story names the `REQ-n` it serves;
  - the **stories table holds stories only** (an Epic goes in its own record);
  - **`DEP-n` come from the TPM's program roadmap** — stories and designs reference them,
    never mint them;
  - **Detection is mandatory** for every failure-mode row in a design;
  - two new schemas: `shared/output-schemas/program-roadmap.md` and
    `shared/output-schemas/decision-record.md`.
- New pages: [`LIMITATIONS.md`](LIMITATIONS.md), [`PILOT.md`](PILOT.md),
  [`DESTINATION-PROFILES.md`](DESTINATION-PROFILES.md),
  [`GITHUB-TEMPLATES.md`](GITHUB-TEMPLATES.md), [`ANTI-PATTERNS.md`](ANTI-PATTERNS.md), and
  this docs [`index`](README.md).
- `docs/REVIEWING-OUTPUT.md` gains the claim tags, the assumption-vs-fact split, the
  clean-artifact rule, and a PII pre-paste check; `docs/MODELS.md` gains a 60-second
  benchmark and an evidence-gated failure table.

## 0.1.3 (2026-11-29)

0.1.3 changes more than 0.1.2 did. Each change below can make an existing artifact, custom skill
or habit stop matching; the migration is next to it. The linter (`scripts/lint-artifact.py`)
flags the ones it can detect.

| Change | Who is affected | What to do |
|---|---|---|
| Milestones are `MS-n`; `M-n` now means metrics only | Roadmaps, status reports | Rename milestone IDs `M-n` → `MS-n` |
| Registered ID prefixes, hyphenated only (`R-1`, not `R1`) | All artifacts, custom skills | Rename; the linter flags unhyphenated or unregistered IDs |
| IDs are minted once, upstream (`DEP-n` in the roadmap, `R-n` in the RAID log) | Stories, RAID, standups | Replace locally minted IDs with the upstream ones |
| One primary import target per artifact | Anyone pasting one artifact into two systems | Paste the primary; others take only the named section |
| Designs: sub-tasks gain `Serves` and `Owner`; new sections (external deps, alternatives, security and privacy, open questions) | Designs, remediation tickets | Add the columns; `[CONFIRM]` where unknown |
| Roadmaps: milestone ID and owning team; `DEP-n` gains `Blocks` and `Status`; risks gain owner, likelihood, impact | Roadmaps | Add the columns |
| Test plans gain `Serves` and fixed layer names | Test plans | Add the column; rename layers |
| Sprint plans: sprint number, a `Total committed` row, an `Uncommitted capacity` line | Sprint plans | Add the rows |
| `scope-cut-and-tradeoffs` emits a decision record with an options table | Scope-cut artifacts | New shape; old ones stay valid as history |
| RAID log, program status and PR description have real schemas | Those artifacts | New column sets; the linter reports differences |
| Every artifact ends with `## Handoff` then `## Import target`, and its second line is the version stamp (`Kit 0.1.3 · Skill … · Schema …`) | All artifacts | New sections; an older stamp is a note, not a failure |
| Discovery and survey run once per artifact; design review covers one PR | Those skills' users | Run twice; choose the run up front |
| The session load has five files: the bound schema is step 5 | Anyone pasting files by hand; custom harnesses | Paste five files, or use the bundle or `sdlc-squad prompt` |
| Frontmatter keys `role`, `status` and others live under `metadata:` | Custom skills; tools reading them | Move the keys; `scripts/check-frontmatter.py` says which |
| Eight roles: `uxd sre sec dat` join; new RACI columns in every role file | Custom role files, RACI overlays, scripts assuming four roles | Re-mirror custom role files from `shared/raci.md` |
| `--skill` rejects path-like names | Scripts | Use the folder name (`sdlc-squad list`) |
| Your org file is `my-org.md`, loaded in place of the template (`--org`) | Anyone who edited the shipped glossary | Move edits to `my-org.md` outside the kit |
| Output rules live in `shared/system-conventions.md` only | Contributors citing `CONVENTIONS.md` | Cite the new home |
| Retro RACI: PMT is informed, not consulted | Teams following the old rule | Nothing required |
| The wheel ships kit content only: no release plans, no field test | Pip users reading plans from site-packages | Read them on GitHub |

Skill folder names did not change.

## After an upgrade

1. `sdlc-squad` — confirm the version and the new kit path.
2. Confirm your `my-org.md` is intact and still pasted at load step 2.
3. Session bundles: **pip users get them pre-built** — `usage/bundles/` ships in the
   package, regenerated for that release. If you work from a **clone**, run `make bundles`
   after pulling (and `make check-bundles` to confirm they are fresh).

## Team use (sharing one setup)

- **One shared `my-org.md`**, one owner: a private repo or a shared drive. It is the
  single source of truth for org facts — nobody edits a private copy.
- **Generated artifacts** live locally in the git-ignored `output/`, or in the system of
  record (Jira/Confluence/GitHub). Never commit real org data to the kit.
- **Across people, not just sessions:** the relay (PMT → TPM → SDM → SDE) carries an
  artifact from one person's session to the next the same way it carries it between one
  person's sessions — the artifact and the unresolved `[CONFIRM]`s (the relay recipe:
  [`../usage/RELAY.md`](../usage/RELAY.md)).

## Related

- [`EXTENDING.md`](EXTENDING.md) — the four customization paths and their rules
- [`../usage/USER-GUIDE.md`](../usage/USER-GUIDE.md) — the load order this page assumes
