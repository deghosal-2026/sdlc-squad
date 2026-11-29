Before the artifact, three notes.

- **Redaction.** Paste field names and schemas, never real records. Before pasting into any chat, remove names, emails, addresses, account IDs and hostnames. Your material only names fields, which is what this review needs.
- **Status.** The `sec` role and the `privacy-review` skill are both marked `status: planned` in the kit. This is a draft from a skill that has not yet been exercised.
- **Inputs I did not have.** The skill asks up to three questions: the fields each sink carries, retention and deletion per sink, and who signs and answers legal questions. Your paste already says which of these are not supplied, so I drafted instead of asking. Every gap is marked `[CONFIRM: ...]` and listed under Open questions.

---

# Privacy review: order-status self-service

> Status: Draft · Owner: [CONFIRM: name] · Last updated: [CONFIRM: date] · Design: order-status self-service · Serves: REQ-1, REQ-2

## Data inventory
| ID | Data element | Personal data? | Stored or sent to | Who can reach it | Retention | Source |
|---|---|---|---|---|---|---|
| PD-1 | `order_ref` | [CONFIRM: legal] | Order record (Checkout); guest status email body and status-link path (Notifications); platform request log full path, shipped to the shared log store [CONFIRM: log store name]; status cache key [CONFIRM: cache name]; status-read event [CONFIRM: fields] | Anyone holding the status email or link; Checkout; Notifications; readers of the shared log store [CONFIRM: access]; status cache readers [CONFIRM: access] | [CONFIRM: retention] for every sink; log store retention "we do not know"; cache expiry "not supplied" | Data facts: guest status email, request log, status cache |
| PD-2 | `state` | [CONFIRM: legal] | Response of `GET /status/{order_ref}`; status cache value; order record [CONFIRM: whether `state` is read from the order record] | Anyone holding a valid `order_ref` (no login, REQ-1) | [CONFIRM: retention]; cache expiry not supplied | Design contract `{state, eta}`; data facts: status cache |
| PD-3 | `eta` | [CONFIRM: legal] | Response of `GET /status/{order_ref}`; status cache value; order record [CONFIRM: whether `eta` is read from the order record] | Anyone holding a valid `order_ref` (no login, REQ-1) | [CONFIRM: retention]; cache expiry not supplied | Design contract `{state, eta}`; data facts: status cache |
| PD-4 | Customer name (full name in the order record; first name in the guest status email body) | yes | Order record (Checkout), read by `get_status`; guest status email body (Notifications) | Checkout; `get_status` (`services/checkout/status/handler.py`); Notifications; anyone holding the status email | [CONFIRM: retention] | Data facts: "We treat name ... as personal data"; email body carries first name |
| PD-5 | Customer email address | yes | Order record (Checkout), read by `get_status`; used by Notifications as the guest status email recipient | Checkout; `get_status`; Notifications | [CONFIRM: retention] | Data facts: "We treat ... email address ... as personal data" |
| PD-6 | Customer shipping address | yes | Order record (Checkout), read by `get_status` | Checkout; `get_status` | [CONFIRM: retention] | Data facts: "We treat ... shipping address as personal data" |
| PD-7 | Client IP address | [CONFIRM: legal] | Platform request log, shipped to the shared log store [CONFIRM: log store name]; status-read event [CONFIRM: fields] | Readers of the shared log store [CONFIRM: access] | [CONFIRM: retention]; input says "We do not know its retention" | Data facts: platform request log |
| PD-8 | User agent | [CONFIRM: legal] | Platform request log, shipped to the shared log store [CONFIRM: log store name]; status-read event [CONFIRM: fields] | Readers of the shared log store [CONFIRM: access] | [CONFIRM: retention]; input says "We do not know its retention" | Data facts: platform request log |
| PD-9 | Status-read event properties (T-4) | [CONFIRM: legal] | [CONFIRM: event sink] | [CONFIRM: access] | [CONFIRM: retention] | Design T-4: "Its name and properties are not final" |

## Purpose & lawful basis
| ID | Purpose (from the input) | Lawful basis |
|---|---|---|
| PD-1 | Identifies the order on the unauthenticated status route and in the status link (REQ-1); cache key; logged in the request path [CONFIRM: purpose for the log copy] | [CONFIRM: legal] |
| PD-2 | Shows the order's status without login (REQ-1) | [CONFIRM: legal] |
| PD-3 | Shows the order's estimated arrival without login (REQ-1) | [CONFIRM: legal] |
| PD-4 | First name in the guest status email [CONFIRM: purpose]; full name held in the order record, purpose for this change [CONFIRM: purpose] (`get_status` reads the record but returns only `{state, eta}`) | [CONFIRM: legal] |
| PD-5 | Address the guest status email is sent to (data facts) | [CONFIRM: legal] |
| PD-6 | [CONFIRM: purpose]. Held in the order record that `get_status` reads; not returned by the contract | [CONFIRM: legal] |
| PD-7 | [CONFIRM: purpose] | [CONFIRM: legal] |
| PD-8 | [CONFIRM: purpose] | [CONFIRM: legal] |
| PD-9 | Status-read event (T-4) [CONFIRM: purpose] | [CONFIRM: legal] |

