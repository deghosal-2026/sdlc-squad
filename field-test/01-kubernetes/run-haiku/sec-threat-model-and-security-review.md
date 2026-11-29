# Threat model: In-place update of Pod resources

Kit 0.1.3 · Skill sec/threat-model-and-security-review · Schema threat-model@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] · Design: In-place update of Pod resources · Serves: REQ-1, REQ-2, REQ-3, REQ-4, REQ-5

## Scope & assets

Basis: the pasted input (KEP-1287 Problem, Goals, Non-goals) and the pasted design. No code, API schema or CRI definition was supplied or read, so nothing about existing code is verified here.

| Asset | Where it lives | Source |
|---|---|---|
| CPU and memory request and limit of a running container | PodSpec container Resources; kubelet; runtime | Design §Data model & API / contract changes; input Problem |
| Per-container resize setting (new field) | PodSpec | Design §Data model & API / contract changes (Proposed) |
| Room on the node for co-located Pods | Kubelet node resource accounting | Design §Failure modes FM-5; §Security & privacy abuse cases |
| Availability and restart-free operation of the resized workload | Running containers | Input Problem (stateful and batch workloads); design §Security & privacy abuse cases |
| Resize outcome and reason | Pod status | Design §Data model & API / contract changes (Pod status); §Security & privacy |
| Current CPU and memory configuration of a container | CRI runtime, returned by the new query | Design §Data model & API / contract changes (CRI query); input Problem gap 2 |
| Container ID, reason and both value sets in kubelet logs; runtime and reason labels in metrics | Kubelet logs; metric sinks | Design §Observability; FM-1, FM-2, FM-4 detections; sink [CONFIRM: sink] |

Personal data: none named in the input or the design (design §Security & privacy). The privacy review is `sec/privacy-review` and is not part of this run.

## Trust boundaries

| Boundary | From → To | Entry point | Authentication |
|---|---|---|---|
| B1 Resize request | Actor (user, VPA, StatefulSet, JobController) → API server | Pod update of container CPU and memory request and limit (PodSpec validation) | Not stated beyond "the same authorization as editing a Pod today" (design §Security & privacy). [CONFIRM: auth mechanism] |
| B2 Desired state and status | API server ↔ kubelet | Pod object: kubelet reads desired resources; kubelet writes resize outcome to Pod status | [CONFIRM: auth mechanism] |
| B3 Runtime call | Kubelet → container runtime | CRI `UpdateContainerResources`; new CRI query of current CPU and memory limits | [CONFIRM: auth mechanism] |
| B4 Outcome read | Pod status → actor | Pod status resize outcome and reason | [CONFIRM: authorization model] (who may read Pod status is not stated) |
| B5 Telemetry | Kubelet → log and metric sinks | Kubelet log lines (FM-1, FM-2, FM-4); metrics labelled by outcome, reason and runtime | [CONFIRM: sink] |

Unauthenticated surfaces: none stated. The design proposes none and the input names none. That is not confirmed: [CONFIRM: auth mechanism].

## STRIDE coverage

| Boundary | Spoofing | Tampering | Repudiation | Information disclosure | Denial of service | Elevation of privilege |
|---|---|---|---|---|---|---|
| B1 Resize request | [CONFIRM: not reviewed] | TM-3 | TM-4 | [CONFIRM: not reviewed] | TM-1, TM-2 | [CONFIRM: not reviewed] |
| B2 Desired state and status | TM-6 | TM-5 | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] |
| B3 Runtime call | [CONFIRM: not reviewed] | TM-9 | [CONFIRM: not reviewed] | TM-7 | TM-8 | [CONFIRM: not reviewed] |
| B4 Outcome read | [CONFIRM: not reviewed] | n/a: the actor reads Pod status; writes to it cross B2 (TM-6) | [CONFIRM: not reviewed] | TM-10 | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] |
| B5 Telemetry | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] | TM-11 | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] |

## Threats

