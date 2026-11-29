# Threat model: In-place update of Pod resources

Kit 0.1.3 · Skill sec/threat-model-and-security-review · Schema threat-model@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] · Design: In-place update of Pod resources · Serves: REQ-1, REQ-2, REQ-3, REQ-4, REQ-5

## Scope & assets
| Asset | Where it lives | Source |
|---|---|---|
| CPU and memory request/limit of a running container (the action: changing them without a restart) | PodSpec container `Resources` (path: [CONFIRM: read the code]) | Design §Affected modules; input "Problem" |
| The per-container "may be resized without a restart" setting | PodSpec container field (path: [CONFIRM: read the code]) | Design §Affected modules (REQ-2) |
| Availability of the running workload, stateful or batch, and of co-located Pods on the node | Container and node (node details: [CONFIRM: read the code]) | Input "Problem"; design §Security & privacy abuse case |
| The values the new CRI query returns for a container's current CPU/memory limits | Kubelet to container runtime exchange | Design §Data model (REQ-4) |
| The outcome signal given to the initiating actor when a resize is not possible | Pod status or events: [CONFIRM: read the code] | Design Flow step 5, T-7 |

Credentials, tokens and personal data: none seen in the input or the design. The design says "Personal data: none seen in the input"; this review did not verify it. Personal-data handling is `sec/privacy-review`, not this skill.

## Trust boundaries
| Boundary | From → To | Entry point | Authentication |
|---|---|---|---|
| Pod spec change | Users, VPA, StatefulSet, JobController → PodSpec container `Resources` and the per-container resize setting of a running Pod | [CONFIRM: submission path] (design Flow step 1) | Not supplied: [CONFIRM: auth mechanism]. The design asks who may submit: [CONFIRM: authorization] |
| Kubelet–runtime CRI | Kubelet → container runtime (Linux, Windows, other runtimes in scope: [CONFIRM: runtimes]) | `UpdateContainerResources`; the new CRI query for current CPU/memory limits | Not supplied: [CONFIRM: auth mechanism] |
| Outcome signal | Kubelet → initiating actor (user, VPA, StatefulSet, JobController) | Pod status or events: [CONFIRM: read the code] (T-7) | Not supplied: [CONFIRM: auth mechanism] |

## STRIDE coverage
| Boundary | Spoofing | Tampering | Repudiation | Information disclosure | Denial of service | Elevation of privilege |
|---|---|---|---|---|---|---|
| Pod spec change | TM-1 | TM-3, TM-6 | TM-4 | [CONFIRM: not reviewed] | TM-5 | TM-2 |
| Kubelet–runtime CRI | TM-7 | TM-8 | [CONFIRM: not reviewed] | TM-9 | TM-10, TM-11 | [CONFIRM: not reviewed] |
| Outcome signal | [CONFIRM: not reviewed] | TM-12 | [CONFIRM: not reviewed] | TM-13 | [CONFIRM: not reviewed] | [CONFIRM: not reviewed] |

