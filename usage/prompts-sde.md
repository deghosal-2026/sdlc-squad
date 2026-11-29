# Prompt book — SDE (Software Development Engineer)

**Load first (every session):** `sdlc-squad prompt --role sde --skill <skill> | pbcopy`, then
paste once. By hand: `shared/system-conventions.md` → `shared/glossary-and-org.md`
(your `my-org.md` in place of the template glossary) → `roles/sde.md` → the skill's
`SKILL.md` → its bound schema, if its frontmatter names one. Or paste the one bundle
`usage/bundles/sde-<skill>.md` (pip users: bundles ship pre-built; `make bundles` is for clones).
**Redact personal data before pasting anything.** Every prompt below is a sample — swap in
your real facts; anything you leave out comes back as `[CONFIRM: ...]`, never invented.
The example paths are synthetic and every fact here is fictional, taken from the kit's
canonical story ([`../docs/0.1.3-plans/14-canonical-story.md`](https://github.com/deghosal-2026/sdlc-squad/blob/main/docs/0.1.3-plans/14-canonical-story.md)).

## 1. technical-design-and-breakdown — RFC + Jira-ready sub-tasks

**Paste with:** `skills/sde/technical-design-and-breakdown/SKILL.md`

```
Design this change. REQ-1: a customer can see an order's status without logging in.
REQ-2: no personal data is shown without authentication. EC-1: an order older than the
archive window ([CONFIRM: archive cutoff]) shows an "archived" message. Stories: US-1,
US-2, US-3. Pasted paths: services/checkout/status/router.py — route
GET /status/{order_ref}; services/checkout/status/handler.py — function get_status;
migrations/0431_add_state.py — reversible [source: paste]. Response fields: {state, eta}.
Dependencies from the program roadmap: DEP-1 status events (Checkout), DEP-2 email
template slot (Notifications). Undo mechanics: flag order_status_self_serve, default off,
on [CONFIRM: flag platform]; migration 0431 reverses. Ship as three PRs: migration 0431,
then the read path with its tests, then flag wiring (default off). Quote what you read;
anything not pasted stays CONFIRM. Include failure modes (FM-n) with detection paths, an
ordered rollback that says what it does NOT undo, and T-n tasks with DoDs.

[PASTE: real paths + file excerpts + API schemas]
```

**Import target:** Confluence — the RFC / tech design page.
Also: the Sub-tasks table imports as Jira sub-tasks; link the page from the GitHub tracking issue.

## 2. generate-test-ideas-and-cases — layered test matrix

**Paste with:** `skills/sde/generate-test-ideas-and-cases/SKILL.md`

```
Build the test matrix for the attached order-status design. Trace every REQ-n, AC-n and
FM-n (REQ-1, REQ-2, EC-1, the stories' AC-n, the design's FM-n) to at least one TC-n.
Automation surface per layer: [CONFIRM: test frameworks and CI jobs]. Environment
constraints: [CONFIRM: what cannot run end-to-end, and why]. Every layer heading appears
(empty ones say why); failure-injection cases name the fault.

[PASTE: the design (its §Failure modes) / the REQ-n and AC-n list]
```

**Import target:** Jira — the QA / test checklist.
Also: the Test matrix pastes into the PR's test-plan section.

## 3. pr-plan-and-rollback-notes — GitHub PR description

**Paste with:** `skills/sde/pr-plan-and-rollback-notes/SKILL.md`

```
Write the PR description for PR 2 of 3 — the read path with its tests (PR 1 is migration
0431, PR 3 is flag wiring, default off). The design is pasted below: its sub-tasks (T-n)
and its §Rollback. Implementation checklist in merge order; verification as the real
commands and outputs pasted below, referencing the test plan's TC-n; rollback copied from
the design verbatim — 1. Flag order_status_self_serve off. 2. Reverse migration 0431.
3. Purge the status cache ([CONFIRM: cache name]). It does not undo: status emails
already sent. Flag: order_status_self_serve, default off.

[PASTE: the design (T-n + §Rollback) / diff summary / test plan TC-n / verification
commands + outputs]
```

**Import target:** GitHub — the Pull Request description.

## 4. design-and-code-reviews — author gate + reviewer pass

**Paste with:** `skills/sde/design-and-code-reviews/SKILL.md`

```
Give me the review kit for PR 2 (the read path with its tests) — diff, PR description and
the design it implements pasted below. Team norms: size [CONFIRM: size norm], turnaround
[CONFIRM: turnaround norm], required reviewers [CONFIRM: CODEOWNERS]. Include the author
gate (one concern, self-review, both flag states verified) and the reviewer pass in order
(design → correctness → tests → naming → security), with file:line findings labeled
blocking or `nit:`, and a verdict.

[PASTE: the diff / PR description / the design / CI output, if any]
```

**Import target:** GitHub — the pull request under review.
(Design-doc review run: Confluence — a comment on the design page.)

## 5. deploy-plan-and-release — canary ladder + flag ledger

**Paste with:** `skills/sde/deploy-plan-and-release/SKILL.md`

```
Write the deploy and release plan for order-status self-serve. Flag:
order_status_self_serve, default off, on [CONFIRM: flag platform] — can it act
automatically: [CONFIRM]. Migration 0431 runs pre-deploy, reversible. Rollback (the
design's text, verbatim): 1. Flag order_status_self_serve off. 2. Reverse migration 0431.
3. Purge the status cache ([CONFIRM: cache name]). It does not undo: status emails already
sent. Deploy window: before the change freeze from 2026-12-21. Promote approver per
stage: [CONFIRM: approver]. Monitoring: [CONFIRM: dashboards + alerts]. Ramp, bake and
thresholds: [CONFIRM] each — do not propose them. On-call: [CONFIRM: who can flip the flag
at 2am]. Comms: [CONFIRM: who, channel, when]. Smoke rows reference the test plan's TC-n;
gates align to the TPM go/no-go checklist. Every flag gets an owner and a removal date.

[PASTE: the design §Rollback + migration order / test plan TC-n / TPM go/no-go checklist]
```

**Import target:** GitHub — the release issue.
Also: the runbook-order section pastes into the Confluence runbook page.

## 6. record-decision — one ADR (planned)

**Paste with:** `skills/sde/record-decision/SKILL.md`

```
Record this decision: guests see an order's status without logging in, through
GET /status/{order_ref}, which returns {state, eta} and nothing else, behind the flag
order_status_self_serve, default off. The choice is taken. Forces: REQ-1, REQ-2; 412
"where is my order" tickets last month [source: queue export]; 65% of tracking visits
logged out [source: tracking analytics export]. Alternatives: status only after login
(fails REQ-1); the chatbot (non-goal, parked). Paste the design's Rollback verbatim.
Owner and deciders: [CONFIRM: names]. One decision only; anything not supplied stays
CONFIRM.

[PASTE: the design's Alternatives considered + Rollback + Open questions]
```

**Import target:** Confluence — the decision log.
