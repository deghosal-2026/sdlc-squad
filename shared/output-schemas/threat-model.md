# Output schema — Threat model & security review

Version: 0.1.3

Bound by: `sec/threat-model-and-security-review`.

## Canonical shape

```markdown
# Threat model: [Title]

Kit 0.1.3 · Skill [role/skill] · Schema threat-model@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: YYYY-MM-DD · Design: [design title] · Serves: [REQ-n]

## Scope & assets
| Asset | Where it lives | Source |
|---|---|---|

[What an adversary wants: data, actions, availability. Every asset names the input it came
from (the design section, the PRD requirement, the paste), or [CONFIRM: source].]

## Trust boundaries
| Boundary | From → To | Entry point | Authentication |
|---|---|---|---|

[One row per place where data or control crosses between parties of different trust. The
Authentication cell states what proves the caller, from the input, or [CONFIRM: auth
mechanism]. "None" is a valid cell when the input says so (an unauthenticated surface).]

## STRIDE coverage
| Boundary | Spoofing | Tampering | Repudiation | Information disclosure | Denial of service | Elevation of privilege |
|---|---|---|---|---|---|---|

[Every boundary × every category: the TM-n found there, "n/a: [reason]", or
[CONFIRM: not reviewed]. A blank cell is an unreviewed category.]

## Threats
| ID | Boundary | Category | Threat | Mitigation | Maps to | Detection |
|---|---|---|---|---|---|---|
| TM-1 | ... | [STRIDE category] | ... | ... | [T-n / FM-n from the design, or "proposal"] | [FM-n detection, or CONFIRM: detection] |

## Proposals for the design
| For threat | Gap | Outcome needed | Owner |
|---|---|---|---|

[A threat with no T-n becomes a proposal here. It is not a task: the design owner decides
whether it becomes a T-n. Never mint T-n or FM-n in this artifact.]

## Residual risk
| ID | Residual risk after mitigation | Accepted by | Date |
|---|---|---|---|

[What remains once the mapped mitigations ship. "Accepted by" is a name and date the user
supplied, or [CONFIRM: name] / [CONFIRM: date]; never filled by the reviewer.]

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|

## Sign-off
| Reviewer | Signs for | State | Date |
|---|---|---|---|

Recommendation: [ready to sign / not ready to sign: the open TM-n and why]. Legal and
regulatory compliance: not assessed by this review — [CONFIRM: legal].

## Handoff
To: [role/skill — e.g. sde/technical-design-and-breakdown for the proposals, sre/write-runbook-and-handoff, or tpm/release-readiness-check for the sign-off] · Carries: [TM-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
Confluence — the threat model page, a child of the design / RFC page.
Also: link this page from the design's §Security & privacy.
```

## Rules

- **Map or propose (enforced).** Every `TM-n` row's *Maps to* cell names a `T-n` or `FM-n`
  copied verbatim from the design, or reads "proposal" with a matching row in *Proposals for
  the design*. A threat with neither is an incomplete row.
- **Detection is not mitigation (enforced).** An `FM-n` whose only role is to detect the
  threat goes in *Detection*, not in *Mitigation*. A threat whose only mapping is a detection
  path is still open, and appears in *Proposals* or *Residual risk*.
- **Full STRIDE coverage (enforced).** Every boundary row in *Trust boundaries* has a row in
  *STRIDE coverage*, and every cell holds a `TM-n`, an "n/a" with its reason, or a
  `[CONFIRM]`.
- **Sign-off is never given by the artifact (enforced).** *State* is `not signed` unless the
  user supplied a written, dated sign-off; then it is `signed`, with the date given. *Accepted
  by* in *Residual risk* follows the same rule.
- **No compliance claim.** The review states threats, mitigations and gaps. Whether the change
  meets a law, regulation or contract is `[CONFIRM: legal]`.
- **No invented numbers.** Rate limits, lockout counts, token lifetimes and alert thresholds
  come from the input or are `[CONFIRM: limit]` / `[CONFIRM: threshold]`.
- IDs follow `shared/system-conventions.md` §ID prefixes: this artifact mints `TM-n` and
  `Q-n`, and references `REQ-n`, `M-n`, `DEP-n`, `T-n` and `FM-n`.
- **Handoff.** The `## Handoff` line, immediately before the Import target, names the next
  skill (`usage/RELAY.md` transitions), the IDs it carries, and every distinct `[CONFIRM]`
  item in the artifact, verbatim — never silently dropped (`usage/RELAY.md`).
