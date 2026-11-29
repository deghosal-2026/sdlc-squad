# Output schema — Privacy & data-protection review

Version: 0.1.3

Bound by: `sec/privacy-review`.

## Canonical shape

```markdown
# Privacy review: [Title]

Kit 0.1.3 · Skill [role/skill] · Schema privacy-review@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: YYYY-MM-DD · Design: [design title] · Serves: [REQ-n]

## Data inventory
| ID | Data element | Personal data? | Stored or sent to | Who can reach it | Retention | Source |
|---|---|---|---|---|---|---|
| PD-1 | ... | [yes / no / CONFIRM: legal] | ... | ... | [the user's period, or CONFIRM: retention] | [input] |

[Every element the change collects, reads, stores, sends, logs or caches. One row per
element; a copy in another sink is listed in that row's "Stored or sent to" cell.]

## Purpose & lawful basis
| ID | Purpose (from the input) | Lawful basis |
|---|---|---|

[Purpose is the input's own reason for the element. Lawful basis is always the user's
legal fact or [CONFIRM: legal]; the review never chooses one.]

## Exposure without authentication
| Surface | What a holder sees | PD-n exposed | Allowed by | Check |
|---|---|---|---|---|

[Every surface reachable without login: what it shows, which PD-n it exposes (or "none"),
the requirement that allows or forbids it, and the guardrail, failure mode or test that
checks it.]

## Personal data in logs & telemetry
| Sink | PD-n recorded | Needed for | Action | Maps to |
|---|---|---|---|---|

[Logs, events, caches, analytics. "Needed for" is the input's stated use, or
[CONFIRM: purpose]. "Maps to" names a T-n / FM-n from the design, or "proposal".]

## Deletion & retention path
| ID | Deleted by | Trigger | Copies covered | Gap |
|---|---|---|---|---|

[How each PD-n leaves every sink it reaches, including caches, logs and sent email. A sink
the deletion path does not reach is a gap.]

## Proposals for the design
| For | Gap | Outcome needed | Owner |
|---|---|---|---|

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|

## Sign-off
| Reviewer | Signs for | State | Date |
|---|---|---|---|

Recommendation: [ready to sign / not ready to sign: the open PD-n and why]. Legal and
regulatory compliance: not assessed by this review — [CONFIRM: legal].

## Handoff
To: [role/skill — e.g. dat/instrumentation-and-dashboard-spec, sde/technical-design-and-breakdown, or tpm/release-readiness-check for the sign-off] · Carries: [PD-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
Confluence — the privacy review page, a child of the design / RFC page.
Also: link this page from the design's §Security & privacy.
```

## Rules

- **Inventory first (enforced).** Every data element named anywhere in the artifact has a
  `PD-n` row in *Data inventory*. The other tables reference `PD-n`, never re-describe it.
- **Legal is `[CONFIRM: legal]` (enforced).** *Lawful basis* is never filled by the review.
  *Personal data?* is `yes` or `no` only when the input classifies the element; otherwise
  `[CONFIRM: legal]`. The artifact never states that the change is compliant.
- **No invented retention (enforced).** *Retention* holds the user's own period with its
  source, or `[CONFIRM: retention]`. "Standard", "default" or a period from memory is a defect.
- **Every unauthenticated surface (enforced).** Each surface reachable without login is a row
  in *Exposure without authentication*, even when it exposes no `PD-n` ("none", with the
  requirement that keeps it so).
- **Every sink has a deletion row.** A `PD-n` stored or sent anywhere has a *Deletion &
  retention path* row; an unknown path is `[CONFIRM: deletion path]`, listed as a gap.
- **Sign-off is never given by the artifact (enforced).** *State* is `not signed` unless the
  user supplied a written, dated sign-off.
- IDs follow `shared/system-conventions.md` §ID prefixes: this artifact mints `PD-n` and
  `Q-n`, and references `REQ-n`, `M-n`, `DEP-n`, `T-n` and `FM-n`.
- **Handoff.** The `## Handoff` line, immediately before the Import target, names the next
  skill (`usage/RELAY.md` transitions), the IDs it carries, and every distinct `[CONFIRM]`
  item in the artifact, verbatim — never silently dropped (`usage/RELAY.md`).