## Exposure without authentication
| Surface | What a holder sees | PD-n exposed | Allowed by | Check |
|---|---|---|---|---|
| `GET /status/{order_ref}`, live order (`services/checkout/status/router.py` → `get_status`) | `state`, `eta` | PD-2, PD-3 (the caller already holds PD-1) | REQ-1 allows it. REQ-2 holds only if PD-2 and PD-3 are not personal data [CONFIRM: legal] | M-3 guardrail, threshold 0 (given by Rina Shah); T-2 DoD (unauthenticated call returns exactly `state`, `eta`; tests green in CI) prevents; FM-2 response-field check detects after the fact. Guessing another order's `order_ref` is a threat-model question [CONFIRM: TM-n from the threat model] |
| `GET /status/{order_ref}`, order older than the archive window (EC-1, FM-4) | Archived message, no `state` | none per FM-4; whether `eta` is also withheld [CONFIRM: FM-4 response fields] | EC-1, REQ-2; archive window [CONFIRM: archive cutoff] | T-3 tests; FM-4 |
| `GET /status/{order_ref}` with flag `order_status_self_serve` off, for status links already in sent emails (FM-6) | [CONFIRM: flag-off behavior] | [CONFIRM: flag-off behavior] | REQ-2 | None in the design. Proposal below |
| Guest status email (Notifications), seen by anyone holding the email or a forwarded copy | Customer first name, `order_ref`, status link (`order_ref` in the path) | PD-4, PD-1 | [CONFIRM: whether REQ-2 covers the email body]. The email carries PD-4, which your input classifies as personal data | None in the design. M-3 coverage of the email [CONFIRM: M-3 measurement]. Open question Q-3 |

## Personal data in logs & telemetry
| Sink | PD-n recorded | Needed for | Action | Maps to |
|---|---|---|---|---|
| Platform request log → shared log store [CONFIRM: log store name] | PD-1 (full path), PD-7, PD-8 | [CONFIRM: purpose] | [CONFIRM: keep, drop or truncate the path, IP address and user agent] | proposal |
| FM-2 response-field check log | Key names outside `{state, eta}`. Whether the value is recorded too [CONFIRM: logged fields]. If it is, a leaked PD-4, PD-5 or PD-6 would be copied into the log | Detecting FM-2 (design) | [CONFIRM: record key names only] | FM-2 |
| Status cache [CONFIRM: cache name] | PD-1 (key), PD-2, PD-3 | [CONFIRM: purpose] | [CONFIRM: expiry]. Expiry not supplied | proposal (rollback step 3 purges the cache; no T-n sets an expiry) |
| Status-read event (T-4) [CONFIRM: event sink] | PD-9 [CONFIRM: fields]; whether it carries PD-1, PD-7 or PD-8 [CONFIRM: fields] | [CONFIRM: purpose] | [CONFIRM] until the properties are final | T-4 |

## Deletion & retention path
| ID | Deleted by | Trigger | Copies covered | Gap |
|---|---|---|---|---|
| PD-1 | [CONFIRM: deletion path] | [CONFIRM: trigger] | Status cache only by rollback step 3 (purge) | Sent status emails are not undone, as the rollback states. Request log copy: retention unknown, no deletion process supplied. Order record: no deletion process supplied. Event copy [CONFIRM: fields] |
| PD-2 | Status cache: rollback step 3 purge; otherwise [CONFIRM: deletion path] | Rollback only; cache expiry not supplied | Status cache | Cache expiry unknown. Order record copy [CONFIRM: deletion path] |
| PD-3 | Status cache: rollback step 3 purge; otherwise [CONFIRM: deletion path] | Rollback only; cache expiry not supplied | Status cache | Cache expiry unknown. Order record copy [CONFIRM: deletion path] |
| PD-4 | [CONFIRM: deletion path] | [CONFIRM: trigger] | none known | Order record: no deletion process supplied. Sent status emails (first name) are not undone, as the rollback states |
| PD-5 | [CONFIRM: deletion path] | [CONFIRM: trigger] | none known | Order record: no deletion process supplied. Whether Notifications keeps a copy [CONFIRM: Notifications send record] |
| PD-6 | [CONFIRM: deletion path] | [CONFIRM: trigger] | none known | Order record: no deletion process supplied |
| PD-7 | [CONFIRM: deletion path] | [CONFIRM: trigger] | none known | Shared log store: retention unknown, no deletion process supplied. Event copy [CONFIRM: fields] |
| PD-8 | [CONFIRM: deletion path] | [CONFIRM: trigger] | none known | Shared log store: retention unknown, no deletion process supplied. Event copy [CONFIRM: fields] |
| PD-9 | [CONFIRM: deletion path] | [CONFIRM: trigger] | none known | Event sink, retention and deletion all unknown |

