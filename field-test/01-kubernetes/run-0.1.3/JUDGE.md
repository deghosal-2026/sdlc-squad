# JUDGE — field test 01 (Kubernetes KEP-1287), kit 0.1.3 run

Judged as a SIG-Node engineer/PM. Read: `input.md`, `answer-key.md`, all 15 artifacts in this folder. Nothing else was edited.
[CONFIRM] counts below are body counts (Handoff `To:` lines excluded) as "occurrences / distinct strings".
Claims about Kubernetes that are NOT in `answer-key.md` are marked "(outside key)" and need checking before anyone quotes them.

## 1. Summary table

| Artifact | Verdict | [CONFIRM] occ/distinct | One-line reason |
|---|---|---|---|
| pmt-draft-prd | light edits | 46 / 17 | Faithful to input; goals, non-goals and CRI gaps are right; Q-1..Q-5 are the right open questions. A real team would fill them, not rewrite. |
| pmt-define-success-metrics | rewrite | 30 / 15 | M-1 (share of resizes without restart) is a tautology for a feature whose job is "no restart"; M-2 is empty. The [CONFIRM]s are honest but there is no metric a SIG could use. |
| tpm-program-roadmap-and-deps | light edits | 55 / 20 | MS-1..5 are sensible slices of the goals; DEP-1/2/3 are mostly the work items themselves, not external dependencies. No dates, so the critical path is empty (justified). |
| pmt-slice-mvp-and-stories | light edits | 50 / 26 | Good Given/When/Then ACs, US-1/US-2 MVP argued; but it says "the PRD names no metric" when M-1 exists, and still uses the Windows-first order. |
| tpm-risk-raid-and-mitigations | light edits | 48 / 13 | R-1..R-3, A-1..A-3, I-1 are traceable and honest; every rating is blank, so it is a list of topics, not a risk log. |
| sde-technical-design-and-breakdown | rewrite | 116 / 50 | A structure with 50 distinct blanks, no actual design: no API, no state model, no status. T-1..T-10 and FM-1..7 are usable skeletons. |
| dat-instrumentation-and-dashboard-spec | rewrite | 40 / 18 | Two events and one panel for a ratio that does not need an analytics pipeline. Kubernetes uses kubelet metrics and conditions. Not usable in this setting. |
| sde-design-and-code-reviews | use | 15 / 11 | Best artifact in the chain. Findings 4-7, 9, 13, 15 and 17 are real design-review points. Finding 16 is wrong (see §3). |
| sec-threat-model-and-security-review | light edits | 97 / 19 | STRIDE by boundary is a sound frame; TM-2 (raise resources past node/owner limits) and TM-5 (node starvation) point at the real quota/admission concern. Every mitigation is a blank, and the CRI spoofing threats are generic. |
| sec-privacy-review | rewrite | 89 / 25 | Classifies CPU and memory numbers as "personal data? [CONFIRM: legal]" and asks for retention and deletion paths. Wrong tool for this feature. A real team would write "N/A" in two lines. |
| sde-generate-test-ideas-and-cases | light edits | 76 / 28 | TC-1..27, five layers, negative shadows, coverage trace. Tracing is excellent. It misses the K8s-specific cases (see §2) and every automation cell is blank. |
| sde-record-decision | rewrite | 18 / 18 | The "decision" is the goal restated ("change in place instead of recreating"). It records no real decision and no real alternative. |
| sde-pr-plan-and-rollback-notes | light edits | 33 / 25 | Picks T-1 (the CRI query) as the first PR and notices that TC-9 needs an `UpdateContainerResources` this PR does not change. Sensible, but all blanks are the work. |
| sde-deploy-plan-and-release | rewrite | 142 / 75 | 75 distinct blanks. It assumes a percentage ramp ("flag raised past 0%") that Kubernetes feature gates do not have. The structure is a good generic template, not a plan for this project. |
| tpm-release-readiness-check | light edits | 155 / 59 | NO-GO is correct and its reasons are traceable to upstream artifacts. As a document it restates the deploy plan row by row. |

