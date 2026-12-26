# Academy gap register, 2026-12-26

Gaps verified by inspection on 2026-12-26, before the academy implementation commits.
Each entry lists the evidence command or inspected path. Completion status updates as
workstreams land; this register is the index the final report cites.

## Format

- Gap ID / workstream, evidence, affected files, severity, learner impact, proposed
  implementation, acceptance criteria, status.

## B - Customer discovery and product thinking

- GAP-B1. No copyable discovery interview template. Evidence: `find . -name "*template*"`
  returns only interview-facing templates under `interviews/templates/` and the
  foundations customer brief. Severity: high - learners cannot run a first discovery
  call without assembling their own structure. Fix: `customer/templates/` pack.
  Acceptance: template files exist, linked from `customer/README.md`, link check green.
- GAP-B2. No problem statement, solution proposal, implementation plan, handover, or
  ADR template files. Evidence: same search; only inline skeletons inside
  `customer/02-requirements-to-spec.md` and one filled ADR at
  `portfolio/reference-project/docs/ADR-001.md`. Severity: high. Fix: same pack.
- GAP-B3. No runnable discovery simulation. Evidence: no Python file under the repo
  simulates a customer conversation; `grep -ril "simulat" --include="*.py"` returns only
  mock LLM callers and test doubles. Severity: high - discovery is the FDE's first
  deliverable and nothing executable teaches it. Fix: a decision-based simulation with
  a scoring rubric under `customer/simulation/`. Acceptance: runs offline, tests pass.
- GAP-B4. No chapter on distinguishing the requested feature from the underlying
  problem, or on when AI is the wrong answer. Evidence: `customer/` has four content
  files; none covers problem-vs-request explicitly; no "no-AI" decision aid exists.
  Severity: high. Fix: two chapters plus a decision checklist.

## C - Enterprise architecture

- GAP-C1. No domain-driven design coverage. Evidence: `grep -ril "domain-driven" .`
  returns nothing. Severity: medium-high. Fix: DDD chapter mapped to FDE constraints.
- GAP-C2. No modular-monolith versus microservices or API-architecture chapters.
  Evidence: `grep -ril "modular monolith" .` empty; API contract design appears only
  inside integration prose. Severity: medium. Fix: one chapter each with trade-off
  tables and decision rules.
- GAP-C3. No dedicated RAG architecture or model-gateway chapter. Evidence: RAG appears
  only as a shape in `system-design/02`; `grep -ril "model gateway" .` empty.
  Severity: high - RAG is the most requested FDE workload. Fix: dedicated chapters.
- GAP-C4. No architecture exercises with worked solutions. Evidence:
  `grep -ril "worked solution" .` empty; `system-design/README.md` asks for outputs
  but provides none. Severity: high. Fix: exercise set with reference solutions.
- GAP-C5. Event-driven systems covered only as one trade-off section. Evidence:
  `engineering/03` covers ingestion patterns; no standalone event-driven design file.
  Severity: medium. Fix: event-driven chapter with delivery semantics and outbox
  pattern, locally runnable.

## D - Enterprise integrations

- GAP-D1. No tested OAuth 2.0 token manager. Evidence: OAuth appears as a docstring
  snippet inside `engineering/02`; no `.py` implements it. Severity: high. Fix:
  `engineering/integrations/oauth_token_manager.py` + tests with a local fake
  authorization server.
- GAP-D2. No pagination implementation. Evidence: cursor/keyset pagination is prose
  only. Severity: medium. Fix: `pagination.py` with cursor + offset strategies, tests.
- GAP-D3. No idempotent synchronization engine tying the taught patterns together.
  Evidence: idempotency keys exist in `interviews/code/webhook_receiver.py` for
  webhooks only. Severity: high. Fix: `idempotent_sync.py` for record sync with
  dedupe, retry, conflict policy, and a ledger; tests for duplicate events.
- GAP-D4. No connector-style code for a named SaaS pattern (CRM-style record sync).
  Evidence: `engineering/02` has SAP/ERP prose; no runnable CRM-shaped connector.
  Severity: medium. Fix: `crm_connector.py` implementing a mock-but-realistic CRM
  client contract with rate limiting and incremental sync, tested against a local
  fake server; clearly labeled as mock, never claimed as production-tested.