## Threats
| ID | Boundary | Category | Threat | Mitigation | Maps to | Detection |
|---|---|---|---|---|---|---|
| TM-1 | Pod spec change | Spoofing | A caller not proven to be a permitted actor submits a CPU or memory change to a running Pod's container through [CONFIRM: submission path]; asset: the container's resource values | [CONFIRM: auth mechanism]; the design states none | proposal | [CONFIRM: detection]; no FM-n records who submitted |
| TM-2 | Pod spec change | Elevation of privilege | An actor allowed to edit a Pod raises a running container's CPU or memory beyond what the node or its owner allows; the design leaves what stops this open | [CONFIRM: limit or mechanism] | proposal | [CONFIRM: detection] |
| TM-3 | Pod spec change | Tampering | A change outside CPU and memory (QoS class, non-restartable InitContainer resources, extended resources, a manager policy other than `None`) is submitted against a running Pod | Validation rejects anything outside CPU and memory (T-4); the listed non-goal changes get the handling in T-9, behavior [CONFIRM: behavior] | T-4, T-9 | FM-6 (its detection cell is [CONFIRM: metric, log or event]) |
| TM-4 | Pod spec change | Repudiation | No record ties a resize to the actor who submitted it; T-8 records resize outcomes, not the submitter | None in the design; where submissions are logged: [CONFIRM: sink] | proposal | [CONFIRM: detection] |
| TM-5 | Pod spec change | Denial of service | Raising the resources of running containers uses node capacity and starves co-located Pods; eviction of lower-priority Pods and scheduler races are PRD non-goals (FM-7 is out of scope) | [CONFIRM: limit] | proposal | FM-7 is not assessed in the design: [CONFIRM: detection] |
| TM-6 | Pod spec change | Tampering | An actor not permitted to do so changes the per-container resize setting, altering which containers may be resized without a restart (REQ-2) | [CONFIRM: authorization] | proposal | FM-5 sees only a resize against a container whose setting does not allow it; its detection cell is [CONFIRM: metric, log or event] |
| TM-7 | Kubelet–runtime CRI | Spoofing | A caller other than the kubelet reaches `UpdateContainerResources` or the new CRI query on the runtime | [CONFIRM: auth mechanism] | proposal | [CONFIRM: detection] |
| TM-8 | Kubelet–runtime CRI | Tampering | The runtime applies values other than the requested ones, or does not apply them, while the kubelet treats the update as applied (the input says the call "may not work" for Windows or non-Linux runtimes) | None prevents it in the design | proposal | FM-2, FM-3 (T-8 adds the detection tasks) |
| TM-9 | Kubelet–runtime CRI | Information disclosure | The new CRI query returns a container's CPU and memory configuration to any caller that reaches it; no personal data seen in the input; handling of any data is `sec/privacy-review` | [CONFIRM: authorization] | proposal | [CONFIRM: detection] |
| TM-10 | Kubelet–runtime CRI | Denial of service | The kubelet/runtime exchange stalls or retries without bound when the runtime does not implement the query or returns stale values | Retry and stale-state tolerance: [CONFIRM: tolerance] | proposal | FM-3 |
| TM-11 | Kubelet–runtime CRI | Denial of service | A container restarts during an in-place resize although REQ-1 says it does not by itself restart, interrupting a stateful or batch workload | Resize applied without by itself restarting the container (T-6); cases where a restart is still allowed: [CONFIRM: restart cases] | T-6 | FM-4 |
| TM-12 | Outcome signal | Tampering | A forged or altered "resize not possible" or "applied" signal leads the initiating actor (VPA, StatefulSet, JobController, user) to decide wrongly; T-7 defines the signal, not its integrity | [CONFIRM: authorization] | proposal | [CONFIRM: detection] |
| TM-13 | Outcome signal | Information disclosure | The signal in Pod status or events shows resource values and failure reasons to whoever can read them; readers: [CONFIRM: outcome visibility] | [CONFIRM: authorization] | proposal | [CONFIRM: detection] |

## Proposals for the design
| For threat | Gap | Outcome needed | Owner |
|---|---|---|---|
| TM-1 | No task or failure mode states what proves the caller of a resize | A stated mechanism that identifies the caller of a resize, with a design task if the owner agrees | [CONFIRM: owner] |
| TM-2 | Nothing states what bounds a resize above what the node or its owner allows | A stated bound or mechanism, with its value from the user | [CONFIRM: owner] |
| TM-4 | No task records the submitter of a resize | A record of who requested each resize, and where it is kept | [CONFIRM: owner] |
| TM-5 | No task limits node-capacity use by resized containers; eviction and scheduler races are non-goals | A stated position on node exhaustion, with any limit supplied by the user | [CONFIRM: owner] |
| TM-6 | No task states who may change the per-container setting | A stated rule for who may change it | [CONFIRM: owner] |
| TM-7 | No task states what proves the caller of the CRI call or query | A stated mechanism for who may call them | [CONFIRM: owner] |
| TM-8 | Only detection (FM-2, FM-3) exists; nothing prevents divergence between kubelet state and runtime state | A prevention or a stated acceptance of the divergence | [CONFIRM: owner] |
| TM-9 | No task states who may call the new query | A stated rule for who may read the current limits | [CONFIRM: owner] |
| TM-10 | Retry and stale-state tolerances are not supplied | Stated tolerances, with values from the user | [CONFIRM: owner] |
| TM-12 | T-7 defines what the actor is told, not that it is trustworthy | A stated source and integrity of the signal | [CONFIRM: owner] |
| TM-13 | Who may read the signal is not supplied | A stated reader set for the signal | [CONFIRM: owner] |

