# Changelog

All notable changes to the FDE Field Guide. Dates are commit dates; every
entry links the section it describes. Evidence rules from
[STYLING.md](STYLING.md) apply to this file too: nothing here claims
production deployment or measured customer outcomes.

## 2026-12-26 - Academy mission

Added:

- Customer templates pack: discovery interview, problem statement,
  requirements, technical discovery report, solution proposal, ADR,
  implementation plan, handover package
  ([customer/templates](customer/templates/README.md)).
- Chapters on request-versus-problem and when not to use AI
  ([customer](customer/README.md)).
- A deterministic discovery-call simulation with a scoring rubric
  ([customer/simulation](customer/simulation/README.md)).
- Six enterprise-architecture chapters: domain-driven design, API
  architecture, event-driven systems, modular monolith versus
  microservices, RAG architecture, and the model gateway
  ([system-design](system-design/README.md)).
- Three architecture exercises with worked reference solutions
  ([system-design/exercises](system-design/exercises/README.md)).
- A tested integrations module: OAuth token manager, pagination,
  idempotent sync, transactional outbox, circuit breaker, CRM-style
  connector, and an MCP-style tool gateway with dual-key authorization
  ([engineering/integrations](engineering/integrations/README.md)).
- The Meridian flagship case study: a complete synthetic enterprise
  deployment - 20 lifecycle documents, a runnable grounded assistant with
  scope filtering, tool gating, and a tamper-evident audit trail, 45 tests
  and 10 golden eval cases
  ([case studies](case-studies/06-enterprise-meridian-assistant.md)).
- Security pack: injection, RBAC-bypass, and audit-forgery regression
  tests; a secret-pattern scanner wired into CI; secret-management
  discipline; a restricted-content incident drill
  ([security](engineering/06-secret-management.md)).
- Deployment economics chapter, a sourced-input ROI calculator with
  sensitivity bands, and business-case and customer-impact-report
  templates ([customer/roi](customer/roi/README.md)).
- Two interview rounds - build-versus-buy and business impact - plus an
  interactive mock-round runner with three scenarios
  ([interviews](interviews/README.md)).
- Website: a 77-lesson course progress tracker, an interactive payback
  calculator, and a runnable-tools section
  ([index.html](index.html)).

Fixed:

- The FDE 101 course index counted 88 lessons; corrected to 77 (2026-12-17
  polish series, recorded here for completeness).
- A duplicated sources block in lesson 01 (2026-12-17).
- The Meridian corpus builder shared mutable document templates across
  builds; it now deep-copies them, so test mutations cannot leak between
  corpora in the same process.
- The AUDIT.md TestClient deprecation item is re-verified with a dated
  note: not reproducible under the current local stack.

Changed:

- CI now runs the six new test suites, the Meridian golden evals, and the
  secret scanner on every push and pull request
  ([verify.yml](.github/workflows/verify.yml)).
- The site navigation adds Payback tool and Tools entries.