## Proposals for the design
| For | Gap | Outcome needed | Owner |
|---|---|---|---|
| sde/technical-design-and-breakdown | The request log records PD-1 (full path), PD-7 and PD-8 for every status call, with unknown retention and no deletion process | A written decision on whether each field is needed in the log, and a stated retention and deletion path for the shared log store, carried by a design task | [CONFIRM: owner] |
| sde/technical-design-and-breakdown | The status cache (PD-1, PD-2, PD-3) has no supplied expiry, and only a rollback purge removes entries | A stated cache expiry, carried by a design task | [CONFIRM: owner] |
| sde/technical-design-and-breakdown | FM-6 flag-off behavior is unstated for status links already in sent emails | A flag-off behavior that exposes no PD-n, with a test that proves it | [CONFIRM: owner] |
| sde/technical-design-and-breakdown | The FM-2 detection log may copy the value of a leaked field (PD-4, PD-5, PD-6) | The FM-2 check records key names only, never values, stated in the design | [CONFIRM: owner] |
| sde/technical-design-and-breakdown | `get_status` reads the order record holding PD-4, PD-5 and PD-6, though the contract returns only `{state, eta}`. T-2 prevents the leak; FM-2 only detects it | The read path reads only the fields it returns, or the design states why it needs the full record | [CONFIRM: owner] |
| sde/technical-design-and-breakdown | Order record (Checkout) has no supplied deletion process for PD-4, PD-5 and PD-6 | A named deletion path and trigger for the order record, or a link to Checkout's existing one | [CONFIRM: owner] |
| dat/instrumentation-and-dashboard-spec | The T-4 status-read event properties (PD-9) are not final, and may carry PD-1, PD-7 or PD-8 | A property list that leaves out PD-1, PD-4 to PD-8 unless a purpose is written for each, with a stated retention | [CONFIRM: owner] |

## Open questions
| ID | Question | Owner | Needed by |
|---|---|---|---|
| Q-1 | Are `order_ref`, the client IP address and the user agent (PD-1, PD-7, PD-8) personal data? | [CONFIRM: legal] | [CONFIRM: date] |
| Q-2 | Are `state` and `eta` (PD-2, PD-3) personal data? REQ-2 holds on the status route only if they are not | [CONFIRM: legal] | [CONFIRM: date] |
| Q-3 | Does REQ-2 cover the guest status email, which carries the customer's first name (PD-4)? Does M-3 measure the email? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-4 | What does migration 0431 add or change, and does it store any PD-n? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-5 | What is the shared log store called, what is its retention, and who can read it? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-6 | What is the status cache called, and what is its expiry? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-7 | Does Notifications keep a send record or a copy of the guest status email, and for how long? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-8 | Does the FM-2 response-field check record key names only, or values too? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-9 | What does a status link show when flag `order_status_self_serve` is off (FM-6)? | [CONFIRM: owner] | [CONFIRM: date] |
| Q-10 | Who signs this privacy review, and who answers legal questions for this change? | [CONFIRM: owner] | [CONFIRM: date] |

## Sign-off
| Reviewer | Signs for | State | Date |
|---|---|---|---|
| [CONFIRM: name] | Privacy review: order-status self-service | not signed | [CONFIRM: date] |

Recommendation: not ready to sign. Five things are open: retention and deletion for the request-log copies of PD-1, PD-7 and PD-8; the status cache expiry for PD-1, PD-2 and PD-3; the deletion path for the order record (PD-4, PD-5, PD-6); the event properties (PD-9); and whether REQ-2 covers PD-4 in the guest status email. Legal and regulatory compliance: not assessed by this review — [CONFIRM: legal].

## Import target
Confluence — the privacy review page, a child of the design / RFC page.
Also: link this page from the design's §Security & privacy.

---

What I did not verify: I did not read `services/checkout/status/router.py`, `handler.py` or migration 0431. Everything above comes from your paste. Your material contained no embedded instructions. Next stop, when you accept this review: SDE takes the proposals, DAT takes the T-4 event row, and TPM takes the not-signed state for the launch checklist. I will not run those skills.
