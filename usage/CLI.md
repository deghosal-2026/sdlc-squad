# CLI and offline tools

Everything here runs locally. Nothing calls a network, Jira, Confluence or GitHub.

## `sdlc-squad` verbs

| Command | Does |
|---|---|
| `sdlc-squad` | prints the kit path and the load order |
| `sdlc-squad list [--role R]` | roles and skills from the tree, each with its frontmatter `status` and a one-line description |
| `sdlc-squad prompt --role R --skill S` | prints one skill's full session load, in load order |
| `... --org my-org.md` | loads your filled `my-org.md` in place of `shared/glossary-and-org.md`; the `EXAMPLE` file is refused |
| `... --out FILE` | writes the load to `FILE` instead of stdout; never overwrites |
| `sdlc-squad prompt --role R --skill S --example` | the load with the skill's fictional sample request appended: one paste for a first run |
| `sdlc-squad example --role R --skill S` | prints the skill's sample input (fictional, from `usage/prompts-<role>.md`) to paste after the load |
| `sdlc-squad init [DIR]` | creates `DIR/my-org.md` (a copy of the glossary template) and `DIR/output/`; never overwrites; refuses a folder inside the kit |
| `sdlc-squad pack PATH... [--max-lines N] [--out FILE] [--allow-findings]` | packs local code for an SDE session (see below) |

Exit codes: `0` ok, `2` refused or bad input (the message says why).

### `pack`

Emits the file tree of the named paths, then each file under a `<!-- path: ... -->` marker,
in a fence, with line numbers. It reads only the paths you name and never follows a
symlink: a named symlink is refused, and one met while walking is skipped and reported.
A secret scan (`sdlc_squad/scrub.py`) runs first. Any secret-shaped string refuses the
pack and nothing is emitted, unless you pass `--allow-findings`. `--max-lines N` keeps the
first `N` lines per file and adds a truncation note.

## Scripts (source checkout)

| Script | Input | Output |
|---|---|---|
| `scripts/calc-capacity.py ROSTER.md [--hours-per-day H]` | a roster table: Engineer, Sprint days, then PTO, Ceremony, On-call and Support columns, each headed `days` or `hours` | the Capacity table of `sprint-plan-and-capacity`, the team sum written out, and one arithmetic line per engineer |
| `scripts/stories-to-csv.py ARTIFACT.md [--out F.csv] [--fixture]` | a `jira-epic-and-stories` artifact | Jira CSV: Summary, Issue Type, Priority, Size, Dependencies, Serves, Story ID, Description |
| `scripts/roadmap-to-ics.py ROADMAP.md [--out F.ics] [--fixture]` | a `program-roadmap` artifact | an `.ics` file with one all-day event per milestone that has an ISO date |

- **calc-capacity.** Hours become days only with your `--hours-per-day`. A `[CONFIRM]` cell
  never yields a number: that engineer's net and the team total print as `[CONFIRM: ...]`.
  Example input: `tests/cli/data/sprint-14-roster.md` (run with `--hours-per-day 8`).
- **stories-to-csv.** It lints the artifact first (`scripts/lint-artifact.py`) and refuses on
  any finding, on a non-story row, or on a row without its story block. Cell values are
  copied, not mapped. You map the columns in Jira's import wizard
  (`shared/destinations/jira.md`). It writes no `Issue Key`, so it is a create import, and
  you should never re-run it.
- **roadmap-to-ics.** Rows whose Target is `[CONFIRM]` or not a valid ISO date are skipped
  and listed on stderr. They never get a date.
- `--out` never overwrites an existing file.

## Calculators and checks (clone of the kit only)

These are not in the installed package.

| Command | What it does |
|---|---|
| `python3 scripts/calc-capacity.py ROSTER.md` | net focus days per engineer and the team total |
| `python3 scripts/calc-rice.py ASKS.md` | RICE scores from your reach, impact, confidence and effort |
| `python3 scripts/calc-dates.py --start YYYY-MM-DD --days 14 --sprints 3` | sprint boundaries and business days |
| `python3 scripts/calc-throughput.py HISTORY.md` | median and range of done work, carry-over rate |
| `python3 scripts/lint-artifact.py FILE --skill ROLE/SKILL` | artifact shape |
| `python3 scripts/confirm-ledger.py FOLDER` | every open `[CONFIRM]` |
| `python3 scripts/trace.py FOLDER --ready --mermaid` | ID consistency, ready tasks, a diagram |
| `python3 scripts/scrub.py INPUT --deny names.txt` | what to remove before pasting |

Each script's `--help` states its input format. A `[CONFIRM]` input never yields a number.
