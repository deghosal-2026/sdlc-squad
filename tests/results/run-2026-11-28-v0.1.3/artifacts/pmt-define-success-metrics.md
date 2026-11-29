Here is the metrics block for the order-status self-serve PRD. It is drafted from your message only. Gaps are marked `[CONFIRM: ...]`. I did not set any targets or dates.

Before you import it, these are still open. I would normally ask about them first:

1. **Target for G-1 / M-1.** You said the target is not agreed. I need the target, plus the number of orders shipped last month so the north star has a denominator.
2. **Other guardrail thresholds.** Only the personal-data threshold (0) is set. M-6 (login and account-access tickets) needs a threshold, or you can drop it.
3. **Final status-read event, review date and decider.** I need the event's final name and properties, the ISO review date, and who makes the call at the review.

The material is labelled fictional, so I have not flagged any personal data in it. For real runs, redact customer data before you paste it into any chat.

---

# Order-status self-serve: Rollout & metrics block

## Rollout & metrics

**Outcome served:** G-1, cut order-status ("where is my order") tickets from 412/month. The target is not agreed yet: `[CONFIRM: target]`.

**Phasing:** the feature ships behind the flag `order_status_self_serve`, which is off by default. Rollout steps and percentages are `[CONFIRM: rollout steps]`. Milestones come from the program roadmap, `[CONFIRM: MS-n from the program roadmap]`. This block sets no release dates.

**Constraint carried from the PRD:** REQ-2 says no personal data is shown without authentication. 65% of order-tracking page visits are logged out (tracking analytics export). So the logged-out path is where both adoption (M-3) and the guardrail (M-5) are decided.

| ID | Tier (north star / supporting / guardrail) | Name | Numerator / denominator | Baseline | Target or threshold | Source | Owner |
|---|---|---|---|---|---|---|---|
| M-1 | north star | Order-status ticket rate | "Where is my order" tickets / orders shipped, per calendar month | 412 tickets last month (raw count); per-order rate `[CONFIRM: orders shipped last month]` | `[CONFIRM: target]` (not agreed yet) | Support queue export (tickets); `[CONFIRM: source for orders shipped]` | Rina Shah |
| M-2 | supporting (adoption, explains M-1) | Status-read rate | Status-read events / order-tracking page visits | `[CONFIRM: baseline]`; the event is not emitted yet, so the baseline is the first `[CONFIRM: period]` after flag-on | `[CONFIRM: target]` | Tracking analytics export (visits); status-read event (new) | Rina Shah |
| M-3 | supporting (adoption on the logged-out path, explains M-2) | Logged-out reach | Status-read events from visits that started logged out / logged-out order-tracking page visits | Logged-out share of visits: 65% (context, not this metric's baseline); M-3 itself `[CONFIRM: baseline]` | `[CONFIRM: target]` | Tracking analytics export; status-read event (new) | Rina Shah |
| M-4 | supporting (outcome per read, connects M-2 to M-1) | Contact after read | Status reads followed by a "where is my order" ticket for the same order within `[CONFIRM: window]` / status reads | `[CONFIRM: baseline]`; needs the status-read event and a ticket-to-order link | `[CONFIRM: target]` | Status-read event (new); support queue export | Rina Shah |
| M-5 | guardrail | Personal data shown without authentication | Status-read events with personal data shown in an unauthenticated session / all status-read events | `[CONFIRM: baseline]`; not measurable until the status-read event carries the properties below | 0 (given by Rina Shah) | REQ-2; threshold from Rina Shah | Rina Shah |
| M-6 | guardrail (proposed) | Login and account-access ticket rate | Login / account-access tickets / orders shipped, per calendar month | `[CONFIRM: baseline from the support queue export]` | `[CONFIRM: threshold]` | Support queue export `[CONFIRM: category exists]` | Rina Shah |

M-6 is a proposal. REQ-2 sends logged-out visitors to authentication, so tickets may move from "where is my order" to "can't log in" instead of going away. Keep it with a threshold, or drop it.

Engineering guardrails for the design's §Observability: status-read latency, status lookup error rate, authentication failure rate on the status path. Names only; thresholds are set in the design.

| Event | Fires when | Properties | Exists today? | Serves (M-n) | Emitting owner |
|---|---|---|---|---|---|
| "Where is my order" ticket created | A ticket is filed in the support queue under the order-status category | category, created date, order reference `[CONFIRM: captured today?]` | Yes (support queue export) | M-1, M-4 | `[CONFIRM: owner]` |
| Login / account-access ticket created | A ticket is filed under the login / account-access category | category, created date | `[CONFIRM: category exists in the support queue]` | M-6 | `[CONFIRM: owner]` |
| Order-tracking page visit | A visitor opens the order-tracking page | logged-in or logged-out state, visit date | Yes (tracking analytics export) | M-2, M-3 | `[CONFIRM: owner]` |
| Orders shipped | An order ships (or a monthly count from the order system) | ship date | `[CONFIRM: source]` | M-1, M-6 | `[CONFIRM: owner]` |
| Status-read event (working name; `[CONFIRM: final event name]`) | An order status is shown to the user | Final list `[CONFIRM: properties]`; these metrics need: session authenticated (yes/no), visit started logged out (yes/no), personal data shown (yes/no), order reference, flag `order_status_self_serve` state | No, needs emitting (name and properties not final) | M-2, M-3, M-4, M-5 | `[CONFIRM: owner]` |

DAT's instrumentation spec gives each event its `EV-n` number. This block names events but does not number them.

| Review date | Decision rule | Decider |
|---|---|---|
| `[CONFIRM: review date]` | If M-1 has not moved ≥ `[CONFIRM: target]` from baseline (412 tickets/month; per-order rate `[CONFIRM: baseline]`) by `[CONFIRM: review date]` → `[CONFIRM: action]` | `[CONFIRM: owner]` |
| `[CONFIRM: check cadence while the flag is on]` | If M-5 is above 0 at any check → `[CONFIRM: action; proposed: switch order_status_self_serve off]` | `[CONFIRM: owner]` |
| `[CONFIRM: review date]` | If M-6 is above `[CONFIRM: threshold]` by `[CONFIRM: review date]` → `[CONFIRM: action]` | `[CONFIRM: owner]` |

Not verified here: the 412 and 65% figures (taken as given from the two exports), whether the support queue records an order reference, and whether personal-data exposure can be detected from analytics alone. The measurement method for M-5 is `[CONFIRM: method; SEC privacy review]`.

## Import target

Confluence: the order-status self-serve PRD page, as its §Rollout & metrics section.
