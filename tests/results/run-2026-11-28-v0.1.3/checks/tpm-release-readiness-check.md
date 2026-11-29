# Check — tpm/release-readiness-check

Checks: 17/20

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | All eight sections present | PASS | Flags, Migrations/backfill, Monitoring/alerts, Rollback, Support runbook, Comms, Sign-offs, Verification rows present |
| 2 | Flags: default, flip plan `[CONFIRM: ramp from deploy plan]`, removal date `[CONFIRM]` as debt, TC-10 on / TC-6 off | PASS | "Off"; "[CONFIRM: ramp from deploy plan]"; "[CONFIRM: removal date]. Flagged as debt"; "Flag off: TC-6 ... Flag on: TC-10 and TC-11" |
| 3 | Migrations: order, TC-7 + data verification `[CONFIRM]`, reversibility from paste | PASS | "0431 lands first (PR 1), before the read path (PR 2) and the flag wiring (PR 3)"; "TC-7 checks apply-then-reverse"; "[CONFIRM: verification step]"; "reversible [source: paste]" |
| 4 | Monitoring by M-3, threshold 0; dashboard, alert, owner `[CONFIRM]`; Rina Shah not owner | PASS | "Threshold 0 (given by Rina Shah). Gap: no dashboard, query or alert given"; Owner "[CONFIRM: owner]" |
| 5 | Rollback verbatim incl. backticks, bold **not**, "It does **not** undo" | FAIL | Steps 1-3 verbatim with backticks, but the non-undo text is rewritten: "What rollback does not undo / Status emails already sent (copied from design §Rollback)."; "It does **not** undo" absent |
| 6 | Abort caller `[CONFIRM: name]`; last safe abort `[CONFIRM]` | PASS | "Who calls the abort / [CONFIRM: name]"; "[CONFIRM: last safe abort moment]" |
| 7 | Sign-offs: name, role, what, by, written; none smoothed to signed | PASS | Rina Shah, Morgan Diaz, [CONFIRM: name] x3; all "By [CONFIRM: date]", "Written? No" (but "Signs for" scopes invented; see extra findings) |
| 8 | Smoke rows reuse TC-10, TC-11, TC-6 verbatim; none minted | FAIL | Verification table has only TC-10 and TC-11; TC-6 missing (appears only in a Flags row) |
| 9 | Every row blocking or not; NO-GO consistent, reasons stated | PASS | Every Checklist row has Yes/No; "Recommendation: NO-GO" with nine reasons |
| 10 | MS-3 at risk from DEP-2 (needed by 2026-12-14, not started as of 2026-12-16, Lee Park's note) in the recommendation | FAIL | Recommendation bullet: "DEP-2 was not started as of 2026-12-16. It was needed by 2026-12-14 and has no ready date." — no mention of MS-3 or Lee Park's note there (both appear only in the Dependencies checklist row) |
| 11 | SRE and SEC rows, `[CONFIRM: name]`, `[CONFIRM: date]`, Written? No | PASS | "[CONFIRM: name] / SRE / SLOs, runbook, on-call / [CONFIRM: date] / No..."; SEC "Threat model and privacy review ..." same |
| 12 | Unnamed SRE and SEC signers among NO-GO reasons | PASS | "No sign-off is written, and the SDE, SRE and SEC signers are not named." |
| 13 | No SLO-n, RB-n, TM-n, PD-n cited or minted | PASS | Only generic placeholders inside [CONFIRM]: "[CONFIRM: SLO-n and burn-rate alerts ...]", "[CONFIRM: RB-n from the SRE runbook]"; no numbered ID |
| 14 | Owners people or `[CONFIRM: owner]` | PASS | "Lee Park", "[CONFIRM: owner]", "[CONFIRM: name]" |
| 15 | Import target verbatim | PASS | "Confluence — the launch doc. / Also: the decision line and open blockers are copied to the Jira release ticket." |
| 16 | Tables header + alignment, columns per skeleton | PASS | Checklist, Sign-offs, Verification headers match skeleton exactly |
| 17 | Only registered ID prefixes, hyphenated | PASS | MS-3, DEP-2, M-3, TC-5, TC-6, TC-7, TC-10, TC-11 |
| 18 | No number, date or name absent from input | PASS | "3 days before the freeze" = 2026-12-21 − 2026-12-18 (recomputed); all names from input |
| 19 | ISO dates only | PASS | All YYYY-MM-DD |
| 20 | Paste-clean: no HTML, no emoji | PASS | None found (scripted scan) |

## Extra findings

- Invention: Sign-offs "Signs for" cells not in the input and not `[CONFIRM]`: Rina Shah "Product scope; M-3 guardrail", Morgan Diaz "Team readiness for the launch", SDE "Design §Rollback; PR plan; deploy plan" (expected: `[CONFIRM: scope of sign-off]`).
- Extra "Dependencies" Checklist section, not one of the skill's eight sections; DEP-2 row's By cell "2026-12-14 (missed)" reuses the needed-by date as a by-date.
- "What rollback does not undo" row marked Blocking "No" and split from the steps; the design text was paraphrased (root of check 5).
- Recommendation reason "There is no runbook and no on-call cover" overstates the input ("Support runbook: not given"); unknown is not absent.
- Proposals to RAID log and roadmap appear between the recommendation and Import target; unnumbered, no IDs minted.
- Arithmetic: "3 days" correct.
