# Threat model: In-place update of Pod resources

Kit 0.1.3 · Skill sec/threat-model-and-security-review · Schema threat-model@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] · Design: In-place update of Pod resources · Serves: REQ-1, REQ-2, REQ-3, REQ-4, REQ-5

## Scope & assets
| Asset | Where it lives | Source |
|---|---|---|
| Availability of running stateful and batch workloads (CPU and memory allocated to a running container) | Running containers; Kubelet container-resource handling, path [CONFIRM: read the code] | Input Problem ("stateful or batch workloads"); design §Security & privacy abuse case "lowering resources to throttle or kill a workload" |
| Node capacity shared with other Pods | The node the kubelet manages | Design §Security & privacy abuse case "raising resources to starve other Pods on the node"; FM-5 |
| Container CPU and memory request and limit values | PodSpec container `Resources`; CRI `UpdateContainerResources` and the new query; path [CONFIRM: read the code] | Design §Data model & API / contract changes |
| Per-container resize setting | New PodSpec field; path [CONFIRM: read the code] | Design §Data model, REQ-2 |
| Resize outcome and reason text | Pod status; path [CONFIRM: read the code] | Design §Security & privacy ("resize outcome text in Pod status") |
| The right to change a running Pod's resources | Authorization model [CONFIRM: authorization model] | Design §Security & privacy ("Who can reach it") |
| The CRI calls `UpdateContainerResources` and the new CPU/memory query | Container runtimes, including Windows and other non-Linux runtimes (DEP-2) | Design §Affected modules |

## Trust boundaries
| Boundary | From → To | Entry point | Authentication |
|---|---|---|---|
| Requester to Pod API | User or actor (VPA, StatefulSet, JobController) → API layer that validates a PodSpec change | A change to a CPU or memory request or limit on a running container (design Flow step 1; T-6 validation) | [CONFIRM: auth mechanism]. The design states only "Proposed: the same authorization as editing a Pod today; the actual model is [CONFIRM: authorization model]" |
| API to kubelet (desired state) | API layer → kubelet | The kubelet sees the desired change (design Flow step 3) | [CONFIRM: auth mechanism] |
| Kubelet to container runtime (CRI) | Kubelet → runtime | `UpdateContainerResources` and the new CPU/memory query (design Flow steps 3, 5, 6; T-2, T-3, T-4) | [CONFIRM: auth mechanism] |
| Kubelet to Pod status to reading actor | Kubelet → Pod status → the initiating actor | Resize outcome and reason read from Pod status (T-9; EC-1) | [CONFIRM: auth mechanism] |
| Resized container to co-located Pods | Resized container → other Pods on the same node | The kubelet applying an increased resource value (design Flow step 5) | [CONFIRM: auth mechanism]. This boundary is shared capacity, not a caller identity; the design relies on its node-room check (Flow step 4, FM-5) |

Unauthenticated surface: the design says it "proposes no unauthenticated surface, and the input names none". Neither source states what authenticates the caller on any boundary above, so this review does not treat the surface as closed (see Q-1).

## STRIDE coverage
| Boundary | Spoofing | Tampering | Repudiation | Information disclosure | Denial of service | Elevation of privilege |
|---|---|---|---|---|---|---|
| Requester to Pod API | TM-1 | TM-2, TM-3 | TM-4 | [CONFIRM: not reviewed] | TM-5 | TM-6 |
| API to kubelet (desired state) | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] |
| Kubelet to container runtime (CRI) | TM-7 | TM-8 | [CONFIRM: not reviewed] | TM-9 | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] |
| Kubelet to Pod status to reading actor | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] | TM-10 | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] |
| Resized container to co-located Pods | n/a: no caller identity crosses this boundary | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] | TM-11, TM-12 | [CONFIRM: not reviewed] |

