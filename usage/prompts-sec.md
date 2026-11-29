# Prompt book — SEC (Security & Privacy)

**Load first (every session):** `sdlc-squad prompt --role sec --skill <skill> | pbcopy`, then
paste once. By hand: `shared/system-conventions.md` → `shared/glossary-and-org.md`
(your `my-org.md` in place of the template glossary) → `roles/sec.md` → the skill's
`SKILL.md` → its bound schema, if its frontmatter names one. Or paste the one bundle
`usage/bundles/sec-<skill>.md` (pip users: bundles ship pre-built; `make bundles` is for clones).
**Redact personal data, secrets and tokens before pasting anything.** Paste field names and
schemas, never real records. Every prompt below is a sample — swap in your real facts;
anything you leave out comes back as `[CONFIRM: ...]`, never invented. The threat model
skill is built; `privacy-review` is `planned` (its last recorded run did not pass every check). The example paths are
synthetic and every fact here is fictional, taken from the kit's canonical story
([`../docs/0.1.3-plans/14-canonical-story.md`](https://github.com/deghosal-2026/sdlc-squad/blob/main/docs/0.1.3-plans/14-canonical-story.md)).

## 1. threat-model-and-security-review — threat model + security sign-off line

**Paste with:** `skills/sec/threat-model-and-security-review/SKILL.md`

```
Threat-model the attached order-status design. REQ-1: a customer can see an order's status
without logging in. REQ-2: no personal data is shown without authentication. Guardrail M-3:
personal data shown without authentication, threshold 0. Guests open
GET /status/{order_ref} from a link in the status email (DEP-2, Notifications); the
order_ref is in the link's path. The response is {state, eta} only. Checkout's status
events (DEP-1) feed get_status. The request log records the full path, client IP and user
agent. Auth on each entry point: guest route none (REQ-1), link verification
[CONFIRM: guest-access mechanism]; status email [CONFIRM: sender authentication]; status
events [CONFIRM: auth mechanism]. Request limit: [CONFIRM: limit] — do not propose one.
Map every TM-n to the design's T-n or FM-n verbatim, or raise it as a proposal; FM-n that
only detect go under Detection. Security reviewer: [CONFIRM: name]; no written sign-off yet.
Do not claim compliance.

[PASTE: the design (§Affected modules, §Failure modes, §Security & privacy, §Sub-tasks,
open questions) / auth and logging facts / survey open ends, redacted]
```

**Import target:** Confluence — the threat model page, a child of the design / RFC page.
Also: link this page from the design's §Security & privacy.

## 2. privacy-review — data inventory, exposure, logs and deletion

**Paste with:** `skills/sec/privacy-review/SKILL.md`

```
Review the personal data the order-status change touches. REQ-2: no personal data is shown
without authentication; guardrail M-3, threshold 0. Surfaces: the status page
GET /status/{order_ref} returns {state, eta}; the status email (Notifications) goes to the
email address on the order and carries the first name, the order_ref and the status link;
get_status reads the order record (name, email address, shipping address — we treat these
as personal data). Sinks: the request log (full path, client IP, user agent → shared log
store, retention unknown); the status cache ({state, eta} keyed by order_ref, expiry
[CONFIRM]); the status-read event (properties not final). Rollback does not undo status
emails already sent. Retention per sink: [CONFIRM: retention] — never assume a period.
Lawful basis and "is this personal data" for anything we did not classify: [CONFIRM: legal].
Privacy reviewer: [CONFIRM: name]; no written sign-off yet. Do not claim compliance.

[PASTE: the design (§Data model & contract, §Failure modes, §Sub-tasks, §Rollback) /
field lists per surface and sink / known retention and deletion facts]
```

**Import target:** Confluence — the privacy review page, a child of the design / RFC page.
Also: link this page from the design's §Security & privacy.
