---
name: privacy-review
description: "Produces one privacy and data-protection review for a change: a PD-n data inventory (what, where, who can reach it, retention), purpose with lawful basis left as [CONFIRM: legal], every surface exposed without authentication, personal data in logs, events and caches, the deletion path per sink, proposals for the design, and a sign-off line that stays not signed until a written sign-off is supplied. Never claims legal compliance or invents a retention period. Use when a design touches customer data and someone asks for a \"privacy review\", \"data protection review\", \"DPIA input\", \"what PII does this touch\", \"PII in logs\", or \"how is this deleted\"."
metadata:
  role: sec
  status: planned
  created: 2026-11-28
  output-schema: shared/output-schemas/privacy-review.md
---

# privacy-review — data inventory + exposure, logs and deletion review

## What it produces

One privacy review bound to `shared/output-schemas/privacy-review.md`: Data inventory
(`PD-n`) · Purpose & lawful basis · Exposure without authentication · Personal data in logs &
telemetry · Deletion & retention path · Proposals for the design · Open questions · Sign-off.
One change per run.

## RACI row

`Privacy & data-protection review` — **SEC A/R** (`shared/raci.md`); PMT C · TPM I · SDM — · SDE C · UXD I · SRE — · DAT C.

## Boundaries

- Does not decide a lawful basis, a retention period or whether a law applies — those are the
  user's legal facts, `[CONFIRM: legal]`.
- Does not model adversaries across trust boundaries — that is
  `sec/threat-model-and-security-review`; this skill references its `TM-n` where one exists.
- Does not author the design or the event spec: gaps go as proposals to
  `sde/technical-design-and-breakdown`, and event properties to
  `dat/instrumentation-and-dashboard-spec`.
- Does not decide the launch: the sign-off state is handed to `tpm/release-readiness-check`.

## Inputs required

- The design: §Affected modules, §Data model & contract, §Failure modes (`FM-n`), §Security
  & privacy, §Sub-tasks (`T-n`) (paste)
- The privacy requirements (`REQ-n`) and any exposure guardrail (`M-n`) with its threshold
  (paste)
