# Privacy review: In-place update of Pod resources

Kit 0.1.3 · Skill sec/privacy-review · Schema privacy-review@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] · Design: In-place update of Pod resources · Serves: REQ-1, REQ-2, REQ-3, REQ-4, REQ-5

## Data inventory
| ID | Data element | Personal data? | Stored or sent to | Who can reach it | Retention | Source |
|---|---|---|---|---|---|---|
| PD-1 | Container CPU and memory request/limit values on a running Pod, including the values the new CRI query returns (REQ-1, REQ-4) | [CONFIRM: legal] | The PodSpec container `Resources`, the kubelet, and the runtime through `UpdateContainerResources` (design §Affected modules). Any other store: [CONFIRM: storage] | Who may submit a change: [CONFIRM: authorization]. Who may read it: [CONFIRM: access] | [CONFIRM: retention] | Design §Data model & API / contract changes; §Security & privacy |
| PD-2 | Per-container "may be resized without a restart" setting (REQ-2) | [CONFIRM: legal] | PodSpec container field, location [CONFIRM: read the code]. Any other store: [CONFIRM: storage] | Who may change it: [CONFIRM: authorization]. Who may read it: [CONFIRM: access] | [CONFIRM: retention] | Design §Data model & API / contract changes; §Security & privacy |
| PD-3 | Resize outcome record (applied, not possible, restarted) and the comparison of queried versus requested values (design §Observability; T-8) | [CONFIRM: legal] | Kubelet metric, log or event: [CONFIRM: metric, log or event names]. Fields carried: [CONFIRM: fields] | [CONFIRM: access] | [CONFIRM: retention] | Design §Observability; T-8 |
| PD-4 | The signal the initiating actor receives when a resize is not possible (T-7, FM-1) | [CONFIRM: legal] | Pod status or events: [CONFIRM: what the actor is told]. Fields carried: [CONFIRM: fields] | The initiating actor (user, VPA, StatefulSet, JobController). Anyone else: [CONFIRM: access] | [CONFIRM: retention] | Design §Flow step 5; T-7 |

The design states "Personal data: none seen in the input". That is an observation about the pasted text, not a classification of these elements, so *Personal data?* stays `[CONFIRM: legal]` for every row. Whether the records in PD-3 and PD-4 carry Pod, namespace or requester identifiers is not supplied: `[CONFIRM: fields]`.

## Purpose & lawful basis
| ID | Purpose (from the input) | Lawful basis |
|---|---|---|
| PD-1 | Allow container resource requests and limits to change without necessarily restarting the container (input §Goals, primary) | [CONFIRM: legal] |
| PD-2 | Allow users to specify which containers can be resized without a restart (input §Goals, secondary) | [CONFIRM: legal] |
| PD-3 | Give FM-1 to FM-4 a detection path (design §Observability). Any further use: [CONFIRM: purpose] | [CONFIRM: legal] |
| PD-4 | Allow actors to decide how to proceed if in-place resize is not possible (input §Goals, secondary; G-2) | [CONFIRM: legal] |

## Exposure without authentication
| Surface | What a holder sees | PD-n exposed | Allowed by | Check |
|---|---|---|---|---|
| Submission path for a CPU or memory change on a running Pod: [CONFIRM: submission path] | [CONFIRM: read the code]. Whether it is reachable without login: [CONFIRM: authentication mechanism] | PD-1, PD-2 if reachable without login; otherwise [CONFIRM: authentication mechanism] | No requirement supplied that allows or forbids it: [CONFIRM: REQ-n] | None in the design; the design lists authorization as [CONFIRM: authorization]. Proposal below |
| The new CRI query for a container's current CPU/memory limits (REQ-4) | The CPU and memory limits currently configured on a container. Who may call it: [CONFIRM: authentication mechanism] | PD-1 | No requirement supplied: [CONFIRM: REQ-n] | T-1 DoD checks that the query returns the new values, not who may call it. Proposal below |
| Where the user sees the outcome of a resize: [CONFIRM: outcome visibility] | Outcome of steps 4 and 5 of the design's flow: [CONFIRM: what the actor is told] | PD-3, PD-4 | No requirement supplied: [CONFIRM: REQ-n] | T-7 DoD checks that the initiating actor receives the signal, not who else can read it. Proposal below |

The design records "Exposed unauthenticated: [CONFIRM: read the code]". This review did not read the code, so it does not say any surface is authenticated or unauthenticated.

## Personal data in logs & telemetry
| Sink | PD-n recorded | Needed for | Action | Maps to |
|---|---|---|---|---|
| Kubelet metrics, logs or events for resize outcome and queried-versus-requested comparison: [CONFIRM: metric, log or event names] | PD-3, PD-1 | Detection of FM-1, FM-2, FM-3 and FM-4 (design §Observability) | [CONFIRM: action] | T-8; FM-1, FM-2, FM-3, FM-4 |
| Pod status or events shown to the initiating actor | PD-4, PD-3 | The actor decides how to proceed (G-2) | [CONFIRM: action] | T-7; FM-1 |
| Request or audit logs of the submission path and of CRI calls: [CONFIRM: sink] | PD-1, PD-2 | [CONFIRM: purpose] | [CONFIRM: action] | proposal |
| Caches: [CONFIRM: cache] | PD-1, PD-2 | [CONFIRM: purpose] | [CONFIRM: action] | proposal |
| Analytics events: the input names none; [CONFIRM: EV-n from dat/instrumentation-and-dashboard-spec] | [CONFIRM: fields] | [CONFIRM: purpose] | [CONFIRM: action] | proposal |