| ID | Boundary | Category | Threat | Mitigation | Maps to | Detection |
|---|---|---|---|---|---|---|
| TM-1 | B1 Resize request | Denial of service | An actor who may edit a Pod raises CPU or memory on a running container until the node cannot hold its co-located Pods (asset: room on the node). | Proposed in the design (Flow step 4): the kubelet checks node room, refuses with a reason and does not evict. Refusal is the only control. No per-principal or per-resize cap is stated: [CONFIRM: constraints]. | FM-5; verified by T-10 | FM-5 outcome counter, reason `insufficient node resources` |
| TM-2 | B1 Resize request | Denial of service | An authorized editor lowers CPU or memory limits on a running container to throttle or kill that workload, with no restart (asset: workload availability). | None in the design beyond the existing Pod-edit authorization, whose model is [CONFIRM: authorization model]. | proposal | [CONFIRM: detection]. The outcome counter does not carry the requesting actor. |
| TM-3 | B1 Resize request | Tampering | A change to a field other than CPU or memory request and limit, an extended resource, a non-restartable InitContainer or the QoS class is accepted through the resize path (asset: PodSpec Resources, QoS class). | PodSpec validation refuses every other change with a stated reason (T-6). Whether refusal is the expected behavior is open (Q-2, upstream). | T-6, FM-6, FM-7 | Refused-request counter by reason at the API layer (FM-6, FM-7) |
| TM-4 | B1 Resize request | Repudiation | An in-place resize leaves no Pod event (FM-8 fires only on restart) and no requesting actor on the outcome counter or Pod status, so a changed limit cannot be attributed (asset: resize record). | None in the design. | proposal | [CONFIRM: sink]: whether the API audit log records the spec change is not stated. |
| TM-5 | B2 Desired state and status | Tampering | A later change from another actor overrides an in-progress resize; the first actor's request is superseded (asset: resize outcome and desired values). | Earlier request reported "superseded"; latest desired values win (FM-10, Proposed). Whether latest-wins is correct is open (Q-4, upstream). | FM-10, T-11 | Superseded-resize counter (FM-10) |
| TM-6 | B2 Desired state and status | Spoofing | A party other than the kubelet on the Pod's node writes "applied", "in progress" or "not possible" to Pod status, and an actor acts on a false status (asset: resize outcome in Pod status). | None in the design. The design does not say who may write the outcome field. The kubelet re-read before "applied" (Flow step 6) does not stop a writer that is not the kubelet. | proposal | [CONFIRM: detection] |
| TM-7 | B3 Runtime call | Information disclosure | The new CRI query returns the current CPU and memory configuration for any container ID a caller presents (asset: container CPU and memory configuration). | None in the design. Caller scope of the query is not stated. | proposal | [CONFIRM: detection] |
| TM-8 | B3 Runtime call | Denial of service | A runtime call that never returns keeps a resize "in progress" and the actor waiting. Whether it blocks other containers' resizes is not stated (asset: availability of the resize flow). | FM-9: an in-progress resize past the tolerance is reported "not possible" with reason `timed out`. The tolerance and any call deadline are [CONFIRM: tolerance]. | FM-9 | Gauge of the age of the oldest in-progress resize (FM-9); alert threshold [CONFIRM: threshold] |
| TM-9 | B3 Runtime call | Tampering | A runtime that answers the CRI query with values other than those it applied passes the kubelet read-back (Flow step 6), so "applied" is false (asset: applied values and outcome). | None in the design: the read-back uses the same runtime's query. | proposal | FM-4 mismatch counter; it catches only mismatches the runtime does not hide. |
| TM-10 | B4 Outcome read | Information disclosure | Pod status reason text carries runtime internals (for example hostnames or paths) to every reader of Pod status, because FM-1 reports "the runtime's reason" (asset: runtime internals). | Proposed in the design (§Security & privacy): reason strings come from a fixed list. This conflicts with FM-1 as written (see Proposals). | proposal | [CONFIRM: detection]. Who may read Pod status: [CONFIRM: authorization model]. |
| TM-11 | B5 Telemetry | Information disclosure | Kubelet log lines carry container IDs, reasons and both value sets (FM-4), and metrics carry runtime and reason labels; both are kept in sinks with unstated retention (asset: container configuration in logs). | None in the design. Proposed: keep the value sets out of logs unless sink and retention are confirmed. | proposal | [CONFIRM: sink]; [CONFIRM: retention] |

## Proposals for the design

| For threat | Gap | Outcome needed | Owner |
|---|---|---|---|
| TM-1 | The node-room check (Flow step 4) and the FM-5 refusal are not named in any T-n Definition of Done. T-8 does not state them; T-10 verifies FM-5. | Proposed: name the node-room check in T-8's DoD; keep FM-5 in T-10. | [CONFIRM: owner] |
| TM-2 | No control beyond Pod-edit authorization; no cap on the size of one resize. | Proposed: an audit record of every lowering of a limit, and a cap on one resize's size. Cap values: [CONFIRM: constraints]. | [CONFIRM: owner] |
| TM-4 | No actor is attributed to a resize. | Proposed: record the requesting principal on every resize outcome or Pod event. | [CONFIRM: owner] |
| TM-6 | The design does not say who may write the resize outcome in Pod status. | Proposed: only the kubelet on the Pod's node writes the outcome field. | [CONFIRM: owner] |
| TM-7 | The CRI query has no caller scope in the design. | Proposed: the query answers only for the calling kubelet's own containers. CRI socket reachability: [CONFIRM: auth mechanism]. | [CONFIRM: owner] |
| TM-8 | FM-9 is not in T-10's list of failure paths, and no call deadline is stated. | Proposed: add FM-9 to T-10's verification; set a call deadline with the tolerance [CONFIRM: tolerance]. | [CONFIRM: owner] |
| TM-9 | The read-back (Flow step 6) relies on the same runtime's query. | Proposed: a check of applied values that does not rely only on the runtime's own answer. Mechanism for the design owner to decide. | [CONFIRM: owner] |
| TM-10 | FM-1 reports the runtime's own reason, while §Security & privacy says reason strings must not echo runtime internals. Both cannot hold as written. | One rule, decided by the design owner. Proposed: a fixed reason list, with runtime text kept out of Pod status. | [CONFIRM: owner] |
| TM-11 | Retention and sinks for the value sets are not stated. | Proposed: keep the value sets out of kubelet logs unless sink and retention are confirmed. | [CONFIRM: owner] |