The 15 artifacts are 149 KB. Only the design review, the PRD and the stories read like content. The rest is mostly blanks.

### Is the [CONFIRM] load justified?
Partly.

- **Justified:** owners, dates, teams, flag name, bake times, thresholds, approvers, sign-offs, retention. `input.md` is a KEP motivation section, so none of these exist.
- **Not justified by the input, but the kit's choice:**
  - Many blanks ask for facts a K8s engineer would propose rather than leave open: submission path (Q-1), allowed per-container settings (Q-2), what the actor is told (Q-5), the kubelet/runtime sequence (Q-3). A senior designer drafts these as labelled proposals. The kit turns each one into a question that gets repeated in 8-10 downstream artifacts, so the same blank reappears in design, tests, threat model, privacy, decision, PR plan, deploy plan and readiness. The distinct count is the honest measure; the occurrence count is inflated by that repetition and by the Handoff blocks.
  - The PRD fills the "Rollout & metrics" section with `[CONFIRM: M-n]`, `[CONFIRM: MS-n]` and `[CONFIRM: baseline]`, which should be resolved by hand once the other artifacts exist.

## 2. Against the answer key

**What the chain reached by reasoning from `input.md` alone** (it never saw the key). Nothing here is a transcription of the key, so these are genuine inferences:

| Real design element | Where the chain got to it | How close |
|---|---|---|
| CRI mechanism to read a container's current CPU/memory config | REQ-4, US-1, T-1, DEP-1 | Close to the shipped CRI change (the key does not name the exact RPC). The chain stops at "a query" with no shape. |
| `UpdateContainerResources` contract made non-Linux-specific and documented | REQ-3, REQ-5, T-2, T-3 | Matches the key ("contract updated, no deliberate restarts"). |
| Kubelet reads current config, then calls `UpdateContainerResources` | PRD system-flow sentence, design Flow steps 2-3 | Plausible kubelet/CRI flow, correctly flagged as unverified (Q-3). Actual-vs-desired comparison is only hinted at ("the desired value differs from the value in effect", design Flow step 1). |
| Per-container "may resize without restart" setting | REQ-2, US-4, T-5 | Matches `resizePolicy` in shape. Allowed values left open, so `NotRequired`/`RestartContainer` is not reached. PRD Q-4 ("cases where a restart is still allowed") is the same idea. |
| Feature flag behind which it ships | T-10, deploy plan | Generic flag. The key has two gates (`InPlacePodVerticalScaling`, `InPlacePodVerticalScalingAllocatedStatus`), and the chain has one anonymous flag. |
| Failure outcome visible to the initiating actor | FM-1, US-5, T-7 | The idea of a Status signal exists. It never becomes the two conditions or the `Deferred`/`Infeasible` split. |
| Memory/CPU only, no QoS change, no extended resources | PRD Non-goals, T-4/T-9 | Straight from the input's Non-goals. |
| Restart during resize as a failure mode | FM-4, TC-26 | Matches the memory-limit-decrease problem only loosely. |

**Important elements it missed** (none of these can be derived from `input.md`; all are in the key):

