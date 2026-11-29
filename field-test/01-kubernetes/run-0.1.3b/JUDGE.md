# JUDGE — field test 01 (Kubernetes KEP-1287), rerun 0.1.3b vs 0.1.3

Judged as a SIG-Node engineer. Read: `input.md`, `answer-key.md`, `run-0.1.3/JUDGE.md`, the six BEFORE artifacts in `run-0.1.3/` and the six AFTER artifacts here. Nothing else was edited.
Claims about Kubernetes that are not in `answer-key.md` are marked "(outside key)" and need checking before anyone quotes them.
[CONFIRM] counts are body counts (Handoff `To:` lines excluded), occurrences / distinct strings.

## 1. Summary table

| Artifact | Before | After | [CONFIRM] before -> after | Reason |
|---|---|---|---|---|
| pmt-define-success-metrics | rewrite | light edits | 30/15 -> 45/12 | M-1 now divides applied-with-start-time-and-restart-count-unchanged by all submitted resizes, so it can fail. M-2 (adoption), M-3 (actor told) and M-4 (restarts after resize guardrail) are real. Event names are analytics events, where Kubernetes would use kubelet metrics. |
| sde-technical-design-and-breakdown | rewrite | light edits | 115/51 -> 79/27 | Now a reviewable design. It has a per-container setting, a status outcome, a 7-step kubelet/CRI flow with re-read and compare, version skew, start-up reconcile and an alpha/beta/GA gate. It still misses the subresource, the allocated state and Deferred. |
| dat-instrumentation-and-dashboard-spec | rewrite | rewrite (milder) | 40/18 -> 52/13 | Still five analytics events, "No - needs emitting", and panels with `[CONFIRM: query]`. System metrics are accepted only as a hedge (`[CONFIRM: source type]`), and the engineering metrics are handed off in one line. The design's counters and gauge (the real shape) are not used. |
| sec-privacy-review | rewrite | light edits | 89/25 -> 15/9 | "This change handles system data only, so no `PD-n` is minted." That is the two-line N/A a SIG would write. It then adds four empty tables, a Q-1 asking whether Pod names identify a person, and "not ready to sign". Trim to one paragraph. |
| sde-record-decision | rewrite | light edits | 18/18 -> 8/7 | The status is pending, with a `Proposed:` choice that names a mechanism: kubelet applies via `UpdateContainerResources`, reports in Pod status. Alternatives include "always restart", which is the real `RestartContainer`. "Let the kubelet decide silently" is a straw man. |
| sde-deploy-plan-and-release | rewrite | light edits | 142/75 -> 119/43 | The percentage ramp is gone. It proposes a versioned feature gate (alpha off, beta on, GA locked then removed) and notes a gate change needs a component restart. Both are right. It is still 16 KB of runbook, comms and TC-n blanks. |

Overall: 434 occurrences / 202 distinct before, 318 / 111 after.

## 2. Design vs answer key

### Now proposed (AFTER, all labelled `Proposed:`)

| Real element | Where in AFTER | How close |
|---|---|---|
| Per-container resize policy | T-7, FM-8; fallback "restart where PRD Q-4 allows" | Matches `resizePolicy` in shape. Values left as `[CONFIRM: allowed settings]`, so `NotRequired`/`RestartContainer` is not named. The "always restart" alternative is `RestartContainer`. |
| Status reporting for the initiating actor | Pod status "applied / in progress / not possible" plus a reason from a fixed list (T-9) | Close to `PodResizeInProgress` and `PodResizePending(Infeasible)`. There is no `Deferred`. |
| Kubelet/CRI flow | Flow steps 3-7: read via the CRI query, check setting and node room, `UpdateContainerResources`, re-read and compare, report. FM-2 reconciles at kubelet start. FM-11 handles runtime skew. | Good. It matches the key's "UpdateContainerResources contract updated, no deliberate restarts" and a CRI status read-back. |
| Feature gate with graduation | Deploy plan: alpha, beta, GA, "gate locked on, then removed"; the gate is read at component start | Right shape. It has one anonymous gate. The key has two, scoped to apiserver, scheduler and kubelet. |
| Desired vs actual state | Flow step 1: "desired resources differ from its configured resources"; re-read step 6 | Only a hint. |
| Memory/CPU only, no QoS change | FM-6, FM-7 | From the input's non-goals. |
| Metrics | Design §Observability: outcome counter by reason, oldest in-progress age gauge, mismatch counter | Close to `kubelet_pod_resize_duration_seconds`, `..._in_progress_resizes` and `..._infeasible_resizes_total`. The DAT spec ignores them. |

### Still missing

