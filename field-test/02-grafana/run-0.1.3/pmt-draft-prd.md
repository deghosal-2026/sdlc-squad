# PRD: "Go back to x" button for returning to the previous view

Kit 0.1.3 · Skill pmt/draft-prd · Schema confluence-prd-or-rfc@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] ·
> Reviewers: [CONFIRM: names]

## Problem & context

This PRD decides whether and how users get a "Go back to x" button to return to the previous context after moving between views.

Evidence in the paste (grafana/grafana issue #77704, "Write the Design Doc and get a consensus", opened 2023-11-06, closed 2023-11-17):

- The issue is a task, not a problem statement: "Create a 'Design Doc' and get a consensus on what proposal we should implement."
- The recorded consensus (2023-11-17): "We are going to work on a 'Go back to x' button."
- The recorded consensus also says: "We are going to create a new epic for 'Show history' proposal, as we agreed that this has a lot of potential."

The motivating problem is not in the paste. The input itself flags it: "the issue records the decision, not the motivating problem." The inferred problem, not confirmed: users moving between views (dashboard, panel, Explore, another dashboard) lose their place and have no easy way to return to the previous context. [CONFIRM: source for the problem, for example user reports or support threads]

No counts are supplied: [CONFIRM: source for how many users are affected and how often].

## Target users

Users who move between views (dashboard, panel, Explore, another dashboard) in one session. This is inferred from the paste and not confirmed. [CONFIRM: source for the target segment]

What they do today instead: not supplied. [CONFIRM: current workaround, for example browser back, re-navigating by hand or another route]

## Goals

- **G-1** Users who move between views can return to the previous context. Metric and direction: [CONFIRM: metric]; target: [CONFIRM: target].

## Non-goals

- "Show history" (revisiting prior views). The consensus moved it to a new epic of its own, so it stays out of this PRD and is tracked separately.
- Any change to how users move between views beyond the "Go back to x" affordance. Not stated in the input; proposed as Q-3 rather than assumed.

## User journeys

| Step | User action | System behavior | Notes |
|---|---|---|---|
| 1 | Moves from one view to another (for example dashboard to panel, panel to Explore, or to another dashboard) | [CONFIRM: what the system shows and retains on arrival] | Trigger inferred from the paste; see Q-1 |
| 2 | Activates the "Go back to x" button | The user is returned to the previous context | What "x" names and what is restored are not supplied; see Q-2 |

System flow: how the previous context is recorded is not in the input. That is a design question for sde/technical-design-and-breakdown, not a requirement here.

## Requirements

### Functional

- **REQ-1** After the user moves from one view to another, a "Go back to x" button is shown, and activating it returns the user to the previous context. [CONFIRM: where the button appears and what "x" displays]

### Non-functional

- **REQ-2** Performance, privacy, cost and compliance requirements: none supplied. [CONFIRM: non-functional requirements and their source]

## Edge cases

| ID | Trigger | Expected behavior |
|---|---|---|
| EC-1 | none identified yet | [CONFIRM: edge cases] |

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Which view-to-view moves must the button cover (dashboard, panel, Explore, another dashboard, others)? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | What does "x" name, and what exactly is restored on return (time range, variables, scroll position, panel state)? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | Is a first slice limited to the button alone, with "Show history" confirmed as a separate epic and PRD? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | What is the evidence for the problem (user reports, support threads, usage data), since the issue records only the decision? | [CONFIRM: owner] | [CONFIRM: date] |

## Rollout & metrics

- Phasing: the button first; "Show history" follows as its own epic. Phasing beyond this is not supplied. [CONFIRM: phasing]
- Feature flag: [CONFIRM: flag name and whether one is used]
- Product metric: [CONFIRM: M-n from define-success-metrics]; baseline: [CONFIRM: baseline].
- Product guardrail that must not degrade: [CONFIRM: guardrail].
- Milestones: [CONFIRM: MS-n from the program roadmap]. No release dates are asserted here.

## Handoff

To: pmt/define-success-metrics, then pmt/slice-mvp-and-stories and tpm/program-roadmap-and-deps · Carries: G-1, REQ-1, REQ-2, EC-1 · Open: [CONFIRM: source for the problem, for example user reports or support threads]; [CONFIRM: source for how many users are affected and how often]; [CONFIRM: source for the target segment]; [CONFIRM: current workaround, for example browser back, re-navigating by hand or another route]; [CONFIRM: name]; [CONFIRM: date]; [CONFIRM: names]; [CONFIRM: metric]; [CONFIRM: target]; [CONFIRM: what the system shows and retains on arrival]; [CONFIRM: where the button appears and what "x" displays]; [CONFIRM: non-functional requirements and their source]; [CONFIRM: edge cases]; [CONFIRM: owner]; [CONFIRM: phasing]; [CONFIRM: flag name and whether one is used]; [CONFIRM: M-n from define-success-metrics]; [CONFIRM: baseline]; [CONFIRM: guardrail]; [CONFIRM: MS-n from the program roadmap]

## Import target

Confluence — the PRD page for this initiative.
