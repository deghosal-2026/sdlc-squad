---
name: standup-execution
description: "Produces the day's standup log: a board-order round (today / blocker / carry-risk per in-flight item and assignee), a running blocker log with age, owner, next step and escalation past the team's threshold, and a parking lot. Use for a daily standup, or when an SDM pastes the board and yesterday's blockers and asks \"run standup\", \"what's blocked\", or \"what will carry over\"."
metadata:
  role: sdm
  status: built
  created: 2026-11-22
  output-schema: none
---

# standup-execution — daily round + blocker log

## What it produces

One day's standup log: the round (timebox, board order, one row per in-flight item with its
assignee — today / blocker / carry-risk), the **running blocker log** with age, owner, next
step and escalation past the team's threshold, and the parking-lot list for deep dives that
do not belong in the round.

## RACI row

`Standup execution & blocker log` — **SDM A/R** (`shared/raci.md`); PMT — · TPM I · SDE C · UXD — · SRE — · SEC — · DAT —.

## Boundaries

- Runs the day; does not re-plan the sprint (`sdm/sprint-planning-and-capacity`) or choose
  cuts (`sdm/scope-cut-and-tradeoffs`). Carry-risks feed those skills; they are not decided here.
- Does not mint risks. A program-visible escalation is handed to TPM as a RAID candidate for
  `tpm/risk-raid-and-mitigations`; an existing `R-n` is referenced verbatim, never numbered here.
- Does not read back the sprint. The log feeds `sdm/sprint-retro`.

## Inputs required

- The sprint commitment (from `sprint-planning-and-capacity`) and the current board state (paste)
- Yesterday's blocker log, for aging
- On-call/interrupt context for today
- The team's timebox and escalation norms — threshold in working days and escalation target
  (the team's norm, or `[CONFIRM]` — never proposed)

## Clarifying questions when inputs are missing

Ask up to 3, then draft with `[CONFIRM]`:

1. May I have the current board state and yesterday's blocker log?
2. What is the team's timebox in minutes, and its board order?
3. At what blocker age, in working days, does escalation fire — and to whom?

## Steps

0. **Redact first.** Never as a note outside the artifact: if the paste still carries personal data, add a `Q-n` inside the artifact asking the user to remove customer names, emails, account IDs and
   hostnames before pasting (`docs/EXPORTS.md` §Redaction). Teammates who own work keep their
   real names (or `[CONFIRM: owner]`); customers and reporters become P-1 … P-n.
1. **Pin the round.** Timebox = the team's norm, or `[CONFIRM: minutes]`; order = board order
   (in-progress first), not people order — the board is the agenda. Stated at the top of
   the log.
2. **One row per in-flight item, with its assignee.** Today (what moves) · blocker (what is
   stuck, since when) · carry-risk (what is trending long). **No yesterday-theater** — the
   board already says what happened; recaps are progress theater, and the log does not
   collect them.
3. **Capture every blocker as a row.** Blocker · item · owner · since · next step · by when.
   A blocker without a next step is a complaint, not a row. The owner is the person the
   board names for that blocker; anyone else (a contact on another team, a risk owner) is
   `[CONFIRM: blocker owner]`. A next step is assigned only to a squad member on the board
   or to the row's escalation target.
4. **Age and escalate.** Age = working days since the blocker opened. A row with age ≥ the
   team's threshold (the team's norm, or `[CONFIRM: threshold in working days]`) escalates
   in the row — escalation target and by-when filled. A program-visible escalation is
   listed as a RAID candidate for TPM. Aging is never silent.
5. **Carry yesterday's log.** Every row from yesterday's log is closed or carried, status
   stated; none dropped.
6. **Call the carry-risks.** Items trending to carry-over are flagged *before* the sprint's
   last days — that is the log's second job, and it feeds `sprint-retro` and the next
   `sprint-planning-and-capacity` run.
7. **Park the deep dives.** Anything longer than the team's norm for a round item, or
   `[CONFIRM: minutes]`, goes to the parking lot with its people and its slot. The round
   stays the round.
8. **Read-back pass.** Yesterday's rows carried or closed; ages computed in working days;
   every row with age ≥ threshold shows its escalation; RAID candidates listed, no `R-n`
   minted; parking lot recorded; no recap theater. Plus: every number sourced or
   `[CONFIRM]`; ISO dates; owners are people or `[CONFIRM: owner]`; only the registered ID
   prefixes (`shared/system-conventions.md` §ID prefixes); every table per the Output
   skeleton.
9. **Hand over.** Emit the day's log ending with its Import-target block. Answer questions.
   Wait. Never auto-run the next role's skill.

## Output binding

No schema of its own yet (`metadata.output-schema: none`); its tables are fixed in the Output skeleton
below; markdown per `shared/system-conventions.md`. Program-visible escalations are RAID
candidates for `tpm/risk-raid-and-mitigations`, which alone mints `R-n`.

## Output skeleton

```markdown
# Standup — [team], YYYY-MM-DD

Kit 0.1.3 · Skill sdm/standup-execution · Schema none

Timebox: [team norm, or CONFIRM: minutes] · Order: board order, in-progress first · Escalation threshold: [team norm, or CONFIRM: working days]

## Round
| Item | Assignee | Today | Blocker | Carry-risk |
|---|---|---|---|---|

## Blocker log
| Blocker | Item | Owner | Since | Age (working days) | Next step | By | Escalate to | Status (open / closed / carried) |
|---|---|---|---|---|---|---|---|---|

## RAID candidates for TPM
- [escalated blocker] — [item] — [why it is program-visible]

## Parking lot
- [topic] — [people] — [when, or `[CONFIRM: when]`]

## Handoff
To: [role/skill — e.g. tpm/risk-raid-and-mitigations for escalations as RAID candidates; the TPM mints the R-n] · Carries: [the ticket keys / DEP-n / MS-n / R-n it references, verbatim] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
Confluence — the team's standup page.
Also: an escalated blocker is copied as a comment on its Jira ticket.
```

## Import target

Confluence — the team's standup page.
Also: an escalated blocker is copied as a comment on its Jira ticket.

## Worked example

`tests/sdm/standup-execution/fixture.md` — full input + expected artifact (synthetic).
Recorded run: `tests/results/run-2026-11-22-v0.1.0.md`.
