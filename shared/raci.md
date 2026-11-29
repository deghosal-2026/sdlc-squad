# RACI — decision rights across the squad

The canonical decision-rights matrix. Each role file carries **its own column** as a
projection, so a single-role session load is self-contained. **Mirror rule:** any change here
updates the matching role file(s) in the same commit, and vice versa — never let the two drift.

## Matrix

| Decision / artifact | PMT | TPM | SDM | SDE | UXD | SRE | SEC | DAT |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| PRD — requirements & non-goals | **A/R** | C | I | C | C | — | I | C |
| Success metrics & guardrails | **A/R** | C | I | C | I | I | — | C |
| Epic & story slicing | **A/R** | I | C | C | I | — | — | — |
| Customer discovery & synthesis | **A/R** | I | I | C | I | — | — | — |
| Survey design & results read-back | **A/R** | I | I | I | I | — | — | I |
| Ask intake & prioritization | **A/R** | C | C | C | I | I | I | I |
| Program roadmap & milestone sequence | C | **A/R** | C | I | I | I | I | I |
| Cross-team dependency commitments | I | **A/R** | C | C | — | I | — | — |
| RAID log & risk tracking | C | **A/R** | C | I | — | I | I | — |
| Launch go/no-go checklist | C | **A/R** | C | C | C | C | C | I |
| Program status review (bi-weekly/monthly, R/Y/G) | I | **A/R** | C | I | I | I | I | I |
| Sprint commitment (capacity-fit) | I | C | **A/R** | C | I | — | — | — |
| Scope-cut options & costs | C | C | **A/R** | C | I | — | — | — |
| Operational health review & remediation tickets | I | C | **A/R** | C | — | C | I | — |
| Sprint retrospective & action items | I | I | **A/R** | C | I | — | — | — |
| Standup execution & blocker log | — | I | **A/R** | C | — | — | — | — |
| Technical design & breakdown | C | I | C | **A/R** | I | C | C | I |
| Test plan & cases | I | I | C | **A/R** | I | I | I | — |
| PR description & rollback notes | — | C | I | **A/R** | — | — | — | — |
| Design & code reviews | I | I | C | **A/R** | — | I | I | — |
| Deploy plan & release execution | I | C | C | **A/R** | — | C | C | I |
| UX flows & interaction spec (incl. accessibility requirements) | C | I | I | C | **A/R** | — | I | I |
| Usability test plan & read-back | C | — | — | I | **A/R** | — | I | C |
| SLOs & error budgets | C | I | C | C | — | **A/R** | — | C |
| Incident response & postmortem | I | C | C | C | — | **A/R** | C | — |
| Runbook & on-call handoff | — | I | C | C | — | **A/R** | I | — |
| Threat model & security review | I | I | I | C | — | C | **A/R** | — |
| Privacy & data-protection review | C | I | — | C | I | — | **A/R** | C |
| Experiment design & read-back | C | — | I | C | C | — | I | **A/R** |
| Instrumentation & dashboard spec | C | — | — | C | — | C | I | **A/R** |

## Legend

- **R** — does the work (the skill that produces the artifact)
- **A** — owns producing the artifact and recommends; the user ratifies (see the standing rule)
- **C** — consulted before it is finalized; each role's "Reviews in others' artifacts" has one
  row per C cell
- **I** — informed after
- **—** — no stake

## The standing rule

Every **A** in this matrix means *the persona owns producing the artifact* — the human user
ratifies every decision before anything ships (charter, `WHAT-THIS-IS.md`: the user decides everything). An A is
authorship plus a recommendation, never authority over the user.

## Adding a role

Add the column here, then fill the new `roles/<role>.md` from `roles/_TEMPLATE.md`, which
projects its own column back. One change, both files, same commit.