# Prompt book — UXD (UX / Product Designer)

**Load first (every session):** `sdlc-squad prompt --role uxd --skill <skill> | pbcopy`, then
paste once. By hand: `shared/system-conventions.md` → `shared/glossary-and-org.md`
(your `my-org.md` in place of the template glossary) → `roles/uxd.md` → the skill's
`SKILL.md` → its bound schema, if its frontmatter names one. Or paste the one bundle
`usage/bundles/uxd-<skill>.md` (pip users: bundles ship pre-built; `make bundles` is for clones).
**Redact personal data before pasting anything.** Every prompt below is a sample — swap in
your real facts; anything you leave out comes back as `[CONFIRM: ...]`, never invented.
The example company (Meridian Outfitters) and every fact here are fictional, taken from the
kit's canonical story ([`../docs/0.1.3-plans/14-canonical-story.md`](https://github.com/deghosal-2026/sdlc-squad/blob/main/docs/0.1.3-plans/14-canonical-story.md)).
Both UXD skills are `planned`: their last recorded run did not pass every check.

## 1. design-flows-and-specs — UX flow & interaction spec

**Paste with:** `skills/uxd/design-flows-and-specs/SKILL.md`

```
Write the flow spec for the guest status page. From the PRD: REQ-1 a customer can see an
order's status without logging in; REQ-2 no personal data is shown without
authentication; EC-1 an order older than the archive window shows an "archived" message
(window [CONFIRM: archive cutoff]). Stories: US-1, US-2, US-3. One screen this phase, the
guest status page, reached only from the status link in the guest email (MS-2). It shows
state and eta and nothing else. States: loading; status shown; archived; link not
recognised. Copy is not written yet. Accessibility I want: the state as text, never by
colour alone; keyboard access to every link and control; a screen reader announces the
state on load. Accessibility standard and level: [CONFIRM: accessibility standard] — do not
assume one. Owner: [CONFIRM: owner].

[PASTE: the accepted PRD + stories + the design's response fields]
```

**Import target:** Confluence — the design spec page for this initiative.

## 2a. plan-usability-test — plan run

**Paste with:** `skills/uxd/plan-usability-test/SKILL.md`

```
Plan run: write a usability test plan. Decision: whether FL-1 and FL-2 ship as specified
or change before MS-3. Method: moderated, remote, on a clickable prototype; 30 minutes per
session; sessions 2026-12-08 to 2026-12-09; read-back due 2026-12-10. Participants: 5
customers who raised a "where is my order" ticket in the last 30 days, excluding past
interviewees; recruiter [CONFIRM: recruiter]. Tasks: find whether the order has shipped;
find when it will arrive; open an older order's link and say what to do next; say whether
you would trust the page. Pass thresholds: [CONFIRM: pass threshold] — do not propose
them. Consent and recording terms: [CONFIRM: consent terms].

[PASTE: the flow spec's Flows and Screen & state inventory tables]
```

**Import target:** Confluence — the research page for this initiative.

## 2b. plan-usability-test — read-back run

**Paste with:** `skills/uxd/plan-usability-test/SKILL.md`

```
Read-back run: read back the session notes below against the plan's UT-1 to UT-4. Task
results as counts from the notes only; issues as UI-n with a severity from the plan's
scale and the verbatim evidence; proposed changes name the FL-n or ST-n they would change.
No percentages beyond the counts, no claim beyond these participants. Participants are
P-1 to P-n.

[PASTE: redacted session notes, one block per participant, with date and UT-n]
```

**Import target:** Confluence — the research page for this initiative.
