Please define SLOs and error budgets for POST /v1/invoices on ledger-api. Users are small-business accountants creating invoices from the web app and from the API.

Window: 2026-11-01 to 2026-11-28 (28 days, Prometheus export, route=/v1/invoices, method=POST).
Raw export:
  http_requests_total (all)           4,158,400
  of which 4xx (client errors)           38,400
  of which 5xx                            6,180
  (client errors are the customer's problem, I don't want them in the SLO; valid = everything that isn't a 4xx)
Latency histogram (valid requests only), cumulative:
  le=0.2s  3,502,000
  le=0.4s  3,978,000
  le=0.8s  4,095,000
  le=+Inf  4,120,000
The 2026-11-11 database failover is inside this window and is included, I don't want it excluded.

Targets I chose: availability 99.9% over a rolling 28 days. Latency: 95% of valid requests under 400 ms over the same window. I also want a "PDF freshness" indicator (invoice PDF available within 60 seconds of creation) but we don't export that metric yet and I have no target for it.

Paging: we don't have a burn-rate policy yet. Someone said "the usual is 14.4x over an hour", I don't know if we adopt that.
When the budget is spent: freeze non-critical deploys, Priya Raman decides when to lift. Nothing decided for the in-between states.

From the design doc: FM-2 "invoice created without a ledger entry" must never happen. M-1 "duplicate invoices created" has a threshold of 0. The design says writes use an idempotency key. I don't have the deploy plan or launch checklist.
Stakeholders: SDM is Priya Raman, SRE on point is Callum Reid.
