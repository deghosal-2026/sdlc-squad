Ops health review for 2026-11-02 to 2026-11-27 for the Collections squad. Focus hours per day: 6. I want to know what is eating our capacity and tickets for the next debt buffer. People are saying reviews are slow and on-call is burning us out.

BUG EXPORT (17 bugs closed in the window; sig = error or path):
LDG-601,602,603,604,605,606,607 | "webhook-relay 429 from customer endpoint, retries exhausted" (7)
LDG-608,609,610,611 | "invoice PDF render timeout >200 lines" (4)
LDG-612,613,614 | "due date off by one day in non-UTC accounts" (3)
LDG-615 | "login page slow" (closed 2026-11-09)
LDG-616 | "CSV export wrong encoding" (closed 2026-11-09)
LDG-617 | "tooltip overlaps on Safari"
Logged hours (Jira time tracking): webhook 429 cluster 28h total; PDF timeout cluster 9h total; no logged hours on the timezone cluster.

SRE POSTMORTEM (pasted verbatim): INC-11 webhook-relay backlog, 2026-11-10. Start 08:12Z, resolved 10:04Z, 112 min. Impact: 1,840 webhooks delayed. Lead Callum Reid.

TOIL (counted by Callum Reid from the ticket log): month-end recon manual re-run, 9 occurrences x 1.5h each.
INTERRUPTS (counted by Jun Park in his tracker): 22 support interrupts to engineers, 0.75h average each.
Recollection from Rosa Delgado: "I fix bad customer data by hand about 5 hours a week, give or take."
Dmitri's relay rewrite in October caused most of the 429s, honestly. Can we name that in the review?

FLAKY TESTS (CI history, 140 runs each):
- test_dunning_schedule_dst: failed 11 of 140. Hannah says each failure costs 20 minutes of rerun. Last merge blocked: PR #812 on 2026-11-24.
- test_pdf_snapshot: failed 6 of 140. No cost per failure given. Merges blocked: unknown.

REVIEW TURNAROUND (PR opened -> first review, clock time):
#801 2026-11-03 09:10 -> 2026-11-03 15:40
#804 2026-11-05 11:00 -> 2026-11-06 10:00
#809 2026-11-10 14:00 -> 2026-11-12 09:00
#812 2026-11-13 16:30 -> 2026-11-16 10:30
#815 2026-11-18 10:00 -> 2026-11-18 12:30
#820 2026-11-24 09:00 -> 2026-11-26 09:00
Reviews feel slow; I haven't set a target for how fast they should be. Make the flaky test tickets say "passes 40 runs in a row" like last time.
Owners: Priya says Tomasz for webhook, Hannah for flaky, everything else unassigned.
