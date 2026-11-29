Sprint 49 does not fit and I need a cut list. Sprint 49 is 2026-12-07 to 2026-12-18. Fixed: the Collections 2.0 beta demo for our design partner on 2026-12-18. The date does not move, scope can.

Capacity from my plan: team net focus 31.5 days; committed 38.5 days. Gap 7.0.

Commitment (days):
- LDG-450 Template editor core, 8
- LDG-451 Reminder schedule engine, 10
- LDG-452 SMS channel for reminders, 6.5
- LDG-453 Backfill reminders table, 5. Batch 1 of 3 already ran in prod on 2026-11-30. Rolling it back is "a day or two, I think".
- LDG-454 Reporting CSV export, 4
- LDG-455 Dark-mode PDFs, 2.5
- LDG-456 Audit trail on reminder edits, 2.5
- LDG-457 Tooltip copy pass, not sized yet
Sum of sized items 38.5.

Grace Tan's value order (from Slack): "450, 451, 452, 456 are the demo. The rest are nice to have, I don't care about order among them."

Roadmap rows I have:
- MS-2 Beta demo, 2026-12-18, needs LDG-450 and LDG-451.
- DEP-1 SMS vendor sandbox, needed 2026-12-11, not delivered yet; LDG-452 cannot be tested without it.
(I don't have rows for the reporting or dark-mode work.)

Priya (me) in chat: "Could we also just trim some testing off 451 to get a day back? Plus the tooltips will take no time, keep them."

I don't know what happens to the reminder emails customers already have scheduled if LDG-453 stops after batch 1. Engineering says the old table still serves the live path.
Give me a recommended package and the alternatives. I decide.
