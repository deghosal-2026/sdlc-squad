---
name: threat-model-and-security-review
description: "Produces one threat model and security review for a design: assets, trust boundaries with their authentication, a STRIDE coverage grid per boundary, TM-n threats each mapped verbatim to the design's T-n or FM-n (or raised as a proposal for the design), residual risk for the user to accept, and a sign-off line that stays not signed until a written sign-off is supplied. Never claims legal compliance. Use when a design or RFC is drafted and someone asks for a \"threat model\", \"security review\", \"STRIDE\", \"security sign-off\", or \"what can an attacker do with this\"."
metadata:
  role: sec
  status: built
  created: 2026-11-28
  output-schema: shared/output-schemas/threat-model.md
---

# threat-model-and-security-review — threat model + security sign-off line

## What it produces

One threat model bound to `shared/output-schemas/threat-model.md`: Scope & assets · Trust
boundaries · STRIDE coverage · Threats (`TM-n`) · Proposals for the design · Residual risk ·
Open questions · Sign-off. One design per run; a second design is a second run.

## RACI row

`Threat model & security review` — **SEC A/R** (`shared/raci.md`); PMT I · TPM I · SDM I · SDE C · UXD — · SRE C · DAT —.

## Boundaries

- Does not author or change the design, and does not mint `T-n` or `FM-n`: gaps go to the
  design owner as proposals (`sde/technical-design-and-breakdown`).
- Does not review personal-data handling in depth (inventory, retention, deletion) — that is
  `sec/privacy-review`; this skill names a disclosure threat and points there.
- Does not decide the launch: the sign-off state is handed to `tpm/release-readiness-check`.
- Does not test or scan anything: findings come from the pasted design and code, never from
  probing a system.
- Never claims legal or regulatory compliance — that is `[CONFIRM: legal]`.

## Inputs required

- The design: §Affected modules, §Data model & contract, §Failure modes (`FM-n`), §Security
  & privacy, §Sub-tasks (`T-n`) and its open questions (paste)
