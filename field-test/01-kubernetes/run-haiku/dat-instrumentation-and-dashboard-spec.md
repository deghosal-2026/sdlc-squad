# Instrumentation and dashboard spec: In-place update of Pod resources

Kit 0.1.3 · Skill dat/instrumentation-and-dashboard-spec · Schema instrumentation-spec@0.1.3

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] · Serves: M-1, M-2, M-3, M-4

## Events
| ID | Event name | Fires when | Properties | Exists today? | Serves (M-n) | Emitting owner |
|---|---|---|---|---|---|---|
| EV-1 | resize_requested (working name from the metrics block, Proposed) | Proposed: a CPU or memory request or limit change on a running container is submitted (design Flow step 1). Source type: request record, a system measure, not a product analytics event | [CONFIRM: property name], see Property checks | No — needs emitting (the input names no such event; [CONFIRM: read the code]) | M-1 (denominator); M-3 (finds the requests that became not possible) | [CONFIRM: owner] |
| EV-2 | resize_applied (working name from the metrics block, Proposed) | Proposed: the kubelet's read-back matches the desired values and the outcome is recorded "applied" (design Flow step 7). Source type: kubelet outcome counter, label outcome=applied (design §Observability), a system measure, not an analytics event | [CONFIRM: property name], see Property checks | No — needs emitting (the design proposes the counter; [CONFIRM: read the code]) | M-1 (numerator, with the restart condition); M-4 (denominator) | [CONFIRM: owner] |
| EV-3 | resize_not_possible (working name from the metrics block, Proposed) | Proposed: the kubelet records "not possible" with a reason (design FM-3, FM-5, FM-8, FM-9, FM-11). Source type: kubelet outcome counter labelled outcome and reason, plus the Pod status reason (design T-9), a system measure. Whether API refusals (FM-6, FM-7) count is not supplied: [CONFIRM: event name] | [CONFIRM: property name], see Property checks | No — needs emitting (the design proposes it; [CONFIRM: read the code]) | M-3 (numerator and denominator) | [CONFIRM: owner] |
| EV-4 | resize_setting_specified (working name from the metrics block, Proposed) | Not an event: this is a state of the Pod spec. Proposed: read per container from the new per-container setting (design T-7) on each running container. Source type: Pod spec state, not an event | [CONFIRM: property name], see Property checks | No — needs emitting (the setting is a new PodSpec field, design T-7) | M-2 (numerator) | [CONFIRM: owner] |
| EV-5 | container_restarted (working name from the metrics block, Proposed) | Proposed: the kubelet records a container restart. Resize-caused restarts also get the Pod event the design proposes (design FM-8, T-12). Source type: container restart count and Pod event, a system measure, not an analytics event | [CONFIRM: property name], see Property checks | No — needs emitting for the resize-caused case (design FM-8, T-12). Whether a general restart count exists today: [CONFIRM: read the code] | M-1 (a restart here breaks the M-1 numerator); M-4 (numerator) | [CONFIRM: owner] |

Engineering measures, named and handed off (no panels here): resize apply latency, kubelet resize error rate, `UpdateContainerResources` error rate per runtime. These go to the SRE's [CONFIRM: SLI-n from the SRE's SLO doc] and the design's §Observability.

Named gaps (a need with no event behind it):
- M-2 denominator, running containers: a current-state count, not an event. Source: [CONFIRM: source].
- M-3 numerator, initiating actor received an outcome: no event in the metrics block records that the actor read the Pod status. Event: [CONFIRM: event name].
- M-4 numerator, Pods failed after an applied resize: the metrics block names no Pod failure event. Event: [CONFIRM: event name]. Window: [CONFIRM: window].

## Property checks
| Event | Property | Needed for | Personal data? | Source |
|---|---|---|---|---|
| EV-1 | [CONFIRM: property name]: Pod identity (namespace and name) | M-1 (join key to EV-2 and EV-5) | [CONFIRM: PD-n from the privacy review] | Proposed: the Pod object, [CONFIRM: read the code] |
| EV-1 | [CONFIRM: property name]: container name | M-1, M-2 (join key) | [CONFIRM: PD-n from the privacy review] | Proposed: the Pod spec, [CONFIRM: read the code] |
| EV-1 | [CONFIRM: property name]: request time | M-4 (window after an applied resize) | [CONFIRM: PD-n from the privacy review] | Proposed: the API request time, [CONFIRM: source] |
| EV-1 | [CONFIRM: property name]: initiating actor (user, VPA, StatefulSet, JobController) | M-3 (the actor who must receive the outcome) | [CONFIRM: PD-n from the privacy review] (a user identity may be personal data) | [CONFIRM: source] |
| EV-2 | [CONFIRM: property name]: container start time and restart count, before and after the resize | M-1 (numerator condition) | [CONFIRM: PD-n from the privacy review] | Proposed: container status, [CONFIRM: read the code] |
| EV-2 | [CONFIRM: property name]: apply time | M-4 (window) | [CONFIRM: PD-n from the privacy review] | Proposed: kubelet record, [CONFIRM: source] |
| EV-3 | [CONFIRM: property name]: reason (from the fixed list the design proposes) | M-3 (what the actor is told) | [CONFIRM: PD-n from the privacy review] | Proposed: Pod status reason, design T-9 |
| EV-4 | [CONFIRM: property name]: per-container setting value | M-2 (numerator) | [CONFIRM: PD-n from the privacy review] | Proposed: PodSpec field, design T-7 |
| EV-5 | [CONFIRM: property name]: restart cause (resize-caused or not) | M-1, M-4 (numerator) | [CONFIRM: PD-n from the privacy review] | Proposed: Pod event, design FM-8 |
| EV-5 | [CONFIRM: property name]: restart time | M-4 (window) | [CONFIRM: PD-n from the privacy review] | Proposed: kubelet record, [CONFIRM: source] |