- GAP-D5. No MCP integration teaching implementation. Evidence: `ai/02` describes MCP;
  nothing runnable demonstrates a tool boundary. Severity: medium. Fix:
  `mcp_style_tool_gateway.py` implementing the taught authorization pattern with a
  dual-key guardrail, tested.

## E - Enterprise deployment case study

- GAP-E1. No runnable end-to-end case study exists. Evidence: `case-studies/` contains
  narrative files only; `find case-studies -name "*.py"` empty; the manufacturing
  story was formally withdrawn in `05-enterprise-manufacturing-vaayu-pumps.md`.
  Severity: critical - the mission's primary target. Fix: flagship synthetic case
  study with code, synthetic data, tests, docs, runbook, tests-first discipline.
- GAP-E2. Existing case studies have no exercises. Evidence: no file in `case-studies/`
  contains an exercise section. Severity: medium. Fix: exercises for the new flagship
  case study (worked failures, recovery drills).

## F - Security and reliability

- GAP-F1. No runnable security tests (prompt injection, RBAC bypass, HMAC forgery).
  Evidence: `grep -ril "prompt injection" --include="*.py" .` empty. Severity: high.
  Fix: security test pack against ETISE + new case-study code, synthetic only.
- GAP-F2. No audit-log implementation. Evidence: `README.md` boundary states no audit
  log exists; prose schema only. Severity: medium. Fix: `audit_log.py` with hash-chain
  and redaction, tested; documented as a local teaching implementation.
- GAP-F3. No secret-scanning guard in CI. Evidence: `verify.yml` has no secret scan
  step. Severity: medium. Fix: `tools/scan_secrets.py` + CI step; must pass on repo.

## G - Business impact and ROI

- GAP-G1. No ROI/TCO calculator exists. Evidence: `grep -ril "calculator" .` empty.
  Severity: high. Fix: `customer/roi/roi_calculator.py` (pure-Python, documented
  assumptions, sensitivity bands) + tests + site integration.
- GAP-G2. No business-case or customer-facing reporting templates. Evidence: search
  for business-case files empty. Severity: medium. Fix: templates in the customer pack.

## H - Interview preparation

- GAP-H1. No build-vs-buy or business-impact interview rounds. Evidence: build-vs-buy
  lives only in `system-design/03`; no interview chapter covers defending economics.
  Severity: medium. Fix: two assessment chapters with rubrics + mock scenarios.
- GAP-H2. No interactive mock-round runner. Evidence: static transcripts only
  (`interviews/12-mock-interview-transcripts.md`); no runnable round simulator.
  Severity: medium. Fix: `interviews/simulators/mock_round.py` + scenario packs + tests.

## I - Website

- GAP-I1. No FDE 101 progress tracking (only 6 foundation lessons tracked). Evidence:
  `index.html` practice checklist covers six lessons only. Severity: high.
  Fix: course progress tracker (localStorage), course browser with 77 lessons.
- GAP-I2. No ROI calculator on site, no discovery/architecture simulators linked.
  Severity: medium. Fix: link the new tools into a customer-tools section.
- GAP-I3. Site search covers 14 topic cards only. Severity: low-medium. Fix: extend
  search to include the course and tool entries.

## J - Testing, documentation, release

- GAP-J1. No CHANGELOG or release tags. Evidence: `git tag -l` empty; no CHANGELOG
  file. Severity: medium. Fix: CHANGELOG.md + RELEASES.md + annotated tag v3.5.0
  (following the mission), generated from actual commit history.
- GAP-J2. README test-count claims drift from actual counts as tests are added.
  Evidence: README cites the 89-test baseline. Severity: low. Fix: regenerate counts
  from actual runs in the final documentation-sync commit.

## Status legend

- open - verified, not yet addressed by this mission.
- in progress - implementation commits landing.
- addressed - commits landed and validated; final report cites the commits.
- blocked - requires resources outside this repository's evidence rules; documented.