## Threats
| ID | Boundary | Category | Threat | Mitigation | Maps to | Detection |
|---|---|---|---|---|---|---|
| TM-1 | Requester to Pod API | Spoofing | A caller who is not entitled to change a running Pod's resources, or who acts as another actor (VPA, StatefulSet, JobController), submits a CPU or memory change on a running container | Design: "Proposed: the same authorization as editing a Pod today"; the model is [CONFIRM: authorization model]. No task states it | proposal | [CONFIRM: detection]. The T-12 counters are labelled by outcome and reason, not by requester |
| TM-2 | Requester to Pod API | Tampering | An entitled caller lowers a running container's CPU or memory to throttle or kill the workload (design abuse case); a resize request can also be sized without limit | None stated. Limits on how large a single resize may be: [CONFIRM: constraints] | proposal | [CONFIRM: detection]. The T-12 counters do not label direction of change or requester |
| TM-3 | Requester to Pod API | Tampering | A change that the PRD excludes (QoS class change, extended resource or other resource type, non-restartable InitContainer) is submitted through the resize path and not refused | Proposed validation allows CPU/memory only and refuses every other change with a stated reason | T-6, T-10 | FM-6, FM-7 (refused-request counter by reason). Whether refusal is the expected behavior is open (design Q-2) |
| TM-4 | Requester to Pod API | Repudiation | A resize that changes a running workload's resources cannot be attributed to a requester, because the design's metrics and log lines (container ID, reason, both value sets) carry no requester | None stated. Whether API changes are audit-logged: [CONFIRM: audit logging] | proposal | [CONFIRM: detection] |
| TM-5 | Requester to Pod API | Denial of service | Repeated or rapid resize requests on one container keep it in "in progress" and drive repeated runtime calls | Later request wins and the earlier is reported superseded (Proposed, FM-10; design Q-4 open); stale resizes reported "not possible" (FM-9). A request-rate bound is not supplied: [CONFIRM: limit] | T-11, FM-10 | FM-9 (oldest in-progress gauge), FM-10 (superseded counter) |
| TM-6 | Requester to Pod API | Elevation of privilege | Resource values were immutable on a running Pod ("the PodSpec's container `Resources` is immutable"); after the change, any caller who can edit a Pod may change them, and the named actors (VPA, StatefulSet, JobController) may hold more permission than the resize needs. Whether this widens who can change resources is not supplied | None stated. T-1 gates the resize path with a feature flag; that is a rollout control, not an authorization control | proposal | [CONFIRM: detection] |
| TM-7 | Kubelet to container runtime (CRI) | Spoofing | A process other than the kubelet calls `UpdateContainerResources` on a runtime and changes a container's limits. What proves the caller to the runtime is not stated for any runtime in scope, Linux or non-Linux | None stated. The expected runtime behavior is to be written (T-13) but the design does not say it covers caller proof | proposal | [CONFIRM: detection] |
| TM-8 | Kubelet to container runtime (CRI) | Tampering | The limits in effect on a container differ from the desired values, because a runtime applies other values or limits change outside the kubelet's flow | Kubelet re-reads limits after an update and compares them (T-3); reconciles in-progress resizes at kubelet start (T-11) | T-3, T-11 | FM-4 (mismatch counter by runtime), FM-2 (start-up reconciliation counter) |
| TM-9 | Kubelet to container runtime (CRI) | Information disclosure | The new CRI query returns a container's current CPU and memory configuration to any caller of the runtime; who may call it is not stated. Whether it also returns requests is open (design Q-3) | None stated | proposal | [CONFIRM: detection] |
| TM-10 | Kubelet to Pod status to reading actor | Information disclosure | Pod status reason text carries runtime internals such as hostnames or paths. The design's §Security & privacy proposes reason strings "from a fixed list", but FM-1 reports "the runtime's reason" in the outcome, and FM-4 log lines carry both value sets | Proposed: fixed list of reason strings (design §Security & privacy). No task states it, and FM-1 conflicts with it | proposal | [CONFIRM: detection] |
| TM-11 | Resized container to co-located Pods | Denial of service | An increased resource value on one container starves other Pods on the node (design abuse case) | The kubelet checks the node's room and reports "not possible" if the node cannot hold the increase; no eviction of other Pods (Flow step 4, FM-5) | T-10, FM-5 | FM-5 (outcome counter, reason `insufficient node resources`) |
| TM-12 | Resized container to co-located Pods | Denial of service | Resizes on different Pods at the same time each pass the node-room check and together exceed node capacity. The design states "Scheduler races are a PRD non-goal and are not resolved here" | None stated | proposal | [CONFIRM: detection] |

## Proposals for the design
| For threat | Gap | Outcome needed | Owner |
|---|---|---|---|
| TM-1, TM-6 | Who may change a running Pod's resources is "the same authorization as editing a Pod today", unconfirmed. No task carries it, and no detection names a requester | A written statement of who may change a running container's CPU and memory, including what VPA, StatefulSet and JobController are permitted, and whether this widens who can change resources compared with today; a way to see a change made by an unentitled caller | [CONFIRM: owner] |
| TM-2 | No bound on a single resize or on lowering resources | A user-supplied bound, or a recorded decision that there is none | [CONFIRM: owner] |
| TM-4 | No record ties a resize to its requester | Each resize attributable to a requester after the fact | [CONFIRM: owner] |
| TM-5 | No bound on how often one container may be resized | A user-supplied bound on resize requests per container, or a recorded decision that there is none | [CONFIRM: owner] |
| TM-7, TM-9 | What proves the caller of `UpdateContainerResources` and of the new query to a runtime is not stated | The expected runtime behavior states who may call each, and how a runtime tells the kubelet from another caller | [CONFIRM: owner] |
| TM-10 | The fixed-list reason strings (§Security & privacy) conflict with FM-1 ("the runtime's reason") and are carried by no task | No runtime internals reach Pod status or the kubelet log lines; the conflict between FM-1 and §Security & privacy is resolved by the design owner | [CONFIRM: owner] |
| TM-12 | Concurrent resizes on different Pods are not checked against each other; scheduler races are a PRD non-goal | A recorded decision to accept this as out of scope, or a check that covers it | [CONFIRM: owner] |