## Residual risk

| ID | Residual risk after mitigation | Accepted by | Date |
|---|---|---|---|
| TM-1 | Partly open: refusal depends on a node-room check that no T-n names in its DoD; no per-principal cap. | [CONFIRM: name] | [CONFIRM: date] |
| TM-2 | Open: no control beyond Pod-edit authorization. | [CONFIRM: name] | [CONFIRM: date] |
| TM-3 | Partly open: whether refusal is the expected behavior is Q-2 (upstream). | [CONFIRM: name] | [CONFIRM: date] |
| TM-4 | Open: no attribution of a resize to an actor. | [CONFIRM: name] | [CONFIRM: date] |
| TM-5 | Partly open: the override is reported; whether latest-wins is correct is Q-4 (upstream). | [CONFIRM: name] | [CONFIRM: date] |
| TM-6 | Open: the writer of the outcome field is not stated. | [CONFIRM: name] | [CONFIRM: date] |
| TM-7 | Open: the caller scope of the CRI query is not stated. | [CONFIRM: name] | [CONFIRM: date] |
| TM-8 | Partly open: outcome is reported only after the tolerance, which was not supplied. | [CONFIRM: name] | [CONFIRM: date] |
| TM-9 | Open: a runtime that misreports the query passes the read-back. | [CONFIRM: name] | [CONFIRM: date] |
| TM-10 | Open: FM-1 conflicts with the fixed reason list. | [CONFIRM: name] | [CONFIRM: date] |
| TM-11 | Open: retention and sinks are unknown. | [CONFIRM: name] | [CONFIRM: date] |

## Open questions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Who may change a running Pod's resources, and who may read Pod status? The design says only "the same authorization as editing a Pod today" (§Security & privacy). | — | — |
| Q-2 | What proves the caller on the API path, and on the CRI socket? | — | — |
| Q-3 | Which log, metric and audit sinks receive kubelet log lines, metric labels and Pod spec changes, and what is their retention? | — | — |
| Q-4 | Does PRD REQ-6 (non-functional, supplied empty) carry any security or privacy requirement? | — | — |
| Q-5 | Is the container runtime trusted by the kubelet, and can anything other than the kubelet reach the CRI socket? | — | — |
| Q-6 | Which per-resize size constraints and alert thresholds apply to raising or lowering a limit (design §Security & privacy: [CONFIRM: constraints])? | — | — |
| Q-7 | Who signs the security review, and does a written, dated sign-off exist? | — | — |

Owners and needed-by dates: [CONFIRM]. Design Q-1, Q-2, Q-4 and Q-5 remain open upstream and are cited, not re-asked here. Design Q-5 (the code) is still open: the boundary and threat rows that depend on code are unverified.

## Sign-off

| Reviewer | Signs for | State | Date |
|---|---|---|---|
| [CONFIRM: name] | Threat model & security review | not signed | [CONFIRM: date] |

Recommendation: not ready to sign. TM-2, TM-4, TM-6, TM-7, TM-9, TM-10 and TM-11 have no mapped T-n or FM-n. TM-1, TM-3, TM-5 and TM-8 map to existing rows but depend on upstream gaps (Q-2, Q-4, the tolerance, and the node-room check named in no DoD). Legal and regulatory compliance: not assessed by this review — [CONFIRM: legal].

## Handoff

To: sde/technical-design-and-breakdown for the proposals, and tpm/release-readiness-check for the sign-off state · Carries: TM-1, TM-2, TM-3, TM-4, TM-5, TM-6, TM-7, TM-8, TM-9, TM-10, TM-11 · Open: [CONFIRM: authorization model]; [CONFIRM: auth mechanism]; [CONFIRM: sink]; [CONFIRM: retention]; [CONFIRM: constraints]; [CONFIRM: tolerance]; [CONFIRM: threshold]; [CONFIRM: detection]; [CONFIRM: not reviewed]; [CONFIRM: owner]; [CONFIRM: name]; [CONFIRM: date]; [CONFIRM: legal]

## Import target
Confluence — the threat model page, a child of the design / RFC page.
Also: link this page from the design's §Security & privacy.
