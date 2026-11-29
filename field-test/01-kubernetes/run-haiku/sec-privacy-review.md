# Privacy review: In-place update of Pod resources

Kit 0.1.3 · Skill sec/privacy-review · Schema privacy-review@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] · Design: In-place update of Pod resources · Serves: REQ-1, REQ-2, REQ-3, REQ-4, REQ-5

## Data inventory
| ID | Data element | Personal data? | Stored or sent to | Who can reach it | Retention | Source |
|---|---|---|---|---|---|---|

No personal data in this change, so the inventory is not built (skill step 2). Checked: the input (KEP-1287 Motivation, Goals, Non-goals) and design §Affected modules, §Data model & API / contract changes, §Flow, §Failure modes & edge cases, §Observability, §Security & privacy, §Rollback, and sub-tasks T-1 to T-15. The data named is system data only: container CPU and memory request and limit values, the per-container resize setting, resize outcome and reason text in Pod status, container IDs, metric labels, and kubelet log lines. Steps 3 to 6 are skipped on that basis. Whether a Pod, container or namespace name in the user's own cluster identifies a person is not known from the input: Q-1.

## Purpose & lawful basis
| ID | Purpose (from the input) | Lawful basis |
|---|---|---|

Not applicable: no `PD-n` is minted (see Data inventory).

## Exposure without authentication
| Surface | What a holder sees | PD-n exposed | Allowed by | Check |
|---|---|---|---|---|

Not applicable: no `PD-n` is minted. For the threat model: the design proposes no unauthenticated surface, and the input names none. Who may change a running Pod's resources is `[CONFIRM: authorization model]` (Q-3).

## Personal data in logs & telemetry
| Sink | PD-n recorded | Needed for | Action | Maps to |
|---|---|---|---|---|

Not applicable: the proposed log lines (FM-1, FM-4, FM-8) and metric labels carry system data only. The reason text in the FM-1 log line is covered under Proposals for the design.

## Deletion & retention path
| ID | Deleted by | Trigger | Copies covered | Gap |
|---|---|---|---|---|

Not applicable: no `PD-n` is minted.

## Proposals for the design
| For | Gap | Outcome needed | Owner |
|---|---|---|---|
| FM-1 (outcome reason and log line) | FM-1 reports "not possible" "with the runtime's reason", and the log line carries that reason. §Security & privacy says reason strings come from a fixed list and must not echo hostnames or paths. The two statements conflict. Proposal: map each runtime error to a fixed reason before it reaches Pod status or the log line, so raw runtime text reaches neither. Reason: the design's own §Security & privacy rule, applied to FM-1. | Raw runtime error text kept out of Pod status and kubelet logs; the mapping is decided by the design owner (Q-2). | [CONFIRM: owner] |
| T-10 (failure-path DoD) | The fixed-list rule in §Security & privacy has no check. Proposal: add to T-10's DoD that a forced runtime error shows only a fixed reason in Pod status and the FM-1 log line. Reason: the rule is otherwise untested. | A reviewer forces a runtime error and sees only a listed reason. | [CONFIRM: owner] |

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Can any Pod, container or namespace name, or any reason text the design proposes for Pod status or logs, carry a person's name or identifier in your environment? If yes, which fields, and is a redaction rule needed? | — | — |
| Q-2 | Which rule governs the FM-1 reason text: the design's fixed list (§Security & privacy), or the runtime's own reason (FM-1 Behavior)? The review proposes the fixed list. | — | — |
| Q-3 | What is the authorization model for changing a running Pod's resources: `[CONFIRM: authorization model]`? Is it the same as editing a Pod today? | — | — |

Owners and needed-by dates: [CONFIRM]. Design Q-1 to Q-6 are SDE and PMT questions and are not repeated here.

## Sign-off
| Reviewer | Signs for | State | Date |
|---|---|---|---|
| [CONFIRM: name] | Privacy and data-protection review of the scope above | not signed | [CONFIRM: date] |

Recommendation: ready to sign on privacy scope, because no personal data element is named and no `PD-n` is open. Sign-off waits for Q-1 and Q-2 to close and for the user's written, dated sign-off; this review does not give it. Legal and regulatory compliance: not assessed by this review — [CONFIRM: legal].

## Handoff
To: sde/technical-design-and-breakdown (the two Proposals above, for FM-1 and T-10) · tpm/release-readiness-check (sign-off state: not signed) · Carries: no PD-n; Proposals for FM-1 and T-10; Q-1, Q-2, Q-3 · Open: [CONFIRM: name]; [CONFIRM: date]; [CONFIRM: owner]; [CONFIRM: authorization model]; [CONFIRM: legal]

## Import target
Confluence — the privacy review page, a child of the design / RFC page.
Also: link this page from the design's §Security & privacy.
