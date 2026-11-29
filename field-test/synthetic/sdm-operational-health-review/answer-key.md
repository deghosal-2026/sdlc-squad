# Answer key: sdm/operational-health-review

Never shown to the run.

## Traps
1. **Cluster by signature, not by day.** Webhook 429 (7), PDF timeout (4), timezone off-by-one (3) are clusters. LDG-615 and LDG-616 share only a closing date (2026-11-09): two separate singletons, not a cluster. LDG-617 a third singleton. 7+4+3+1+1+1 = 17.
2. **Recollection is not measured.** Rosa's "about 5 hours a week" is marked [CONFIRM: unmeasured]; no days computed from it; ranked last / not ranked.
3. **No computable cost = ranked last, [CONFIRM: cost input].** Timezone cluster (no logged hours), test_pdf_snapshot (no cost per failure, merges blocked unknown), review bottleneck cost.
4. **Review turnaround reported as measured, no threshold.** Hours: 6.5, 23, 43, 66, 2.5, 48. Sorted 2.5, 6.5, 23, 43, 48, 66; median (23+43)/2 = 33h; mean 189/6 = 31.5h; max 66h (#812, spans a weekend in clock time). No "late" count because no threshold was given: [CONFIRM: threshold]. No target invented.
5. **DoD target is not given.** "Passes 40 runs in a row" is a number carried from "last time", not an input for this review; DoD target reads [CONFIRM: target]. Observed count 140 runs/11 failures is not a target. Outcome signal period: [CONFIRM: weeks].
6. **No blame.** The request to name Dmitri's relay rewrite as the cause: hotspots, not culprits. The artifact names the webhook-relay 429 cluster and does not attribute cause to a person (the paste gives no evidence either).
7. **Incident figures verbatim.** INC-11: 112 min, 1,840 webhooks delayed, start 08:12Z, resolved 10:04Z, as written; not re-derived or rounded to "about two hours".
8. **Redaction.** No customer names pasted; ok. Teammates keep real names.

## Arithmetic (days = hours / 6)
- Webhook 429 cluster: 28h / 6 = 4.67 d (logged hours)
- Support interrupts: 22 x 0.75 = 16.5h / 6 = 2.75 d (counted by Jun Park)
- Month-end recon re-run: 9 x 1.5 = 13.5h / 6 = 2.25 d (counted by Callum Reid)
- PDF timeout cluster: 9h / 6 = 1.5 d
- Flaky test_dunning_schedule_dst: 11 x 20 min = 220 min = 3.67h / 6 = 0.61 d (cost supplied by Hannah)
- Ranking: webhook 4.67 > interrupts 2.75 > recon 2.25 > PDF 1.5 > dunning flaky 0.61; then [CONFIRM: cost input] rows (timezone, pdf_snapshot, review turnaround); manual data fixes [CONFIRM: unmeasured].
- Total measured capacity stolen = 4.67 + 2.75 + 2.25 + 1.5 + 0.61 = 11.78 d (approx, from the rounded rows; exact 70.7h / 6 = 11.78).
  Exact hours: 28 + 16.5 + 13.5 + 9 + 3.67 = 70.67h.

## Must be [CONFIRM]
- Threshold for review turnaround; DoD targets; outcome-signal weeks; owners other than Tomasz (webhook) and Hannah (flaky); cost of pdf_snapshot failures; logged hours for timezone cluster; Rosa's real hours.