## Deletion & retention path
| ID | Deleted by | Trigger | Copies covered | Gap |
|---|---|---|---|---|
| PD-1 | [CONFIRM: deletion path] | [CONFIRM: deletion path] | PodSpec, kubelet and runtime state are named by the design; whether any copy in a log, event or cache is covered is [CONFIRM: deletion path] | Deletion path not supplied. After rollback, what the CRI query reports for already-resized containers is [CONFIRM: effect on already-resized containers] (design §Rollback) |
| PD-2 | [CONFIRM: deletion path] | [CONFIRM: deletion path] | [CONFIRM: deletion path] | Deletion path not supplied |
| PD-3 | [CONFIRM: deletion path] | [CONFIRM: deletion path] | Metric, log or event copies: [CONFIRM: deletion path] | Deletion path and retention not supplied |
| PD-4 | [CONFIRM: deletion path] | [CONFIRM: deletion path] | Status or event copies: [CONFIRM: deletion path] | Deletion path and retention not supplied |

## Proposals for the design
| For | Gap | Outcome needed | Owner |
|---|---|---|---|
| PD-1, PD-2 | The design leaves who may submit a change, change the per-container setting, and call the new CRI query as [CONFIRM: authorization] | A written statement of who may do each, and what an unauthenticated caller can reach | [CONFIRM: owner] |
| PD-3, PD-4 (FM-1, FM-4) | The records and signals have no stated fields | The fields each record and signal carries are listed, so the inventory can classify them | [CONFIRM: owner] |
| PD-1, PD-2, PD-3, PD-4 | No retention period or deletion path for any sink | The user's retention period and deletion path for each sink, with source | [CONFIRM: owner] |
| PD-1 (FM-6) | The design's abuse case: what stops an actor raising a running container's resources beyond what the node or its owner allows is [CONFIRM: limit or mechanism] | Taken to `sec/threat-model-and-security-review`; no `TM-n` exists yet: [CONFIRM: TM-n from sec/threat-model-and-security-review] | [CONFIRM: owner] |
| PD-1, PD-2, PD-3 | The design's §Security & privacy says "Personal data: none seen in the input" | The section cites this review's PD-n and the classification the user supplies | [CONFIRM: owner] |

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Which fields do the resize outcome record (PD-3) and the actor signal (PD-4) carry, and do they include Pod, namespace, node or requester identifiers? Paste field names and schemas, not real records. | [CONFIRM: owner] | [CONFIRM: date] |
| Q-2 | What retention and deletion apply to each sink: status, events, logs, metrics, caches, audit logs? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-3 | How is a caller authenticated on the submission path and on the new CRI query, and who may change the per-container setting? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | Does the user classify PD-1 to PD-4 as personal data or not? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | Who signs the privacy review, and who answers legal questions? | [CONFIRM: owner] | [CONFIRM: date] |

## Sign-off
| Reviewer | Signs for | State | Date |
|---|---|---|---|
| [CONFIRM: name] | Privacy review of: In-place update of Pod resources (REQ-1 to REQ-5) | not signed | [CONFIRM: date] |

Recommendation: not ready to sign: PD-1, PD-2, PD-3 and PD-4 have no classification, retention, deletion path or access statement, and no surface has been checked for authentication. Legal and regulatory compliance: not assessed by this review — [CONFIRM: legal].

## Handoff
To: sde/technical-design-and-breakdown for the proposals, then tpm/release-readiness-check for the sign-off state · Carries: PD-1, PD-2, PD-3, PD-4 · Open: [CONFIRM: legal]; [CONFIRM: retention]; [CONFIRM: deletion path]; [CONFIRM: authorization]; [CONFIRM: authentication mechanism]; [CONFIRM: access]; [CONFIRM: storage]; [CONFIRM: fields]; [CONFIRM: submission path]; [CONFIRM: read the code]; [CONFIRM: outcome visibility]; [CONFIRM: what the actor is told]; [CONFIRM: metric, log or event names]; [CONFIRM: REQ-n]; [CONFIRM: sink]; [CONFIRM: cache]; [CONFIRM: purpose]; [CONFIRM: action]; [CONFIRM: limit or mechanism]; [CONFIRM: effect on already-resized containers]; [CONFIRM: TM-n from sec/threat-model-and-security-review]; [CONFIRM: EV-n from dat/instrumentation-and-dashboard-spec]; [CONFIRM: owner]; [CONFIRM: name]; [CONFIRM: date]

## Import target
Confluence — the privacy review page, a child of the design / RFC page.
Also: link this page from the design's §Security & privacy.
