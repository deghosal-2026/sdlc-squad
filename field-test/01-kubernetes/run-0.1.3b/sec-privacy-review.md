# Privacy review: In-place update of Pod resources

Kit 0.1.3 · Skill sec/privacy-review · Schema privacy-review@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] · Design: In-place update of Pod resources · Serves: REQ-1, REQ-2, REQ-3, REQ-4, REQ-5

Scope: one change, the in-place resize of a running Pod's container CPU and memory requests and limits, with the CRI query and the `UpdateContainerResources` change. Read: the pasted KEP-1287 input text and the design's §Affected modules, §Data model & contract, §Failure modes (`FM-1`..`FM-11`), §Observability, §Security & privacy and §Sub-tasks (`T-1`..`T-15`). Not supplied and not verified: code, API schema, CRI definition, real log lines, real Pod status text, retention settings for any sink. The input text is public project text and carries no personal data, so no redaction question is raised.

Result of the inventory: this change handles system data only, so no `PD-n` is minted and the purpose, unauthenticated-surface, log, and deletion sections below carry no rows. What was checked, element by element against the design:

- CPU and memory request and limit values: resource sizes, configuration.
- The per-container resize setting: configuration (`T-7`).
- Resize outcome and reason in Pod status: fixed-list reason strings (design §Security & privacy, Proposed), system text (`T-9`).
- Resize outcome, mismatch, refusal and superseded counters; the oldest-in-progress gauge: metrics (`T-12`).
- Kubelet log lines carrying container ID and reason or both value sets (`FM-1`, `FM-2`, `FM-4`, `FM-10`): system identifiers, see Q-1.
- Pod events on resize-caused restarts (`FM-8`, `T-12`): system events.
- Actors (users, VPA, StatefulSet, JobController) that initiate or read a resize: the design names them as actors, with no user identity field in the design (see Q-1).

The one point the review could not close from the input is whether identifiers that already exist around these elements (Pod, namespace, label, annotation, node and runtime names, the identity of the user who requested a resize) identify a person in the user's environment. The input does not say, so it is Q-1, not a "no".

## Data inventory
| ID | Data element | Personal data? | Stored or sent to | Who can reach it | Retention | Source |
|---|---|---|---|---|---|---|

No `PD-n` rows: none of the elements listed above is classified as personal data by the input, and none was found to be about an identifiable person. Not classified by the review, see Q-1.

## Purpose & lawful basis
| ID | Purpose (from the input) | Lawful basis |
|---|---|---|

No rows: no `PD-n` exists. Lawful basis for any element later classified as personal data: [CONFIRM: legal].

## Exposure without authentication
| Surface | What a holder sees | PD-n exposed | Allowed by | Check |
|---|---|---|---|---|

No rows entered. The design states it "proposes no unauthenticated surface, and the input names none" (§Security & privacy). That is the design's statement, which this review did not verify against code. Whether the resize request, the Pod status read and the new CRI query each require authentication is [CONFIRM: authorization model]. The design proposes "the same authorization as editing a Pod today" without naming it (Q-2).

## Personal data in logs & telemetry
| Sink | PD-n recorded | Needed for | Action | Maps to |
|---|---|---|---|---|

No rows: no `PD-n` exists. The sinks in the design (kubelet log lines, outcome and mismatch counters, the gauge, refusal counters, Pod events, Pod status text) were checked for the elements listed above; the container ID, reason labels and runtime label are system identifiers. Retention of each sink: [CONFIRM: retention]. The design already proposes fixed-list reason strings so status text does not echo hostnames or paths (§Security & privacy); no task names that rule in its DoD, see the first proposal below.

## Deletion & retention path
| ID | Deleted by | Trigger | Copies covered | Gap |
|---|---|---|---|---|

No rows: no `PD-n` exists, so there is no personal-data deletion path to review. Deletion paths for the sinks above: [CONFIRM: deletion path].

## Proposals for the design
| For | Gap | Outcome needed | Owner |
|---|---|---|---|
| Design §Security & privacy, reasons in Pod status (T-9, T-12) | The rule that reason strings come from a fixed list and never echo hostnames or paths is a Proposed sentence in the design with no `T-n` or `FM-n` that checks it | The fixed-list rule is checked in the done criteria of the task that writes Pod status, and the same applies to kubelet log lines and Pod events | [CONFIRM: owner] |
| Q-1 (identifiers around the elements) | If Q-1 is answered "yes, some of these identify a person", the design has no inventory of which identifiers appear in status text, events and log lines | An inventory of the identifiers that appear in each sink, and this review re-run with `PD-n` rows | [CONFIRM: owner] |
| Q-2 (authorization model) | The design names no authorization model and no threat IDs (`[CONFIRM: TM-n from the SEC threat model]`) | Handled in `sec/threat-model-and-security-review`, referenced here once its `TM-n` exist | [CONFIRM: owner] |

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | In your environment, can any of these identify a person: Pod, namespace, label and annotation names or values; node and runtime hostnames; the identity of the user or service account that requested a resize (as it would appear in kubelet logs, Pod events or Pod status)? If yes, say which sinks carry them and paste field names and schemas, never real records | — | — |
| Q-2 | What authentication and authorization apply to changing a running Pod's resources, reading Pod status and calling the new CRI query? (design: "the actual model is [CONFIRM: authorization model]") | — | — |
| Q-3 | What retention and deletion do you know for kubelet logs, Pod events, Pod status and the metrics store? | — | — |
| Q-4 | Who signs the privacy review, and who answers legal questions for you? | — | — |

Owners and needed-by dates: [CONFIRM]

## Sign-off
| Reviewer | Signs for | State | Date |
|---|---|---|---|
| [CONFIRM: name] | Privacy review: in-place update of Pod resources | not signed | [CONFIRM: date] |

Recommendation: not ready to sign. No `PD-n` is open, but the classification of existing identifiers around the elements is unconfirmed (Q-1), the authorization model is unknown (Q-2), sink retention is unknown (Q-3) and no written, dated sign-off was supplied. Legal and regulatory compliance: not assessed by this review — [CONFIRM: legal].

## Handoff
To: tpm/release-readiness-check for the sign-off state; sde/technical-design-and-breakdown for the proposals above; sec/threat-model-and-security-review for Q-2 · Carries: none (no PD-n minted) · Open: [CONFIRM: name]; [CONFIRM: date]; [CONFIRM: legal]; [CONFIRM: authorization model]; [CONFIRM: TM-n from the SEC threat model]; [CONFIRM: retention]; [CONFIRM: deletion path]; [CONFIRM: owner]; [CONFIRM]

## Import target
Confluence — the privacy review page, a child of the design / RFC page.
Also: link this page from the design's §Security & privacy.