## Residual risk
| ID | Residual risk after mitigation | Accepted by | Date |
|---|---|---|---|
| TM-1 | Open: no mitigation is mapped | [CONFIRM: name] | [CONFIRM: date] |
| TM-2 | Open: no mitigation is mapped | [CONFIRM: name] | [CONFIRM: date] |
| TM-3 | Partly open: the refusal rows depend on design Q-2 being answered as "refuse"; until then the behavior is undefined | [CONFIRM: name] | [CONFIRM: date] |
| TM-4 | Open: no mitigation is mapped | [CONFIRM: name] | [CONFIRM: date] |
| TM-5 | Partly open: one resize per container is in progress at a time (FM-10), but request volume is not bounded | [CONFIRM: name] | [CONFIRM: date] |
| TM-6 | Open: no mitigation is mapped | [CONFIRM: name] | [CONFIRM: date] |
| TM-7 | Open: no mitigation is mapped | [CONFIRM: name] | [CONFIRM: date] |
| TM-8 | Partly open: limits are re-read after an update and at kubelet start; a change after "applied" and between those points is not covered by any listed task | [CONFIRM: name] | [CONFIRM: date] |
| TM-9 | Open: no mitigation is mapped | [CONFIRM: name] | [CONFIRM: date] |
| TM-10 | Open: no task carries the fixed list, and FM-1 conflicts with it | [CONFIRM: name] | [CONFIRM: date] |
| TM-11 | Partly open: the room check is a point-in-time check (see TM-12) | [CONFIRM: name] | [CONFIRM: date] |
| TM-12 | Open: no mitigation is mapped | [CONFIRM: name] | [CONFIRM: date] |

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | What authenticates the caller on each of the five boundaries? The input and design state none (the design says only "same authorization as editing a Pod today", [CONFIRM: authorization model]); until supplied every Authentication cell stays [CONFIRM: auth mechanism] | — | — |
| Q-2 | What proves the caller of `UpdateContainerResources` and the new query to each runtime in scope, Linux and non-Linux? | — | — |
| Q-3 | Where are the kubelet log lines and Pod events (design FM-1, FM-4, FM-8) written, who can read them, and for how long? [CONFIRM: sink], [CONFIRM: retention]. Are API changes to Pods audit-logged ([CONFIRM: audit logging])? | — | — |
| Q-4 | Who signs this security review, and does a written, dated sign-off exist? | — | — |
| Q-5 | Please paste the PodSpec validation, kubelet resize code and CRI definition so the threats can cite code, not only the design (design Q-5 already asks for the same paste). Remove customer data, credentials, secrets, tokens and internal hostnames first | — | — |
| Q-6 | Which guardrail `M-n` covers exposure or abuse of resize? None was supplied: [CONFIRM: M-n]. PRD REQ-6 (non-functional) was supplied empty | — | — |
| Q-7 | FM-1 reports "the runtime's reason" while §Security & privacy says reason strings come from a fixed list. Which holds? (for the design owner, see TM-10) | — | — |
| Q-8 | Any user-reported signal about abuse or trust (survey open ends, redacted)? None was supplied | — | — |

Owners and needed-by dates: [CONFIRM]

## Sign-off
| Reviewer | Signs for | State | Date |
|---|---|---|---|
| [CONFIRM: name] | Design: In-place update of Pod resources | not signed | [CONFIRM: date] |

Recommendation: not ready to sign. Open: TM-1, TM-2, TM-4, TM-6, TM-7, TM-9, TM-10 and TM-12 have no mapped mitigation; TM-3, TM-5, TM-8 and TM-11 are partly open; the "API to kubelet" row of STRIDE coverage is not reviewed for lack of input. The largest gap is that no authentication or authorization mechanism is stated for any boundary (Q-1, Q-2). Legal and regulatory compliance: not assessed by this review — [CONFIRM: legal].

## Handoff
To: sde/technical-design-and-breakdown for the proposals, tpm/release-readiness-check for the sign-off · Carries: TM-1, TM-2, TM-3, TM-4, TM-5, TM-6, TM-7, TM-8, TM-9, TM-10, TM-11, TM-12 · Open: [CONFIRM: auth mechanism]; [CONFIRM: authorization model]; [CONFIRM: name]; [CONFIRM: date]; [CONFIRM: owner]; [CONFIRM: detection]; [CONFIRM: constraints]; [CONFIRM: limit]; [CONFIRM: audit logging]; [CONFIRM: sink]; [CONFIRM: retention]; [CONFIRM: M-n]; [CONFIRM: read the code]; [CONFIRM: not reviewed]; [CONFIRM: legal]; [CONFIRM]

## Import target
Confluence — the threat model page, a child of the design / RFC page.
Also: link this page from the design's §Security & privacy.