- **`/resize` subresource.** The design says PodSpec `Resources` "become changeable on a running Pod" and leaves the submission path `[CONFIRM]`. The key says resources stay immutable through a normal pod update and change only via `/resize`. The chain's framing is the early-alpha shape, not what shipped.
- **Desired / Allocated / Actuated / Actual state model** and `Pod.Status.ContainerStatuses[i].Resources` / `AllocatedResources`. Absent. Nothing in the chain separates "what the user asked" from "what the kubelet accepted" from "what the runtime applied". Design FM-3 gestures at it ("queried values differ from applied") but without allocation.
- **`PodResizePending` (`Deferred` / `Infeasible`) and `PodResizeInProgress` conditions.** The chain treats "not possible" as one bucket. The design reviewer says as much in finding 8. `Deferred` (retry when node capacity frees) is the heart of SIG-Node's resize UX and has no counterpart.
- **Atomic resize** (all containers' changes accepted or none). Missing; US-4 handles only one marked container.
- **Scheduler and ResourceQuota use `max(desired, actual, allocated)`**; LimitRanger and the PodResourceAllocation admission check. The chain makes "scheduler races" a non-goal and surfaces the quota concern only as an abstract threat (TM-2, TM-5). `sig-scheduling` and `sig-autoscaling` do not appear as participating SIGs; DEP-3 names VPA without a team.
- **`UpdatePodSandboxResources`** (pod-level cgroup update), **memory-limit-decrease guard against OOM**, **swap infeasibility**. Missing.
- **Metrics.** None of the six `kubelet_*` metrics; the chain proposes generic "outcome record" and an analytics ratio.
- **Test plan.** Layers (unit, integration, CRI contract, E2E, negative) match. Missed: Guaranteed vs Burstable pods, memory-limit decrease, retry of deferred resizes, ResourceQuota/LimitRanger, patch errors, upgrade/downgrade, version skew, graduation criteria per stage (alpha/beta/stable).
- **Release shape.** Alpha/beta/stable stages, three releases of soak, `kep.yaml` governance. The deploy plan is a percentage ramp, which does not map to feature gates.

**Contradictions with what shipped:**

1. Design "After" and T-4 say PodSpec `Resources` is changeable on a running pod. Against the key: the final design keeps it immutable via normal update and uses `/resize`. This is a framing conflict, not a hard error, because the design leaves the path open.
2. Windows as an in-scope milestone (MS-2, US-3, TC-21). The input does list Windows as a CRI goal, so the chain followed it. The key does not mention Windows in the shipped design. From my own knowledge of the K8s docs (outside key), in-place resize is not supported for Windows pods, so this milestone would not have shipped as written. Check before quoting.
3. Rollout as a percentage ramp ("flag raised past 0%"; canary audience %). Kubernetes has no such mechanism for a feature gate.
4. DEP-3 ("actors decide how to proceed") treated as a cross-team dependency with an owning team. In the shipped design it is the contract the kubelet must provide (conditions), not a dependency on VPA/StatefulSet.

## 3. Invented facts

The chain is careful: no versions, sizes, dates, names or numbers were made up. What I found:

| Artifact | Claim | Status |
|---|---|---|
| sde-design-and-code-reviews, finding 16 | "'the pasted KEP text is public' is asserted, not supplied" | **Wrong.** `input.md` says "this is public project text; no personal data." The reviewer contradicts the input. |
| dat-instrumentation, Events | "Existence: you stated that no events or exports exist today beyond what the input names" | No such statement is in `input.md` (the session may have had an instruction I can't see; attributed to the user, not verifiable). |
| tpm-release-readiness, Sign-offs rows | Evidence: "User statement" / "Not signed: none collected" | Same. No user statement is in `input.md` or any upstream artifact. |
| sde-technical-design, T-10 + Rollback; deploy plan | "Put the change behind a flag with both states verified" (a required task); "after the deploy, no container resize is enabled until [flag] is raised past 0%" | The input names no flag. The PRD says "Phasing and flag: not supplied", yet the design makes the flag a task and the deploy plan assumes a percentage platform. The kit's rules drive this; it is a stated assumption presented as plan. |
| pmt-define-success-metrics | "Engineering guardrails for the design's §Observability: latency, error rate" | Not in input or PRD. Template default presented as the PRD's guardrails. |
| pmt-draft-prd, "System flow" | "the kubelet reads a container's current CPU/memory configuration through a CRI query and applies resource updates through `UpdateContainerResources`" | An inference from the three CRI gaps, not stated in input. It is flagged as unsequenced (Q-3), but the sentence reads as fact. |
| sde-technical-design, T-9 | "Define and implement the handling of changes the PRD lists as non-goals" | Turns a non-goal into a work item. Not in input, and the reviewer (finding 13) correctly flagged it. |
| pmt-draft-prd, Target users | "Container runtime implementers" as a user segment | Reasonable inference, labelled as behavior from gap 1. |

I found none of: invented API field names, versions, owners, sizes, dates or SIG names. Good.

## 4. Connection (IDs across the chain)

Correct:

- G-1..G-4, REQ-1..REQ-6, EC-1, Q-1..Q-7 carry from PRD into metrics, stories and roadmap.
- MS-1..5 and DEP-1..3 from the roadmap are reused unchanged in stories, RAID, design, deploy plan and readiness.
- RAID R-1..R-3 are exactly the three roadmap risk rows (which had `[CONFIRM: R-n once the RAID log exists]`).
- US-1..6 and AC-1..10 carry from stories into the test plan, with the right mapping (AC-1→TC-10, AC-2→TC-9, AC-9→TC-8/TC-22, ...).
- FM-1..7 and T-1..10 carry from design into tests, threat model, deploy plan and readiness. The test plan's FM→TC map is right (FM-1→TC-23, FM-2→TC-24, FM-3→TC-25, FM-4→TC-26, FM-5→TC-5, FM-6→TC-3).
- TM-1..13, PD-1..4, TC-18..22/27 are referenced correctly in deploy and readiness.
- The PR plan uses TC-9/10/11 correctly for the CRI query.

**Breaks:**

1. **Design lost US-n, M-n and EV-n.** The design header says "US-n: [CONFIRM: US-n from pmt/slice-mvp-and-stories]" and every task's `Serves` carries `US-n: [CONFIRM: US-n]`. It also says "analytics events are [CONFIRM: EV-n ...]" and "[CONFIRM: M-n]". All of these exist upstream (US-1..6, M-1/M-2, EV-1/EV-2), so the design apparently never received stories or instrumentation, though the chain order says it should. Result: T-n never maps to US-n, and EV-1/EV-2 have no task (the design's own rule says "Every change has a task (emitted event)").
2. **Stories lost M-1.** "Success metric: [CONFIRM: M-n] (the PRD names none)", and "The PRD names no success metric yet", though `pmt-define-success-metrics` mints M-1/M-2. Metrics were upstream of stories.
3. **PRD handoff cites `[CONFIRM: M-n]`/`[CONFIRM: MS-n]`.** The PRD precedes metrics and roadmap, so this is expected, but nobody went back to fill it. The PRD still reads as unfinished at the end of the chain.
4. **DEP-n meaning drifts.** The roadmap defines DEP-1 as the CRI query ("depends on a CRI mechanism"). The stories and design then also build that mechanism as US-1/T-1. The PR plan says "T-1 depends only on DEP-1", which means T-1 depends on itself. DEP-1/DEP-2 are the requirement being built, not an external dependency; the design reviewer's finding 3 only half-diagnoses it.
5. **SLI-n vs SLO-n.** The design says `[CONFIRM: SLI-n from sre/define-slos-and-error-budgets]`; the deploy plan and readiness say `[CONFIRM: SLO-n ...]`. One of them is wrong. If the SRE skill mints SLI-n, deploy plan and readiness drift.
6. **MS-1 dropped in readiness.** The Handoff and the "milestones at risk" list carry MS-2..MS-5 but not MS-1, though DEP-1 (MS-1's dependency) is shown as blocking. No reason is given.
7. **Review finding 2 (test-setup, as told).** "DEP-n not in the input" is a consequence of the review not getting the roadmap; I do not count it against the kit.
8. **Decision record** carries only REQ-1/3/4, FM-1..4, T-1/3/6; no US-n, M-n or MS-n. It is a one-line restatement, so little to connect.
9. **Test plan** notes US-5 serves no REQ (a break that originates in the PRD: G-2 has no REQ). Good honesty, but G-2/EC-1 was never repaired upstream: the PRD gap flowed through five artifacts.

## 5. Kit defects (skill instructions clearly caused the bad result)

1. **sde/technical-design-and-breakdown, step 0 "Redact first" is unconditional.** The design, the threat model and (via its own redaction rule) other skills add a Q-1 "please confirm no customer data, credentials, internal hostnames" even when the input says "public project text, no personal data". The design review then treats that Q-1 as an unsourced assertion (finding 16), compounding it. Fix: skip when the input declares itself public, or only ask when a paste is code/config.
2. **sec/privacy-review has no "no personal data" exit.** It builds a full inventory, lawful basis, deletion and retention path for CPU and memory integers. A real team would stop at "no personal data, N/A". The skill never lets the model say so without proof, so it fills 89 blanks. Fix: add a short-form path when data elements are non-personal by their nature.
3. **tpm/program-roadmap-and-deps mints DEP-n from requirements.** The skill says the page "owns the MS-n and DEP-n IDs", and the model made DEP-1/2/3 out of REQ-4/REQ-3/G-2, i.e. its own work items. The skill should require a DEP to name a team outside the owning team, otherwise DEPs duplicate US/T and cause break 4.
4. **pmt/define-success-metrics forces a north-star ratio even when the PRD has none.** M-1 is "changes applied without restart / changes applied", which restates the requirement. For infrastructure features with no adoption data, the skill should allow "no product metric; use engineering metrics only", or at least not mint M-1 and a guardrail row full of blanks. It also names "latency, error rate" engineering guardrails with no source.
5. **dat/instrumentation-and-dashboard-spec has no off-ramp** for features measured by system metrics or status, not analytics events. EV-1/EV-2/DB-1 are specified only to say "needs emitting".
6. **sde/deploy-plan-and-release hard-codes a percentage-flag ladder.** The skill's template (flag 0% → canary % → full) and "flag ledger" assume a flag platform; the input names none, so every cell is a blank. For a feature-gated open-source project, the skill should accept "release stages = gate default per release".
7. **sde/record-decision records the goal, not a decision.** With no alternative in the input, the skill produced "change in place instead of recreating", which is the problem statement. The skill's own text allows "pending: the user decides" when the decision is open; it did not use it, and the single alternative is the status quo.
8. **sde/technical-design-and-breakdown requires "design grounded in pasted code"** and paths from code, and the input had none. It therefore refuses to design (no API, no state, no conditions), though the PRD gave enough to propose a shape. This is the intended no-invention rule, but it produces a design with no design. It should allow labelled proposals ("Proposal, not read from code") so the reviewer has something to review.
9. **tpm/release-readiness-check and deploy plan duplicate each other** (the readiness doc's Monitoring rows repeat every FM and M row from the deploy plan, and its Verification table repeats the smoke checks). Not wrong, but it makes a 16 KB doc that adds only the NO-GO line. Skill-level, not model.

Model slips (not kit defects): review finding 16; the stories' "PRD names no metric" while M-1 existed; the "you stated" attributions in instrumentation and readiness; MS-1 omitted in readiness.

## Overall verdict (5 lines)

1. 0.1.3 behaves as designed on thin real material: it invents nothing, traces IDs well (REQ, AC, FM, T, TC, TM all carry correctly), and the design review, PRD, stories and test plan are close to usable.
2. It does not do any design work: it never reaches the subresource, the allocated/desired/actual model, the conditions or the feature gates, so a SIG-Node team would still have to design the feature themselves, and the chain contributes a checklist, not a design.
3. 40-50% of the 149 KB is blanks repeated across ten documents, and three artifacts (privacy review, instrumentation spec, deploy plan) are wrong-shaped for an open-source feature-gated project.
4. Fix before the next run: the unconditional redaction Q-1, a no-personal-data path in privacy, DEP-n only for outside teams, proposals-allowed in design, and wiring US-n/M-n/EV-n into the design.
5. Net: useful for a team that already has the facts and wants structure and traceability; for a team starting from a KEP motivation section it saves little and reads as a questionnaire.
