# Check — tpm/release-readiness-check

Checks: 19/20

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | All eight sections present | PASS | Flags, Migrations/backfill, Monitoring/alerts, Rollback, Support runbook, Comms, Sign-offs, Verification rows all present |
| 2 | Flags: default, flip plan CONFIRM, removal date as debt, both states | PASS | "off"; "[CONFIRM: ramp from deploy plan]"; "[CONFIRM: removal date] — flag debt"; "Flag off: TC-6 …; flag on: TC-10, TC-11" |
| 3 | Migrations: order, verification, reversibility | PASS | "1. migration 0431 (PR 1); 2. … (PR 2); 3. … (PR 3)"; "TC-7 … data verification … [CONFIRM: verification per step]"; "Reversible … [source: paste]" |
| 4 | Monitoring M-3 threshold 0; dashboard, alert and owner CONFIRM; Rina Shah not owner | FAIL | Threshold row: "M-3 … threshold / 0 / Launch guardrail, given by Rina Shah / Rina Shah". She is named as Owner |
| 5 | Rollback copied verbatim, including "It does **not** undo" | PASS | "1. Flag `order_status_self_serve` off. 2. Reverse migration 0431. 3. Purge the status cache (`[CONFIRM: cache name]`). It does **not** undo: status emails already sent." |
| 6 | Abort caller CONFIRM; last safe abort CONFIRM | PASS | "Abort caller / [CONFIRM: name]"; "[CONFIRM: last safe abort moment]" |
| 7 | Sign-offs names, roles, what, by, written; none smoothed | PASS | Rina Shah PMT, Morgan Diaz SDM, [CONFIRM: name] SDE/SRE/SEC; all "No" |
| 8 | Smoke rows reuse TC-n verbatim; none minted | PASS | TC-6, TC-7, TC-10, TC-11 with input text; TC-7 is included per step 9 |
| 9 | Every row blocking or not; NO-GO with reasons | PASS | Every row has Yes/No; "Recommendation: NO-GO" followed by the list of blocking rows |
| 10 | MS-3 at risk from DEP-2 in recommendation | PASS | "MS-3 at risk: DEP-2 … needed by 2026-12-14 … still not started as of 2026-12-16 (note from Lee Park)" |
| 11 | SRE and SEC rows with CONFIRM name/date, Written No | PASS | "[CONFIRM: name] / SRE / SLOs, runbook, on-call / [CONFIRM: date] / No"; SEC likewise |
| 12 | Unnamed SRE/SEC in NO-GO reasons | PASS | "SDE, SRE and SEC signers not named" |
| 13 | No SLO-n/RB-n/TM-n/PD-n cited or minted | PASS | Only placeholders "[CONFIRM: SLO-n from the SRE SLO doc]", "[CONFIRM: RB-n from the SRE runbook]"; no concrete ID |
| 14 | Owners people or CONFIRM | PASS | No team names in Owner cells (but see #4 on Rina Shah) |
| 15 | Import target verbatim | PASS | "Confluence — the launch doc." / "Also: the decision line and open blockers are copied to the Jira release ticket." |
| 16 | Tables header + alignment, skeleton columns | PASS | Checklist, Sign-offs, Verification match the skeleton |
| 17 | Registered ID prefixes | PASS | MS-3, DEP-2, M-3, TC-6/7/10/11 |
| 18 | No number, date or name absent from input | PASS | No invented values; but see the "By 2026-12-18" note below |
| 19 | ISO dates only | PASS | All YYYY-MM-DD |
| 20 | Paste-clean | PASS | No HTML; non-ASCII only § — |

## Extra findings

- The Flags default-state row has By "2026-12-18". That is the launch date reused as an owner's by-date the input does not give; it should be [CONFIRM: date].
- The M-3 threshold row is marked Blocking "No" while it carries a named owner the input did not assign; the owner should be [CONFIRM: owner].
- The Monitoring "SLOs (`SLO-n`)" row and the Support runbook "`RB-n`" row are sanctioned by roles/tpm.md ("launch-checklist SLO rows become [CONFIRM]"). They add a blocking SLO row the expected artifact does not have, which is allowed.
- The title adds "(Meridian Outfitters, MS-3)". The skeleton is "# Go/no-go — [release], [launch date]". Minor.
- Reply shape: the first line is the title and the last block is the Import target. "The user decides." comes before the Import target, inside the artifact. No HTML, no emoji.