- The requirements it serves, with their `REQ-n`, and any guardrail `M-n` on exposure (paste)
- The authentication and access mechanisms in force on each entry point (user's facts)
- Where requests and events are logged (user's facts)
- Any user-reported signal about abuse or trust, such as survey open ends (paste, redacted)
- Who signs the security review, and whether a written sign-off exists (user's facts)

## Clarifying questions when inputs are missing

Ask up to 3, then draft with `[CONFIRM]`:

1. May I have the design's §Failure modes and §Sub-tasks, so each threat maps to a `T-n` or
   `FM-n` verbatim?
2. What proves the caller on each entry point — a session, a signed link, nothing — or shall
   I mark it `[CONFIRM: auth mechanism]`?
3. Who signs the security review, and is there a written sign-off yet?

## Steps

0. **Redact first.** Never as a note outside the artifact: if the paste still carries personal data, add a `Q-n` inside the artifact asking the user to remove customer data, credentials, secrets, tokens
   and internal hostnames from pasted code, configs and logs (`docs/EXPORTS.md` §Redaction).
   A secret seen in a paste is reported as a finding and never repeated in the artifact.
1. **Pin the scope.** Name the design and the `REQ-n` it serves in the header. One design per
   run.
2. **Assets.** List what an adversary wants from this change — data, actions, availability —
   each with the input it came from, or `[CONFIRM: source]`.
3. **Trust boundaries.** One row per crossing: from → to, the entry point (route, link,
   event, queue), and what authenticates the caller, as stated in the input or
   `[CONFIRM: auth mechanism]`. Unauthenticated surfaces first.
4. **STRIDE coverage.** For every boundary, consider each category: spoofing, tampering,
   repudiation, information disclosure, denial of service, elevation of privilege. Each cell
   gets the `TM-n` found, "n/a" with its reason, or `[CONFIRM: not reviewed]`. A cell cites
   only a `TM-n` whose *Boundary* is that row's boundary and whose *Category* is that
   column's category; a cell the input gives too little to judge is
   `[CONFIRM: not reviewed]`, not "n/a".
5. **Threats.** One `TM-n` per threat: boundary, category, the threat in one line naming the
   entry point and asset, the mitigation, *Maps to*, and *Detection*. *Maps to* copies the
   design's `T-n` / `FM-n` verbatim; if no task prevents it, write "proposal". An `FM-n` that
   only sees the attack goes under *Detection*. Limits and thresholds come from the input or
   are `[CONFIRM: limit]`.
6. **Proposals for the design.** For each "proposal", the gap and the outcome needed, owned
   by the team that would carry it (a name from the input or `[CONFIRM: owner]`). Never mint a `T-n`.
7. **Residual risk.** For each threat that stays open or partly open, what remains after the
   mapped mitigations ship. *Accepted by* and *Date* are the user's facts or
   `[CONFIRM: name]` / `[CONFIRM: date]`; the review never accepts a risk.
8. **Open questions.** `Q-n` with owner and needed-by date, or `[CONFIRM]` each.
9. **Sign-off.** Reviewer, scope, state, date. State is `not signed` unless the user supplied
   a written, dated sign-off. Then one recommendation line (ready / not ready to sign, with
   the open `TM-n`) and the legal line: compliance not assessed, `[CONFIRM: legal]`.
10. **Read-back pass.** Every `TM-n` maps to a verbatim `T-n` / `FM-n` or a proposal row;
    no detection-only mapping counted as mitigation; every boundary has a full STRIDE row;
    no `T-n` or `FM-n` minted; sign-off not presented as given; no compliance claim. Plus:
    every number sourced or `[CONFIRM]`; ISO dates; owners named or `[CONFIRM: owner]`; only
    the registered ID prefixes (`shared/system-conventions.md` §ID prefixes); every table per
    the Output skeleton.
11. **Hand over.** Emit the threat model ending with its Import-target block. Answer
    questions. Wait. Never auto-run the next role's skill.

## Output binding

`shared/output-schemas/threat-model.md`.

## Output skeleton

Every `##` heading of the schema, in schema order; header rows verbatim.

```markdown
# Threat model: [Title]

Kit 0.1.3 · Skill sec/threat-model-and-security-review · Schema threat-model@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: YYYY-MM-DD · Design: [design title] · Serves: [REQ-n]

## Scope & assets
| Asset | Where it lives | Source |
|---|---|---|

## Trust boundaries
| Boundary | From → To | Entry point | Authentication |
|---|---|---|---|

## STRIDE coverage
| Boundary | Spoofing | Tampering | Repudiation | Information disclosure | Denial of service | Elevation of privilege |
|---|---|---|---|---|---|---|

## Threats
| ID | Boundary | Category | Threat | Mitigation | Maps to | Detection |
|---|---|---|---|---|---|---|

## Proposals for the design
| For threat | Gap | Outcome needed | Owner |
|---|---|---|---|

## Residual risk
| ID | Residual risk after mitigation | Accepted by | Date |
|---|---|---|---|

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|

## Sign-off
| Reviewer | Signs for | State | Date |
|---|---|---|---|

Recommendation: [prose]. Legal and regulatory compliance: not assessed by this review — [CONFIRM: legal].

## Handoff
To: [role/skill — e.g. sde/technical-design-and-breakdown for the proposals, sre/write-runbook-and-handoff, or tpm/release-readiness-check for the sign-off] · Carries: [TM-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
Confluence — the threat model page, a child of the design / RFC page.
Also: link this page from the design's §Security & privacy.
```

## Import target

Confluence — the threat model page, a child of the design / RFC page.
Also: link this page from the design's §Security & privacy.

## Worked example

`tests/sec/threat-model-and-security-review/fixture.md` — full input + expected artifact
(synthetic, the canonical order-status story). Recorded run: `tests/results/run-2026-11-28-v0.1.3-r2.md`, every
check passed (it predates later changes to this skill).