## Dashboard panels
| ID | Panel | Shows (M-n) | Definition | Query | Baseline or threshold | Owner |
|---|---|---|---|---|---|---|
| DB-1 | Resizes applied without a restart | M-1 | Numerator: EV-2 rows for a Pod and container where the start time and restart count are unchanged, with no EV-5 for that container inside [CONFIRM: window] after the EV-1 request. Denominator: EV-1 rows (resize requests on running Pods). Shown as numerator / denominator | [CONFIRM: query]; tool and tables: [CONFIRM: dashboard tool and tables] | Baseline [CONFIRM: baseline]; target [CONFIRM: target] | [CONFIRM: owner] |
| DB-2 | Containers with the resize setting specified | M-2 | Numerator: running containers with EV-4 set. Denominator: running containers (named gap, see Events). Shown as numerator / denominator | [CONFIRM: query]; tool and tables: [CONFIRM: dashboard tool and tables] | Baseline [CONFIRM: baseline]; target [CONFIRM: target] | [CONFIRM: owner] |
| DB-3 | Not-possible resizes the actor is told about | M-3 | Numerator: EV-3 rows whose initiating actor received an outcome (named gap, see Events). Denominator: EV-3 rows. Shown as numerator / denominator | [CONFIRM: query]; tool and tables: [CONFIRM: dashboard tool and tables] | Baseline [CONFIRM: baseline]; target [CONFIRM: target] | [CONFIRM: owner] |
| DB-4 | Restarts or failures after an applied resize | M-4 | Numerator: EV-5 restarts, plus Pod failures (named gap, see Events), for a container with an EV-2 row within [CONFIRM: window]. Denominator: EV-2 rows. Shown as numerator / denominator | [CONFIRM: query]; tool and tables: [CONFIRM: dashboard tool and tables] | Guardrail threshold [CONFIRM: threshold] | [CONFIRM: owner] |

## Data-quality checks
| Check | On | Rule | Threshold | Action on failure | Owner |
|---|---|---|---|---|---|
| Join keys present | EV-1, EV-2, EV-5 | Pod identity, container name and time are set on every row (Property checks) | [CONFIRM: threshold] | Proposed: mark the panels that use the row as incomplete until it is fixed | [CONFIRM: owner] |
| Applied without a request | EV-2 against EV-1 | Every EV-2 row has an EV-1 row for the same Pod and container earlier in time | [CONFIRM: threshold] | Proposed: report the count and hold the DB-1 ratio | [CONFIRM: owner] |
| One outcome per request | EV-2, EV-3 | A request has at most one outcome row for the same Pod, container and time | [CONFIRM: threshold] | Proposed: report the duplicates and exclude them from DB-1 and DB-3 until resolved | [CONFIRM: owner] |
| Export freshness | EV-1 to EV-5 export | The latest row is no older than [CONFIRM: threshold] | [CONFIRM: threshold] | Proposed: mark all panels stale and do not read them | [CONFIRM: owner] |

## Handoff
To: sde/technical-design-and-breakdown (event tasks for EV-1 to EV-5, and the dashboard within T-12) · Carries: EV-1, EV-2, EV-3, EV-4, EV-5, DB-1, DB-2, DB-3, DB-4 · Open: [CONFIRM: event name]; [CONFIRM: property name]; [CONFIRM: read the code]; [CONFIRM: source]; [CONFIRM: owner]; [CONFIRM: PD-n from the privacy review]; [CONFIRM: authorization model]; [CONFIRM: window]; [CONFIRM: query]; [CONFIRM: dashboard tool and tables]; [CONFIRM: baseline]; [CONFIRM: target]; [CONFIRM: threshold]; [CONFIRM: SLI-n from the SRE's SLO doc]; [CONFIRM: date]; [CONFIRM: name]

## Import target
Confluence — the analytics spec page for this initiative.
Also: the Events table pastes into the team's tracking plan, by hand.
