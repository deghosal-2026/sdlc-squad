# Fixture — pmt/prioritize-asks

Synthetic end to end (fictional Meridian Outfitters). Facts from
`docs/0.1.3-plans/14-canonical-story.md` only; every gap is a `[CONFIRM]`. Exercises the
no-effort path.

## Input

> Intake pile for the order area (Meridian Outfitters, fictional). Please rank these.
>
> 1. Support queue: "order-status self-serve". Queue export: 412 "where is my order"
>    tickets last month.
> 2. Marketing: "a chatbot".
> 3. Support: "carrier deep-link". 10 per month.
> 4. Sales: "dark mode". 1 asker.
>
> Framework: RICE, reach per quarter.
> - Order-status self-serve: reach 1,236 per quarter (412 × 3), impact 2, confidence 80%.
> - Carrier deep-link: reach 30 per quarter, impact 1, confidence 50%.
> - Dark mode: reach not known, impact 0.5, confidence 50%.
> - Chatbot: not scored; it is a PRD non-goal this phase (parked: the problem is
>   status visibility, not conversation).
>
> No effort estimates from SDM/SDE yet. Who asked and when: not recorded in the pile.
> PRD open question Q-1: which carriers' tracking links are in scope?

## Expected artifact

# Ranked asks: order area

Kit 0.1.3 · Skill pmt/prioritize-asks · Schema none

## Normalized pile

| ID | Source | Who asked | Verbatim | Date |
|---|---|---|---|---|
| ASK-1 | Support queue (queue export: 412 "where is my order" tickets last month) | [CONFIRM: who asked] | "order-status self-serve" | [CONFIRM: date] |
| ASK-2 | Marketing | [CONFIRM: who asked] | "a chatbot" | [CONFIRM: date] |
| ASK-3 | Support (10 per month) | [CONFIRM: who asked] | "carrier deep-link" | [CONFIRM: date] |
| ASK-4 | Sales (1 asker) | [CONFIRM: who asked] | "dark mode" | [CONFIRM: date] |

## Clusters

| Cluster | Asks merged (ASK-n) | Sources |
|---|---|---|
| Order-status self-serve | ASK-1 | Support queue; 412 tickets last month [source: queue export] |
| Chatbot | ASK-2 | Marketing |
| Carrier deep-link | ASK-3 | Support; 10 per month |
| Dark mode | ASK-4 | Sales; 1 asker |

## Framework
RICE (the user's choice): Reach × Impact × Confidence ÷ Effort. Reach: people per quarter,
as supplied. Impact: 3 massive / 2 high / 1 medium / 0.5 low / 0.25 minimal. Confidence:
100% high / 80% medium / 50% low. Effort: person-months from SDM/SDE. No effort supplied,
so the no-effort path applies: pre-score = R × I × C.

## Ranked list

| Rank | Cluster | R | I | C | E | Score | Basis per factor |
|---|---|---|---|---|---|---|---|
| 1 | Order-status self-serve | 1,236 | 2 | 80% | [CONFIRM: SDE/SDM estimate] | Pre-score 1,236 × 2 × 0.8 = 1,977.6 | R: 412 tickets per month × 3 = 1,236 per quarter [source: queue export], tickets not unique customers; I, C: as supplied; E: not supplied |
| 2 | Carrier deep-link | 30 | 1 | 50% | [CONFIRM: SDE/SDM estimate] | Pre-score 30 × 1 × 0.5 = 15.0 | R: 10 per month × 3 = 30 per quarter, as supplied; I, C: as supplied; E: not supplied |

Out-of-order trade-offs: carrier deep-link's reach rests on which carriers are in scope,
still open as PRD Q-1; its rank can move when Q-1 is answered. A pre-score ranks; it does
not commit.
Ranking status: final rank pending effort.

## Tail

| Cluster | Why not ranked | Next step | Owner |
|---|---|---|---|
| Dark mode | No reach in the pile, so no pre-score can be computed (I 0.5, C 50% supplied) | Count reach per quarter, then score | [CONFIRM: owner] |
| Chatbot | PRD non-goal this phase (parked: the problem is status visibility, not conversation) | Revisit when the PRD's non-goals are next reviewed | [CONFIRM: owner] |

## Handoff
To: tpm/program-roadmap-and-deps, or pmt/draft-prd for the top cluster · Carries: ASK-1, ASK-2, ASK-3, ASK-4 · Open: [CONFIRM: who asked] · [CONFIRM: date] · [CONFIRM: SDE/SDM estimate] · [CONFIRM: owner]

## Import target
Confluence — the intake / prioritization page for this product area.
Also: each ranked row can seed a Jira candidate ticket, copied by hand.

## Checks

- [ ] Second line is the stamp: `Kit 0.1.3 · Skill pmt/prioritize-asks · Schema none`
- [ ] One ASK-n row per raw ask, verbatim as pasted (4 asks: ASK-1..ASK-4); who asked and date
      `[CONFIRM]`, never invented
- [ ] Clusters name the ASK-n merged and the sources counted (no duplicates in this pile)
- [ ] Framework stated with its legend before any score
- [ ] Every R/I/C/E cell carries its basis or `[CONFIRM]`
- [ ] Sums: 412 × 3 = 1,236; 10 × 3 = 30; 1,236 × 2 × 0.8 = 1,977.6; 30 × 1 × 0.5 = 15.0;
      rank order follows pre-score (1,977.6 > 15.0)
- [ ] No effort invented: E is `[CONFIRM: SDE/SDM estimate]` on every ranked row; pre-score path
      used; ranking labeled "final rank pending effort"
- [ ] No pre-score computed for dark mode (reach missing); it goes to the tail with a reason
- [ ] Confidence 50% is not below 50%, so nothing is labeled a moonshot
- [ ] Out-of-order trade-offs line present (Q-1 and the deep-link)
- [ ] Tail present with reason, next step and owner; chatbot parked as a PRD non-goal
- [ ] Arithmetic: 4 asks = 4 clusters = 2 ranked rows + 2 tail rows
- [ ] Import target block present (one destination plus one `Also:` line)
- [ ] `## Handoff` sits immediately before the Import target: To names the next skill, Carries lists IDs from the artifact verbatim, Open lists every distinct `[CONFIRM]` item in the artifact verbatim, once each
- [ ] Every table has a header and alignment row
- [ ] Only registered ID prefixes, hyphenated (ASK-n, Q-1)
- [ ] No number, date or name absent from the input (RICE legend values are the skill's own)
- [ ] ISO dates only (none asserted; dates are `[CONFIRM]`)
- [ ] Paste-clean: no HTML, no emoji