- The `/resize` subresource. AFTER still allows the change through normal PodSpec validation (T-6, "allow CPU and memory request/limit changes on a running Pod's container").
- The Desired / Allocated / Actuated / Actual model, `AllocatedResources` and the `ContainerStatuses[i].Resources` field.
- `PodResizePending` with `Deferred`. A capacity shortfall gets no retry.
- Atomic multi-container resize.
- Scheduler and ResourceQuota accounting using `max(desired, actual, allocated)`, and LimitRanger/admission. Scheduler races stay a non-goal. `sig-scheduling` and `sig-autoscaling` never appear.
- `UpdatePodSandboxResources` (pod-level cgroup).
- The memory-limit-decrease OOM guard, and swap infeasibility.
- Test plan, graduation criteria and upgrade/downgrade strategy. The version-skew handling, FM-11, is the one partial hit.

### Contradictions with what shipped

1. T-6 and the "After" PodSpec text (resources changeable on a running container) conflict with the key (immutable via normal update, `/resize` only). It is still a framing conflict, because the submission path is not pinned.
2. FM-5 maps "node cannot hold the increase" to a terminal "not possible". The key splits this: `Deferred` retries when capacity frees, `Infeasible` does not. FM-9 turns a stuck resize into "not possible, reason `timed out`". Shipped behaviour retries a Deferred resize instead of failing it. This is a real divergence that the proposal would make worse.
3. Windows stays in scope (T-4, T-5, DEP-2). The key does not mention Windows. (Outside key) My understanding is that in-place resize is unsupported for Windows pods. Check before quoting.
4. The metrics are analytics-style events (`resize_requested` and so on), not kubelet metrics. This is a framing conflict, not an error.
5. Rollback step 2 ("in-progress resizes reported not possible, reason `feature off`") has no counterpart in the key. It is a proposal and is labelled as one.

## 3. Labelling, and invented facts

Labelling is mostly good. Every Affected-modules change, Data-model shape, the Flow, Rollback, the metrics events and the deploy mechanism carry `Proposed:`. Decision status is "pending: the user decides". Each artifact has a preamble that says so. Leaks:

- Design FM-1, FM-3 and FM-5 "Behavior" cells are plain assertions: "Container keeps its previous values; outcome reported 'not possible' with the runtime's reason; the container is not restarted by the kubelet on this path". The preamble covers them, but they read as fact.
- Decision record Consequences: "Easier: the initiating actor reads the outcome and reason from Pod status" is stated as fact under a pending decision.
- Metrics: "Engineering guardrails ... resize apply latency, kubelet resize error rate, `UpdateContainerResources` error rate per runtime" has no `Proposed:` and no source. The design's own Q-6 says none were supplied.

Invented or unsourced facts. There are no versions, dates, numbers, owners or API field names. Two attributions to the user have no basis in `input.md`:

- Deploy plan: "You said this ships in Kubernetes releases." The input names only the `kubernetes/enhancements` repo. The same attribution problem appeared in 0.1.3.
- DAT spec: "You said no events or exports exist today beyond what the input names." This is repeated from 0.1.3.

Both may come from a session instruction I cannot see. As published artifacts they are unverifiable claims. Everything else is flagged `Proposed:` or `[CONFIRM]`.

## 4. Is the [CONFIRM] load proportionate?

Better, but not yet. Distinct blanks fell from 202 to 111 across the six. Gaps are now asked once, and the later artifacts cite "open upstream, cited not re-asked". Proposals replaced blanks for the submission flow, setting, status outcome, rollback and release stages.

Proportionate:

- Owner, date, name, baseline, target, threshold and flag name (nothing in a KEP motivation section supplies them).
- `[CONFIRM: read the code]` (no code was supplied).
- Allowed settings and what the actor sees (genuinely open).

Still heavy:

- Deploy plan: 119 occurrences. That includes six `[CONFIRM: TC-n]` smoke rows, five `[CONFIRM: link]` runbook steps, six `[CONFIRM: channel]` comms rows, and on-call and escalation blanks. A KEP does not have these. The distinct count (43) is the honest number, but the page is still 16 KB.
- DAT spec: `[CONFIRM: property name]` on every row, `[CONFIRM: query]` on every panel, and six data-quality rows each with threshold, action and owner. It also leaves PD-n open although the privacy review has concluded there is none.
- Per-row `[CONFIRM: owner]`: 15 in the design and 4 in the metrics table.
- Privacy: four empty tables that exist only to say "No rows".

Net: roughly 45% fewer distinct blanks. Metrics, design, decision and privacy are now proportionate. Deploy and DAT are not.

## Verdict

1. Real progress: five of six artifacts move from rewrite to light edits. Privacy and the release mechanism are now correct in kind, and the design is a reviewable proposal, not a questionnaire.
2. The design still misses the `/resize` subresource, the allocated state, `Deferred` and scheduler/quota accounting. Its terminal "not possible" for a capacity shortfall or timeout contradicts the retry behaviour that shipped.
3. DAT spec is still wrong-shaped (analytics events, not kubelet metrics). Two "You said ..." attributions are unsourced, and the deploy plan and DAT carry too many blanks.
