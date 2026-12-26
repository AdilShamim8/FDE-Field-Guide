# Improvement backlog - Meridian assistant

Reviewed 2026-12-26. Prioritized honestly: each item names its value and its cost.

1. Approval console: the out-of-band human approval UI for high-effect tools.
   Value: completes the approval workflow the gate already enforces.
   Cost: a small web app plus identity. Blocked on: the identity boundary
   (production prerequisite).
2. Identity-provider integration: replace the simulated role registry with
   the tenant's IdP. Value: the boundary becomes real. Cost: mid; design
   unchanged, wiring changes. This is the production boundary from AUDIT.md.
3. Model-backed generation through a model gateway: keep the retrieval,
   grounding, scope, and eval layers as the control plane. Value: fluent
   answers; the citations and declines stay deterministic. Cost: inference
   spend plus eval cadence; run the ROI calculator first.
4. Corpus governance workflow: per-document owner, scope review, change log.
   Value: the compensating control for retrieval-side mislabeling risk.
   Cost: process more than code.
5. Durable audit storage: the hash chain to an insert-only store.
   Value: compliance-grade tamper evidence across restarts. Cost: small
   once the store exists (it is the customer's, not ours to build).
6. Golden-set refresh loop: sampled production answers reviewed by the
   supervisor monthly; disagreements become new golden cases.
   Value: keeps the eval honest as the corpus ages. Cost: an hour a month,
   scheduled.
