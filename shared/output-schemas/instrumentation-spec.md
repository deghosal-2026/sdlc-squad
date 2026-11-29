# Output schema — Instrumentation and dashboard spec

Version: 0.1.3

Bound by: `dat/instrumentation-and-dashboard-spec`. The metrics block, the design's
§Observability and the experiment design reference its `EV-n` and `DB-n`; they do not bind
this schema.

## Canonical shape

```markdown
# Instrumentation and dashboard spec: [feature]

Kit 0.1.3 · Skill [role/skill] · Schema instrumentation-spec@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: YYYY-MM-DD ·
> Serves: [M-n list, from the metrics block]

## Events
| ID | Event name | Fires when | Properties | Exists today? | Serves (M-n) | Emitting owner |
|---|---|---|---|---|---|---|
| EV-1 | ... | ... | ... | Yes [source: ...] / No — needs emitting | M-n | [name or CONFIRM: owner] |

## Property checks
| Event | Property | Needed for | Personal data? | Source |
|---|---|---|---|---|

## Dashboard panels
| ID | Panel | Shows (M-n) | Definition | Query | Baseline or threshold | Owner |
|---|---|---|---|---|---|---|
| DB-1 | ... | M-n | numerator / denominator, in words | [query, or CONFIRM: query] | ... | ... |

## Data-quality checks
| Check | On | Rule | Threshold | Action on failure | Owner |
|---|---|---|---|---|---|

## Handoff
To: [role/skill — e.g. sde/technical-design-and-breakdown for event tasks, or dat/design-experiment-and-readback] · Carries: [EV-n / DB-n] · Open: [every CONFIRM item in the artifact, verbatim, blocking first — or none]

## Import target
Confluence — the analytics spec page for this initiative.
Also: the Events table pastes into the team's tracking plan, by hand.
```

## Rules

- **One event row per measurement need.** Every `M-n` the spec serves has at least one
  `EV-n` behind its numerator and its denominator; an `M-n` with no event is named as a gap.
- **Existence-checked.** Every event is "Yes" with its source, or "No — needs emitting".
  Event names and properties not yet agreed stay `[CONFIRM: event name]` /
  `[CONFIRM: property name]`; the need is stated, the name is not invented.
- **Personal data is checked, not assumed.** Every property's Personal data? cell is "No",
  a `PD-n` from the SEC privacy review, or `[CONFIRM: PD-n from the privacy review]`.
- **Queries come from the user's warehouse.** A panel's Query cell is the user's query or
  `[CONFIRM: query]`; the Definition cell states the logic in words, from the metrics block.
- **Thresholds come from the user.** A panel or check threshold is the user's number, a
  metrics-block threshold referenced by `M-n`, or `[CONFIRM: threshold]`. No default
  freshness, null-rate or volume number.
- **Engineering metrics are not panels here.** Latency and error rate belong to the SRE's
  `SLI-n` and the design's §Observability; this spec names them on one line and hands off.
- Dates ISO `YYYY-MM-DD`; owners named or `[CONFIRM: owner]`.
- IDs follow `shared/system-conventions.md` §ID prefixes: this spec mints `EV-n` and `DB-n`
  and references `M-n`, `T-n`, `PD-n` and `SLI-n` verbatim.
- **Handoff.** The `## Handoff` line, immediately before the Import target, names the next
  skill (`usage/RELAY.md` transitions), the IDs it carries, and every distinct `[CONFIRM]`
  item in the artifact, verbatim — never silently dropped (`usage/RELAY.md`).
