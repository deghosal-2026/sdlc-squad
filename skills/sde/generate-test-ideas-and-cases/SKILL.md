---
name: generate-test-ideas-and-cases
description: "Produces a layered test plan: TC-n cases across unit, integration, contract/API, end-to-end/smoke and non-functional/failure-injection layers, each with preconditions, expected result and verification type, traced to REQ-n/AC-n and design failure modes, with coverage notes for what is not tested and why. Use when a design or story needs test cases or a QA checklist, or an SDE asks \"what should we test\"."
metadata:
  role: sde
  status: built
  created: 2026-11-22
  output-schema: shared/output-schemas/test-plan-and-cases.md
---

# generate-test-ideas-and-cases — layered test matrix

## What it produces

One test plan bound to `shared/output-schemas/test-plan-and-cases.md`: a test matrix by
layer — Unit · Integration · Contract / API · End-to-end / smoke · Non-functional / failure
injection — with Scenario, Preconditions / input, Expected result, Verification and the
`REQ-n`/`AC-n`/`FM-n` it serves per case, plus coverage notes stating what is deliberately
not covered.

## RACI row

`Test plan & cases` — **SDE A/R** (`shared/raci.md`); PMT I · TPM I · SDM C · UXD I · SRE I · SEC I · DAT —.

## Boundaries

- Does not mint failure modes: `FM-n` come from `sde/technical-design-and-breakdown`; a new
  failure mode spotted here is listed as a proposal for the design, not numbered.
- Does not write the PR's verification table (`sde/pr-plan-and-rollback-notes`) or the
  deploy smoke gates (`sde/deploy-plan-and-release`); both reuse the `TC-n` minted here.
- Does not run the tests or report results; it plans them.

## Inputs required

- The feature/design being tested, with its `REQ-n` / `AC-n` (paste or link)
- The failure modes worth inducing — the design's §Failure modes & edge cases `FM-n` rows,
  if a design was run (paste)
- The automation surface that exists: test frameworks, CI jobs, per layer (user's facts)
- Environment constraints: what cannot be tested end-to-end, and why (user's facts)

## Clarifying questions when inputs are missing

Ask up to 3, then draft with `[CONFIRM]`:

1. May I have the design (or its §Failure modes) and the `REQ-n` / `AC-n` list — or shall
   cases trace to `[CONFIRM: source]`?
2. Which test frameworks and CI jobs exist today, per layer?
3. What cannot run end-to-end here — environment, cost, flake — so it goes in coverage
   notes instead of being guessed?

## Steps

0. **Redact first.** Never as a note outside the artifact: if the paste still carries personal data, add a `Q-n` inside the artifact asking the user to remove customer data, credentials and internal
   hostnames from pasted designs, fixtures and logs before pasting (`docs/EXPORTS.md`
   §Redaction).
1. **Pin the scope.** Feature + design revision + what is explicitly out of test (with the
   reason — cost, flake, environment).
2. **Enumerate per layer.** Rows in the fixed layers, spelled as the schema spells them —
   `Unit`, `Integration`, `Contract / API`, `End-to-end / smoke`, `Non-functional / failure
   injection`. Every layer appears at least once; an empty layer is one row
   "none — <reason>", never a silent gap.
3. **Happy paths first, then their shadows.** Every happy-path `TC-n` implies at least one
   failure-path row, or a stated reason why not. Negative paths are not optional.
4. **Name the injected fault.** Failure-injection cases name the fault: timeout, 5xx,
   partial write, poison message, flag flipped mid-read. "Failure occurs" is not a case.
5. **Assign verification.** One of `automated: <framework or job>` / `manual: <steps>` /
   `review: <who>`. Each case states its type — "hopefully" is not a type.
6. **Trace to requirements.** Each case's *Serves* cell names the `REQ-n`/`AC-n`/`FM-n` it
   checks. Every `REQ-n`/`AC-n` from the input maps to at least one `TC-n`, or is listed in
   coverage notes as uncovered (with the reason). Never trace to an ID the input does not
   contain.
7. **Coverage notes.** What is not covered and why: cost, flake risk, environment. Silence
   here is the failure mode. Also list each happy-path `TC-n` with its negative shadow
   (`TC-n → TC-n`), or the reason it has none. An expected result names only status codes,
   counts and thresholds the input gives; otherwise `[CONFIRM: status code]` /
   `[CONFIRM: count]`.
8. **Read-back pass.** Layers all present and spelled exactly; a negative shadow for every
   happy path, contract cases included (or the stated reason); every case typed from the
   allowed set; every *Serves* cell an ID from the input; no case asserting a number or threshold
   the inputs never supplied. Plus: every number sourced or `[CONFIRM]`; ISO dates; owners are
   people or `[CONFIRM: owner]`; only the registered ID prefixes (`shared/system-conventions.md`
   §ID prefixes); every table per the Output skeleton.
9. **Hand over.** Emit the matrix ending with its Import-target block. Answer questions.
   Wait. Never auto-run the next role's skill.

## Output binding

`shared/output-schemas/test-plan-and-cases.md`.

## Output skeleton

Header row verbatim from the schema.

```markdown
# Test plan — [Feature]

Kit 0.1.3 · Skill sde/generate-test-ideas-and-cases · Schema test-plan-and-cases@0.1.3

> Scope: [what is in test] · Out of scope: [what is not, and why]

## Test matrix
| ID | Layer | Scenario | Preconditions / input | Expected result | Verification | Serves |
|---|---|---|---|---|---|---|

## Coverage notes

## Handoff
To: [role/skill — e.g. sde/pr-plan-and-rollback-notes, or sde/deploy-plan-and-release] · Carries: [TC-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
```

## Import target

Jira — the QA / test checklist.
Also: the Test matrix pastes into the PR's test-plan section.

## Worked example

`tests/sde/generate-test-ideas-and-cases/fixture.md` — full input + expected artifact
(synthetic). Recorded run: `tests/results/run-2026-11-22-v0.1.0.md`. Condensed shape:

```markdown
Input: "Design: GET /status/{order_ref}, signed link, no PII unauthenticated (REQ-1;
FM-1 forged sig; FM-2 PII in unauthenticated render). Unit: pytest. Contract: schema
tests in CI. E2E: playwright, staging only. Alerts: Grafana."

→ # Test plan — order-status self-service
  ## Test matrix
     TC-1 Unit: valid ref parses · automated: pytest · REQ-1
     TC-2 Unit: malformed ref → [CONFIRM: error code] · automated: pytest · REQ-1
     TC-3 Unit: forged sig rejected → [CONFIRM: error code] · automated: pytest · FM-1
     TC-4 Integration: router → handler, no session → redacted view · automated: pytest · FM-2
     TC-5 Contract / API: response matches schema, PII fields absent · automated: CI schema test · REQ-1
     TC-6 Contract / API: response carrying a PII field fails the schema test · automated: CI schema test · FM-2
     TC-7 End-to-end / smoke: guest link renders status (staging) · automated: playwright · REQ-1
     TC-8 Non-functional / failure injection: inject forged-sig burst → [CONFIRM: alert from design FM-1] fires ·
          manual: replay script, watch Grafana · FM-1
  ## Coverage notes — no production E2E (environment): staging only;
     load: not covered [CONFIRM: perf environment]
  ## Import target — Jira QA checklist · Also: Test matrix into the PR's test-plan section
```
