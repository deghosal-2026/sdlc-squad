# Prompt book — DAT (Data & Analytics)

**Load first (every session):** `sdlc-squad prompt --role dat --skill <skill> | pbcopy`, then
paste once. By hand: `shared/system-conventions.md` → `shared/glossary-and-org.md`
(your `my-org.md` in place of the template glossary) → `roles/dat.md` → the skill's
`SKILL.md` → its bound schema, if its frontmatter names one. Or paste the one bundle
`usage/bundles/dat-<skill>.md` (pip users: bundles ship pre-built; `make bundles` is for clones).
**Redact personal data before pasting anything.** Every prompt below is a sample — swap in
your real facts; anything you leave out comes back as `[CONFIRM: ...]`, never invented.
The example company (Meridian Outfitters) and every fact here are fictional, taken from the
kit's canonical story ([`../docs/0.1.3-plans/14-canonical-story.md`](https://github.com/deghosal-2026/sdlc-squad/blob/main/docs/0.1.3-plans/14-canonical-story.md)).
`instrumentation-and-dashboard-spec` is built; `design-experiment-and-readback` is
`planned` (its last recorded run did not pass every check).

## 1a. design-experiment-and-readback — design run

**Paste with:** `skills/dat/design-experiment-and-readback/SKILL.md`

```
Design run: design an experiment for the order-status self-serve flag. Decision: whether to
widen order_status_self_serve from the experiment split to all orders; decider Rina Shah.
Metrics block pasted below (M-1 primary, M-3 guardrail with threshold 0). Unit: order,
50/50 on the flag; treatment orders get the guest status link. Baseline: 412 "where is my
order" tickets last month [source: queue export]; orders last month 20,600 [source: order
export]. Smallest effect worth acting on: 25% relative reduction in tickets per order.
Significance level 0.05 two-sided, power 0.80. Show the sample-size formula and every step.
Start date: [CONFIRM: start date]. Change freeze from 2026-12-21.

[PASTE: the PRD's §Rollout & metrics block (M-n with definitions, baselines, thresholds)]
```

**Import target:** Confluence — the experiment page for this initiative.

## 1b. design-experiment-and-readback — read-back run

**Paste with:** `skills/dat/design-experiment-and-readback/SKILL.md`

```
Read-back run: read back EXP-1 from the results below — counts and rates per arm, the
difference, guardrail M-3 against its threshold of 0, the split ratio and the sample reached
against the design's n. Name a test result only if the paste has the counts per arm or the
test output; otherwise describe the difference, do not test it. End with a recommendation
for the decider, not a decision.

[PASTE: the EXP-1 design + result counts per arm (units and tickets), with run dates]
```

**Import target:** Confluence — the experiment page for this initiative.

## 2. instrumentation-and-dashboard-spec — events, panels, data-quality checks

**Paste with:** `skills/dat/instrumentation-and-dashboard-spec/SKILL.md`

```
Write the instrumentation and dashboard spec for the order-status metrics block (M-1..M-3,
pasted below). Tracked today: the support queue export ("where is my order" tickets, each
with its order reference) and the tracking analytics export (order-tracking page visits,
logged in or logged out; 18,000 last month, 65% logged out). New: the design's status-read
event (T-4, in get_status), name and properties not final. Dashboard tool and tables:
[CONFIRM: tool and tables]. Emitting owners: [CONFIRM: owners]. Data-quality thresholds:
[CONFIRM: thresholds] — do not propose them.

[PASTE: the metrics block + event list / tracking plan + the privacy review's PD-n, if any]
```

**Import target:** Confluence — the analytics spec page for this initiative.
Also: the Events table pastes into the team's tracking plan, by hand.