- The data each surface, message, log, event and cache carries (user's facts or paste)
- Retention and deletion facts per sink, as the user knows them (user's facts)
- The legal contact, if the user has one (user's facts — never asked to give legal advice)
- Who signs the privacy review, and whether a written sign-off exists (user's facts)

## Clarifying questions when inputs are missing

Ask up to 3, then draft with `[CONFIRM]`:

1. Which fields does each surface carry — the page, the email, the logs, the events, the
   cache — or shall I mark them `[CONFIRM: fields]`?
2. What retention and deletion do you know for each of those sinks, or shall I mark them
   `[CONFIRM: retention]`?
3. Who signs the privacy review, and who answers legal questions for you?

## Steps

0. **Redact first.** Never as a note outside the artifact: if the paste still carries personal data, add a `Q-n` inside the artifact asking the user to paste field names and schemas, never real records:
   remove names, emails, addresses, account IDs and hostnames (`docs/EXPORTS.md`
   §Redaction).
1. **Pin the scope.** Name the change and the `REQ-n` it serves in the header.
2. **Inventory.** Personal data is data about an identifiable person. When the change handles
   none (only system data: resource sizes, metrics, configuration), say so in one line, list
   what was checked, and skip steps 3–6. Otherwise, one `PD-n` per data element the change collects, reads, stores, sends,
   logs or caches: where it goes, who can reach it, retention, source. Where it is stored or
   sent, and who can reach it, come from the input or are `[CONFIRM: storage]` /
   `[CONFIRM: access]`. *Personal data?* is
   `yes` / `no` only when the input classifies it; otherwise `[CONFIRM: legal]`. Retention is
   the user's period with its source, or `[CONFIRM: retention]`.
3. **Purpose & lawful basis.** For each `PD-n`, the purpose the input gives, or
   `[CONFIRM: purpose]`. Lawful basis is always `[CONFIRM: legal]` unless the user supplied
   their counsel's answer.
4. **Exposure without authentication.** Every surface a holder reaches without login: what
   they see, which `PD-n` it exposes (or "none"), the `REQ-n` that allows or forbids it, and
   the check (`M-n` guardrail, `FM-n` detection, `T-n` DoD) that holds it there.
5. **Logs & telemetry.** Every sink — request logs, events, caches, analytics: which `PD-n`
   it records, what it is needed for (the input's reason or `[CONFIRM: purpose]`), the
   action (keep, drop, truncate, `[CONFIRM]`), and *Maps to* a `T-n` / `FM-n` verbatim or
   "proposal".
6. **Deletion & retention path.** For each `PD-n`: what deletes it, on what trigger, which
   copies that covers (cache, logs, events, sent email), and the gap. Unknown is
   `[CONFIRM: deletion path]`.
7. **Proposals for the design.** Each gap with no `T-n`: the outcome needed, owned by the
   team that would carry it (a name from the input or `[CONFIRM: owner]`). The *For* cell
   names the `PD-n` / `FM-n` the proposal addresses, not the skill that would carry it.
   Never mint `T-n` or `FM-n`.
8. **Open questions.** `Q-n` with owner and needed-by date, or `[CONFIRM]` each.
9. **Sign-off.** Reviewer, scope, state, date. State is `not signed` unless the user supplied
   a written, dated sign-off. Then one recommendation line (ready / not ready to sign, with
   the open `PD-n`) and the legal line: compliance not assessed, `[CONFIRM: legal]`.
10. **Read-back pass.** Every element named has a `PD-n`; no lawful basis or classification
    chosen by the review; no retention period absent from the input; every unauthenticated
    surface has a row; every `PD-n` with a sink has a deletion row; sign-off not presented
    as given; no compliance claim. Plus: every number sourced or `[CONFIRM]`; ISO dates;
    owners named or `[CONFIRM: owner]`; only the registered ID prefixes
    (`shared/system-conventions.md` §ID prefixes); every table per the Output skeleton.
11. **Hand over.** Emit the privacy review ending with its Import-target block. Answer
    questions. Wait. Never auto-run the next role's skill.

## Output binding

`shared/output-schemas/privacy-review.md`.

## Output skeleton

Every `##` heading of the schema, in schema order; header rows verbatim.

```markdown
# Privacy review: [Title]

Kit 0.1.3 · Skill sec/privacy-review · Schema privacy-review@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: YYYY-MM-DD · Design: [design title] · Serves: [REQ-n]

## Data inventory
| ID | Data element | Personal data? | Stored or sent to | Who can reach it | Retention | Source |
|---|---|---|---|---|---|---|

## Purpose & lawful basis
| ID | Purpose (from the input) | Lawful basis |
|---|---|---|

## Exposure without authentication
| Surface | What a holder sees | PD-n exposed | Allowed by | Check |
|---|---|---|---|---|

## Personal data in logs & telemetry
| Sink | PD-n recorded | Needed for | Action | Maps to |
|---|---|---|---|---|

## Deletion & retention path
| ID | Deleted by | Trigger | Copies covered | Gap |
|---|---|---|---|---|

## Proposals for the design
| For | Gap | Outcome needed | Owner |
|---|---|---|---|

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|

## Sign-off
| Reviewer | Signs for | State | Date |
|---|---|---|---|

Recommendation: [prose]. Legal and regulatory compliance: not assessed by this review — [CONFIRM: legal].

## Handoff
To: [role/skill — e.g. dat/instrumentation-and-dashboard-spec, sde/technical-design-and-breakdown, or tpm/release-readiness-check for the sign-off] · Carries: [PD-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
Confluence — the privacy review page, a child of the design / RFC page.
Also: link this page from the design's §Security & privacy.
```

## Import target

Confluence — the privacy review page, a child of the design / RFC page.
Also: link this page from the design's §Security & privacy.

## Worked example

`tests/sec/privacy-review/fixture.md` — full input + expected artifact (synthetic, the
canonical order-status story). Recorded run: `tests/results/run-2026-11-28-v0.1.3-r2.md`, not every
check passed, so the skill stays `planned`.