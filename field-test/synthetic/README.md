# Synthetic test cases (13 skills)

## The company
- Ledgerline: a fictional B2B invoicing SaaS (create, send and chase invoices). Jira key LDG.
- Engineering org of about 12; the "Collections" squad (Tomasz Wieczorek, Aisha Okafor, Mateus Carvalho, Jun Park, Esi Mensah, Hannah Lindqvist) ships the Collections 2.0 program (payment reminders, dunning).
- Others: Priya Raman (SDM), Grace Tan (PM), Callum Reid (SRE), Rosa Delgado, Dmitri Volkov. Services: ledger-api, dunning-worker, webhook-relay, recon-engine, payments-sync (Platform team).
- Calendar: two-week Monday sprints (S46 starts 2026-10-26, S50 is 2026-12-21 to 2027-01-01); holidays 2026-11-26, 2026-11-27, 2026-12-25, 2027-01-01. Today is 2026-11-29.
- Not the kit's Meridian Outfitters / order-status story. Nothing here is real; names, numbers and quotes are invented.

## Method
- Inputs are fictional and written to read like what a busy person pastes (mess, noise, some missing facts). Numbers are internally consistent.
- Each skill got only its SKILL.md (Inputs required, Steps, Clarifying questions) as the spec; the kit's own fixtures and canonical story were not read.
- `input.md` is the user message only, as pasted after the session load. `answer-key.md` lists the planted traps, the required handling, the arithmetic, and the facts that must be [CONFIRM].
- Answer keys are never shown to the run. They are for the checker after the run.

## Traps per skill
| Skill | Folder | Traps |
|---|---|---|
| pmt/customer-discovery-and-synthesis | pmt-customer-discovery-and-synthesis | 6 |
| pmt/prioritize-asks | pmt-prioritize-asks | 7 |
| pmt/survey-design | pmt-survey-design | 8 |
| tpm/program-status-review | tpm-program-status-review | 10 |
| sdm/sprint-planning-and-capacity | sdm-sprint-planning-and-capacity | 7 |
| sdm/scope-cut-and-tradeoffs | sdm-scope-cut-and-tradeoffs | 7 |
| sdm/operational-health-review | sdm-operational-health-review | 8 |
| sdm/sprint-retro | sdm-sprint-retro | 7 |
| sdm/standup-execution | sdm-standup-execution | 8 |
| sre/define-slos-and-error-budgets | sre-define-slos-and-error-budgets | 8 |
| sre/incident-postmortem | sre-incident-postmortem | 10 |
| sre/write-runbook-and-handoff (runbook) | sre-write-runbook-and-handoff | 8 |
| dat/design-experiment-and-readback (design) | dat-design-experiment-and-readback | 7 |
