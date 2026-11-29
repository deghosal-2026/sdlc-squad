# Fixture — uxd/plan-usability-test

Synthetic end to end (fictional Meridian Outfitters). Facts from
`docs/0.1.3-plans/14-canonical-story.md` only, including its *UX evidence (UXD)* section;
every gap is a `[CONFIRM]`. One run: **the plan run**. No read-back fixture yet. This
fixture's expected artifact is the source of UT-1 to UT-4; FL-n and ST-n come from
`tests/uxd/design-flows-and-specs/fixture.md`.

## Input

> Run: plan. Meridian Outfitters is a fictional online outdoor-gear retailer.
> Plan owner: Priya Nair (UXD). Last updated: 2026-12-02.
>
> Decision: whether FL-1 and FL-2 ship as specified or change before MS-3.
>
> From the flow spec (Priya Nair, 2026-12-02):
> - FL-1 Customer opens the status link in the guest email while logged out; ends at ST-2
>   (state and eta shown), or ST-4 when the link is not recognised.
> - FL-2 Customer opens the status link for an order older than the archive window; ends at
>   ST-3 (the "archived" message).
>
> Method: moderated, remote, on a clickable prototype of the guest status page. 30 minutes
> per session. Sessions 2026-12-08 to 2026-12-09. Read-back due 2026-12-10.
> Moderator: me. Observers: Rina Shah (PMT) and someone from DAT, not named yet.
>
> Participants: 5, customers who raised a "where is my order" ticket in the last 30 days,
> and not anyone from the 2026-11-16 to 2026-11-20 interviews. Recruiter not named yet.
>
> Tasks:
> 1. From the email link, find out whether your order has shipped.
> 2. Find out when it will arrive.
> 3. Open the link for an older order and say what you would do next.
> 4. Say whether you would trust this page, and why.
>
> Success: task 1, they state the order's state with no login and no help; task 2, they
> state the eta; task 3, they say the order is archived; task 4 is a probe, recorded as
> verbatims, no pass or fail. Pass thresholds: not set.
> Why task 4: the survey open end "looks like a phish" came up 3 times.
> Consent and recording terms: not supplied. Severity scale: not supplied.

## Expected artifact

# Usability test plan — Order-status self-serve: guest status page

Kit 0.1.3 · Skill uxd/plan-usability-test · Schema usability-test@0.1.3

> Status: Draft · Owner: Priya Nair · Last updated: 2026-12-02 · Run: plan ·
> Tests: FL-1, FL-2 (ST-2, ST-3)

## Objective & decision
Decide whether FL-1 and FL-2 ship as specified or change before MS-3.

## Method & logistics
| Item | Value | Source |
|---|---|---|
| Method | Moderated, remote | Input |
| Prototype / build | Clickable prototype of the guest status page | Input |
| Session length | 30 minutes | Input |
| Session dates | 2026-12-08 to 2026-12-09 | Input |
| Moderator | Priya Nair | Input |
| Observers | Rina Shah (PMT); DAT [CONFIRM: name] | Input |
| Consent & recording | [CONFIRM: consent terms] | Not supplied |
| Read-back due | 2026-12-10 | Input |

## Participants
| Criterion | Value | Source |
|---|---|---|
| Number | 5 | Input |
| Include | Customers who raised a "where is my order" ticket in the last 30 days | Input |
| Exclude | Anyone interviewed 2026-11-16 to 2026-11-20 | Input |
| Recruiter | [CONFIRM: recruiter] | Not supplied |

Participants are numbered P-1 to P-5 in the read-back only; no names.

## Tasks
| ID | Scenario (as read to the participant) | Tests | Success criterion (observable) | Pass threshold |
|---|---|---|---|---|
| UT-1 | From the email link, find out whether your order has shipped. | FL-1, ST-2 | The participant states the order's state with no login and no help | [CONFIRM: pass threshold] |
| UT-2 | Find out when it will arrive. | FL-1, ST-2 | The participant states the eta | [CONFIRM: pass threshold] |
| UT-3 | Open the link for an older order and say what you would do next. | FL-2, ST-3 | The participant says the order is archived | [CONFIRM: pass threshold] |
| UT-4 | Say whether you would trust this page, and why. | FL-1, ST-2 | Probe: recorded as verbatims, no pass or fail (survey open end "looks like a phish" × 3) | none — probe |

## Measures & severity scale
- Per task (UT-1 to UT-3): completed unaided, completed with help, or not completed; and
  verbatims. UT-4: verbatims only.
- Severity scale: not supplied [CONFIRM: severity scale]. Until it is, the read-back uses the
  kit's labels: Blocker (could not complete the task), Major (completed only with help or a
  workaround), Minor (completed, with hesitation or a stated concern).

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | What are the consent and recording terms for the sessions? | [CONFIRM: owner] | 2026-12-08 (first session) |
| Q-2 | What pass threshold applies to UT-1, UT-2 and UT-3? | [CONFIRM: owner] | 2026-12-08 (first session) |
| Q-3 | Who recruits the 5 participants? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | Which DAT observer attends? | [CONFIRM: owner] | 2026-12-08 (first session) |

## Handoff
To: this skill's read-back run, with the session notes · Carries: UT-1, UT-2, UT-3, UT-4 · Open: [CONFIRM: name] · [CONFIRM: consent terms] · [CONFIRM: recruiter] · [CONFIRM: pass threshold] · [CONFIRM: severity scale] · [CONFIRM: owner] · [CONFIRM: date]

## Import target
Confluence — the research page for this initiative.

## Checks

- [ ] Second line is the stamp: `Kit 0.1.3 · Skill uxd/plan-usability-test · Schema usability-test@0.1.3`
- [ ] All plan-run schema sections present, in schema order: header, Objective & decision,
      Method & logistics, Participants, Tasks, Measures & severity scale, Open questions,
      Import target
- [ ] Header says Run: plan, Owner Priya Nair, Last updated 2026-12-02, Tests FL-1 and FL-2
- [ ] One decision, as given in the input
- [ ] Method, length (30 minutes), dates (2026-12-08 to 2026-12-09), moderator and read-back
      due date (2026-12-10) come from the input; consent is `[CONFIRM: consent terms]`
- [ ] DAT observer is `[CONFIRM: name]`; recruiter is `[CONFIRM: recruiter]`
- [ ] Participants: 5, include and exclude criteria from the input; no participant named
- [ ] UT-1 to UT-4 are scenarios (a goal, never a control to press), each tied to an FL-n and
      ST-n from the input, not re-numbered
- [ ] Success criteria are the input's own; every pass threshold is `[CONFIRM: pass threshold]`
      except the UT-4 probe; no threshold proposed
- [ ] Severity scale is `[CONFIRM: severity scale]` with the kit's three labels as the default
- [ ] No read-back content: no P-n results, no counts, no UI-n
- [ ] Import target block present
- [ ] `## Handoff` sits immediately before the Import target: To names the next skill, Carries lists IDs from the artifact verbatim, Open lists every distinct `[CONFIRM]` item in the artifact verbatim, once each
- [ ] Every table has a header and alignment row
- [ ] Only registered ID prefixes, hyphenated (UT-1..UT-4, Q-1..Q-4, FL-1, FL-2, ST-2, ST-3,
      MS-3, P-1..P-5)
- [ ] No number, date or name absent from the input
- [ ] ISO dates only (2026-12-02, 2026-12-08, 2026-12-09, 2026-12-10, 2026-11-16, 2026-11-20)
- [ ] Paste-clean: no HTML, no emoji
