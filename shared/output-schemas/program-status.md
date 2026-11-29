# Output schema — Program status report

Version: 0.1.3

Bound by: `tpm/program-status-review`.

## Canonical shape

```markdown
# Program status — [initiative], [review date]

Kit 0.1.3 · Skill [role/skill] · Schema program-status@0.1.3

Review date · Period · Cadence · Overall (if the org uses one) · [CONFIRM: evidence] rows: n

## Items
| Item (MS-n / epic / DEP-n / R-n / I-n) | Objective | Owner | Status | Evidence (source) | Δ since last |
|---|---|---|---|---|---|
| MS-1 | [objective or Jira milestone] | [name or CONFIRM: owner] | Red / Yellow / Green / closed / [CONFIRM: evidence] | [fact, YYYY-MM-DD, source] | [moved / new / closed / no change / baseline review] |

## Asks
| Ask | Owner | Needed by | Cost of not deciding |
|---|---|---|---|
| [decision this review must make] | [name or CONFIRM: owner] | [YYYY-MM-DD or CONFIRM: date] | [what slips] |

## Handoff
To: [role/skill — e.g. sdm/sprint-planning-and-capacity for items needing capacity] · Carries: [MS-n / DEP-n / R-n / I-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
Confluence — the program status page; the review itself runs from it.
```

## Rules

- **Mints no IDs.** `MS-n` and `DEP-n` come from the program roadmap
  (`shared/output-schemas/program-roadmap.md`); `R-n`, `A-n` and `I-n` from the RAID log
  (`shared/output-schemas/raid-log.md`) — referenced verbatim. A new risk or dependency
  spotted here is an **ask** to the owning artifact.
- **Fixed status definitions.** Green: on track against the baseline. Yellow: a named risk to
  date or scope exists, mitigation open, mitigation owner named. Red: a milestone is missed
  or no credible path exists today. **A named risk with no mitigation owner is Red.** A risk or issue reported closed reads `closed` (a met milestone stays Green). A dependency or
  milestone past its date and not delivered is Red, whatever its risk entry says.
- **Evidence on every row (enforced).** The fact that makes the status true, with its source,
  dated before the review date. A row without it is `[CONFIRM: evidence]` — never a fourth
  status, never smoothed to green — and the header line counts those rows.
- **Deltas trace** to the last report; with no prior report every delta reads
  "baseline review".
- **Every ask** has an owner, a needed-by date (ISO or `[CONFIRM: date]`) and the cost of not
  deciding.
- **Overall** appears only if the org's convention asks for one, and is never greener than
  its reddest critical-path item.
- Owners are real names or `[CONFIRM: owner]`, never a team or role title.
- **Handoff.** The `## Handoff` line names the next skill, the IDs it carries, and the
  `[CONFIRM]` items still open (`usage/RELAY.md`).
- The import target is copied verbatim and is the last block of the reply.
