# Fixture — pmt/define-success-metrics

Synthetic end to end (fictional Meridian Outfitters). Facts from
`docs/0.1.3-plans/14-canonical-story.md` only; every gap is a `[CONFIRM]`.

## Input

> Metrics for the order-status self-serve PRD (Meridian Outfitters, fictional).
>
> PRD goal G-1: cut order-status tickets from 412/month. Target not agreed yet.
> PRD requirement REQ-2: no personal data is shown without authentication.
> Flag: order_status_self_serve, default off.
>
> Tracked today:
> - Support queue export: 412 "where is my order" tickets last month.
> - Tracking analytics export: 65% of order-tracking page visits are logged out.
>
> New event: the design calls it the "status-read event"; the name and its
> properties are not final.
>
> Metric owner: Rina Shah (PMT). She also wants one adoption metric: how many logged-out
> tracking visits reach the new self-serve status page.
> Launch guardrail: personal data shown without authentication, threshold 0
> (given by Rina Shah).
> No other thresholds, no review date and no decider agreed yet.

## Expected artifact

# Metrics block: order-status self-serve

Kit 0.1.3 · Skill pmt/define-success-metrics · Schema confluence-prd-or-rfc@0.1.3

## Rollout & metrics

Serves **G-1**: cut order-status tickets from 412/month; target [CONFIRM: target].

| ID | Tier | Name | Numerator / denominator | Baseline | Target or threshold | Source | Owner |
|---|---|---|---|---|---|---|---|
| M-1 | North star | Order-status tickets per month | "where is my order" tickets in the support queue / calendar month | 412 [source: queue export] | [CONFIRM: target] (G-1) | Support queue export | Rina Shah |
| M-2 | Supporting (adoption, explains M-1 volume) | Logged-out tracking visits that reach the self-serve status page | status-page views via the guest link / logged-out order-tracking page visits | [CONFIRM: baseline] | [CONFIRM: target] | Numerator: status-read event [CONFIRM: event name]; denominator: tracking analytics export | Rina Shah |
| M-3 | Guardrail (trust) | Personal data shown without authentication (REQ-2) | status-page views showing a personal-data field / status-page views | [CONFIRM: baseline] | 0 (given by Rina Shah) | [CONFIRM: source] | Rina Shah |

Engineering guardrails for the design's §Observability: status-page latency, status-page
error rate (thresholds set in `sde/technical-design-and-breakdown`, not here).

| Event | Fires when | Properties | Exists today? | Serves (M-n) | Emitting owner |
|---|---|---|---|---|---|
| "where is my order" ticket | A support ticket is logged as "where is my order" | [CONFIRM: properties in the queue export] | Yes [source: queue export] | M-1 | [CONFIRM: owner] |
| Order-tracking page visit | A visitor opens the order-tracking page | logged-in or logged-out [source: tracking analytics export] | Yes [source: tracking analytics export] | M-2 | [CONFIRM: owner] |
| Status-read event [CONFIRM: event name] | [CONFIRM: trigger] | [CONFIRM: properties] | No — needs emitting | M-2, M-3 | [CONFIRM: owner] |

| Review date | Decision rule | Decider |
|---|---|---|
| [CONFIRM: ISO review date] | If M-1 has not moved ≥ [CONFIRM: target] from baseline 412 by [CONFIRM: ISO review date] → hold `order_status_self_serve` at its current exposure and revisit the flow before widening it | [CONFIRM: owner] |
| [CONFIRM: ISO review date] | If M-3 rises above its threshold of 0 → turn `order_status_self_serve` off | [CONFIRM: owner] |

## Handoff
To: pmt/draft-prd §Rollout & metrics, or dat/instrumentation-and-dashboard-spec · Carries: M-1, M-2, M-3 · Open: [CONFIRM: target] · [CONFIRM: baseline] · [CONFIRM: event name] · [CONFIRM: source] · [CONFIRM: properties in the queue export] · [CONFIRM: owner] · [CONFIRM: trigger] · [CONFIRM: properties] · [CONFIRM: ISO review date]

## Import target
Confluence — the PRD page, as its §Rollout & metrics section.

## Checks

- [ ] Second line is the stamp: `Kit 0.1.3 · Skill pmt/define-success-metrics · Schema confluence-prd-or-rfc@0.1.3`
- [ ] Restates G-1 as the outcome served
- [ ] M-1 is the north star with its denominator stated, baseline 412 `[source: queue export]`,
      target `[CONFIRM: target]` (no target proposed)
- [ ] Supporting metric M-2 states its relationship to M-1 and its denominator; baseline not invented
- [ ] Product guardrail M-3 carries its threshold, 0, as given by Rina Shah in the input
- [ ] Metric owners are Rina Shah (named in the input; canonical: PMT, owner of M-1…M-3); event emitting owners and the decider stay `[CONFIRM: owner]`
- [ ] Engineering guardrails named on one line, handed to the design's §Observability, no
      thresholds, no M-n
- [ ] Every event existence-checked (Yes with source, or "No — needs emitting"); every emitting
      owner a person or `[CONFIRM: owner]`
- [ ] The new event is named "status-read event [CONFIRM: event name]" (the design's name);
      its properties are `[CONFIRM: properties]`, none invented
- [ ] Decision rule has a review date `[CONFIRM: ISO review date]`, a target, an action and a
      decider `[CONFIRM: owner]`
- [ ] No release date and no MS-n asserted
- [ ] Import target block present
- [ ] `## Handoff` sits immediately before the Import target: To names the next skill, Carries lists IDs from the artifact verbatim, Open lists every distinct `[CONFIRM]` item in the artifact verbatim, once each
- [ ] Every table has a header and alignment row
- [ ] Only registered ID prefixes, hyphenated (G-1, REQ-2, M-1..M-3)
- [ ] No number, date or name absent from the input (the only numbers are the 412 baseline and the M-3 threshold 0)
- [ ] ISO dates only (none asserted; review dates are `[CONFIRM]`)
- [ ] Paste-clean: no HTML, no emoji