## Residual risk
| ID | Residual risk after mitigation | Accepted by | Date |
|---|---|---|---|
| TM-1 | Open: no mitigation mapped | [CONFIRM: name] | [CONFIRM: date] |
| TM-2 | Open: no mitigation mapped | [CONFIRM: name] | [CONFIRM: date] |
| TM-3 | Partly open: T-9 behavior is [CONFIRM: behavior] and FM-6 detection is unnamed | [CONFIRM: name] | [CONFIRM: date] |
| TM-4 | Open: no mitigation mapped | [CONFIRM: name] | [CONFIRM: date] |
| TM-5 | Open: no mitigation mapped; PRD non-goals leave the gap | [CONFIRM: name] | [CONFIRM: date] |
| TM-6 | Open: no mitigation mapped | [CONFIRM: name] | [CONFIRM: date] |
| TM-7 | Open: no mitigation mapped | [CONFIRM: name] | [CONFIRM: date] |
| TM-8 | Open: detection only | [CONFIRM: name] | [CONFIRM: date] |
| TM-9 | Open: no mitigation mapped | [CONFIRM: name] | [CONFIRM: date] |
| TM-10 | Open: tolerance not supplied; detection only | [CONFIRM: name] | [CONFIRM: date] |
| TM-11 | Partly open: restarts remain possible in the cases PRD leaves as [CONFIRM: restart cases] | [CONFIRM: name] | [CONFIRM: date] |
| TM-12 | Open: no mitigation mapped | [CONFIRM: name] | [CONFIRM: date] |
| TM-13 | Open: no mitigation mapped | [CONFIRM: name] | [CONFIRM: date] |

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | The pasted KEP text is public, but please confirm that the design, code and configs you paste next carry no customer data, credentials, secrets, tokens or internal hostnames, and remove any (`docs/EXPORTS.md` §Redaction). | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | What proves the caller on each entry point (the resize submission, the per-container setting, the CRI call and query, the outcome signal), and who may use each? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | What bounds a resize above what the node or its owner allows, and what limit applies? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | Where are resize requests and outcomes logged, who can read Pod status or events, and for how long are they kept? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | Who signs the security review, and does a written, dated sign-off exist? | [CONFIRM: name] | [CONFIRM: date] |

## Sign-off
| Reviewer | Signs for | State | Date |
|---|---|---|---|
| [CONFIRM: name] | Threat model for the in-place Pod resource update design | not signed | [CONFIRM: date] |

Recommendation: not ready to sign. All thirteen threats stay open or partly open: TM-1, TM-2, TM-4 to TM-10, TM-12 and TM-13 have no mapped mitigation, and TM-3 and TM-11 depend on behavior the design leaves as [CONFIRM]. The authentication mechanism for every boundary is not supplied, and no code was read. Legal and regulatory compliance: not assessed by this review — [CONFIRM: legal].

## Handoff
To: sde/technical-design-and-breakdown for the proposals, then tpm/release-readiness-check for the sign-off state · Carries: TM-1, TM-2, TM-3, TM-4, TM-5, TM-6, TM-7, TM-8, TM-9, TM-10, TM-11, TM-12, TM-13 · Open: [CONFIRM: auth mechanism]; [CONFIRM: authorization]; [CONFIRM: limit or mechanism]; [CONFIRM: limit]; [CONFIRM: submission path]; [CONFIRM: read the code]; [CONFIRM: behavior]; [CONFIRM: restart cases]; [CONFIRM: tolerance]; [CONFIRM: detection]; [CONFIRM: metric, log or event]; [CONFIRM: sink]; [CONFIRM: outcome visibility]; [CONFIRM: runtimes]; [CONFIRM: not reviewed]; [CONFIRM: owner]; [CONFIRM: name]; [CONFIRM: date]; [CONFIRM: legal]

## Import target
Confluence — the threat model page, a child of the design / RFC page.
Also: link this page from the design's §Security & privacy.
