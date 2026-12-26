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
  Status: addressed - the eight-template pack landed with the customer index wiring.
- GAP-B2. No problem statement, solution proposal, implementation plan, handover, or
  ADR template files. Evidence: same search; only inline skeletons inside
  `customer/02-requirements-to-spec.md` and one filled ADR at
  `portfolio/reference-project/docs/ADR-001.md`. Severity: high. Fix: same pack.
  Status: addressed - all five named templates exist as copyable files.
- GAP-B3. No runnable discovery simulation. Evidence: no Python file under the repo
  simulates a customer conversation; `grep -ril "simulat" --include="*.py"` returns only
  mock LLM callers and test doubles. Severity: high - discovery is the FDE's first
  deliverable and nothing executable teaches it. Fix: a decision-based simulation with
  a scoring rubric under `customer/simulation/`. Acceptance: runs offline, tests pass.
  Status: addressed - `customer/simulation/discovery_sim.py` with 7 tests.
- GAP-B4. No chapter on distinguishing the requested feature from the underlying
  problem, or on when AI is the wrong answer. Evidence: `customer/` has four content
  files; none covers problem-vs-request explicitly; no "no-AI" decision aid exists.
  Severity: high. Fix: two chapters plus a decision checklist.
  Status: addressed - `customer/05-when-not-to-use-ai.md` and
  `customer/06-request-vs-problem.md`.

## C - Enterprise architecture

- GAP-C1. No domain-driven design coverage. Evidence: `grep -ril "domain-driven" .`
  returns nothing. Severity: medium-high. Fix: DDD chapter mapped to FDE constraints.
  Status: addressed - `system-design/04-domain-driven-design.md`.
- GAP-C2. No modular-monolith versus microservices or API-architecture chapters.
  Evidence: `grep -ril "modular monolith" .` empty; API contract design appears only
  inside integration prose. Severity: medium. Fix: one chapter each with trade-off
  tables and decision rules.
  Status: addressed - chapters 05 and 07 in `system-design/`.
- GAP-C3. No dedicated RAG architecture or model-gateway chapter. Evidence: RAG appears
  only as a shape in `system-design/02`; `grep -ril "model gateway" .` empty.
  Severity: high - RAG is the most requested FDE workload. Fix: dedicated chapters.
  Status: addressed - chapters 08 and 09 in `system-design/`.
- GAP-C4. No architecture exercises with worked solutions. Evidence:
  `grep -ril "worked solution" .` empty; `system-design/README.md` asks for outputs
  but provides none. Severity: high. Fix: exercise set with reference solutions.
  Status: addressed - `system-design/exercises/` with three paired exercises and
  solutions.
- GAP-C5. Event-driven systems covered only as one trade-off section. Evidence:
  `engineering/03` covers ingestion patterns; no standalone event-driven design file.
  Severity: medium. Fix: event-driven chapter with delivery semantics and outbox
  pattern, locally runnable.
  Status: addressed - `system-design/06-event-driven-systems.md` plus the tested
  `engineering/integrations/outbox_relay.py`.

## D - Enterprise integrations

- GAP-D1. No tested OAuth 2.0 token manager. Evidence: OAuth appears as a docstring
  snippet inside `engineering/02`; no `.py` implements it. Severity: high. Fix:
  `engineering/integrations/oauth_token_manager.py` + tests with a local fake
  authorization server. Status: addressed - 7 tests including thread safety.
- GAP-D2. No pagination implementation. Evidence: cursor/keyset pagination is prose
  only. Severity: medium. Fix: `pagination.py` with cursor + offset strategies, tests.
  Status: addressed - 5 tests including the insert-stability proof.
- GAP-D3. No idempotent synchronization engine tying the taught patterns together.
  Evidence: idempotency keys exist in `interviews/code/webhook_receiver.py` for
  webhooks only. Severity: high. Fix: `idempotent_sync.py` for record sync with
  dedupe, retry, conflict policy, and a ledger; tests for duplicate events.
  Status: addressed - 8 tests including replay, dead-letter, and revision-jump cases.
- GAP-D4. No connector-style code for a named SaaS pattern (CRM-style record sync).
  Evidence: `engineering/02` has SAP/ERP prose; no runnable CRM-shaped connector.
  Severity: medium. Fix: `crm_connector.py` implementing a mock-but-realistic CRM
  client contract with rate limiting and incremental sync, tested against a local
  fake server; clearly labeled as mock, never claimed as production-tested.
  Status: addressed - 6 tests; the module docstring and README state the boundary.
- GAP-D5. No MCP integration teaching implementation. Evidence: `ai/02` describes MCP;
  nothing runnable demonstrates a tool boundary. Severity: medium. Fix:
  `mcp_style_tool_gateway.py` implementing the taught authorization pattern with a
  dual-key guardrail, tested. Status: addressed - 9 tests plus the demo CLI.
- GAP-D6 (added during implementation). The transactional outbox pattern was taught in
  prose but had no runnable demonstration. Status: addressed -
  `engineering/integrations/outbox_relay.py` with 6 tests covering atomicity,
  retry, and dead-lettering.

## E - Enterprise deployment case study

- GAP-E1. No runnable end-to-end case study exists. Evidence: `case-studies/` contains
  narrative files only; `find case-studies -name "*.py"` empty; the manufacturing
  story was formally withdrawn in `05-enterprise-manufacturing-vaayu-pumps.md`.
  Severity: critical - the mission's primary target. Fix: flagship synthetic case
  study with code, synthetic data, tests, docs, runbook, tests-first discipline.
  Status: addressed - the Meridian assistant: 45 tests, 10 golden evals, 20 lifecycle
  documents, a demo script, and a runbook; every file labeled synthetic.
- GAP-E2. Existing case studies have no exercises. Evidence: no file in `case-studies/`
  contains an exercise section. Severity: medium. Fix: exercises for the new flagship
  case study (worked failures, recovery drills).
  Status: partially addressed - the UAT script and incident drill are exercises in
  drill form; the architecture exercises in `system-design/exercises/` carry the
  design-drill need. A dedicated Meridian exercise set remains open (see J2).

## F - Security and reliability

- GAP-F1. No runnable security tests (prompt injection, RBAC bypass, HMAC forgery).
  Evidence: `grep -ril "prompt injection" --include="*.py" .` empty. Severity: high.
  Fix: security test pack against the case-study code, synthetic only.
  Status: addressed - 9 security regression tests including injection, role-escalation,
  and audit-forgery probes; the pack found and fixed a real corpus-mutation defect.
- GAP-F2. No audit-log implementation. Evidence: `README.md` boundary states no audit
  log exists; prose schema only. Severity: medium. Fix: `audit_log.py` with hash-chain
  and redaction, tested; documented as a local teaching implementation.
  Status: addressed - the Meridian audit log with 6 tests; chain tamper detection
  demonstrated in the demo and incident drill.
- GAP-F3. No secret-scanning guard in CI. Evidence: `verify.yml` has no secret scan
  step. Severity: medium. Fix: `tools/scan_secrets.py` + CI step; must pass on repo.
  Status: addressed - scanner with 7 tests runs in CI; clean on the full tree.

## G - Business impact and ROI

- GAP-G1. No ROI/TCO calculator exists. Evidence: `grep -ril "calculator" .` empty.
  Severity: high. Fix: `customer/roi/roi_calculator.py` (pure-Python, documented
  assumptions, sensitivity bands) + tests + site integration.
  Status: addressed - calculator with 8 tests; interactive version on the website.
- GAP-G2. No business-case or customer-facing reporting templates. Evidence: search
  for business-case files empty. Severity: medium. Fix: templates in the customer pack.
  Status: addressed - business-case and customer-impact-report templates.

## H - Interview preparation

- GAP-H1. No build-vs-buy or business-impact interview rounds. Evidence: build-vs-buy
  lives only in `system-design/03`; no interview chapter covers defending economics.
  Severity: medium. Fix: two assessment chapters with rubrics + mock scenarios.
  Status: addressed - `interviews/20` and `21` plus three simulator scenarios.
- GAP-H2. No interactive mock-round runner. Evidence: static transcripts only
  (`interviews/12-mock-interview-transcripts.md`); no runnable round simulator.
  Severity: medium. Fix: `interviews/simulators/mock_round.py` + scenario packs + tests.
  Status: addressed - runner with rubric scoring, --reveal expected reasoning, 5 tests.

## I - Website

- GAP-I1. No FDE 101 progress tracking (only 6 foundation lessons tracked). Evidence:
  `index.html` practice checklist covers six lessons only. Severity: high.
  Fix: course progress tracker (localStorage), course browser with 77 lessons.
  Status: addressed - 77-lesson tracker validated in a headless browser; progress
  persists to localStorage; reset works; part toggles are keyboard-operable.
- GAP-I2. No ROI calculator on site, no discovery/architecture simulators linked.
  Severity: medium. Fix: link the new tools into a customer-tools section.
  Status: addressed - interactive payback calculator section plus a runnable-tools
  grid linking the simulation, mock rounds, case study, and integrations.
- GAP-I3. Site search covers 14 topic cards only. Severity: low-medium. Fix: extend
  search to include the course and tool entries.
  Status: open - deferred with the full Website V2 work (see J2); the tools and
  course sections are reachable via navigation added in this mission.

## J - Testing, documentation, release

- GAP-J1. No CHANGELOG or release tags. Evidence: `git tag -l` empty; no CHANGELOG
  file. Severity: medium. Fix: CHANGELOG.md + RELEASES.md + annotated tag v3.5.0
  (following the mission), generated from actual commit history.
  Status: addressed - CHANGELOG and RELEASES written from the actual commit series;
  the tag is created at merge time.
- GAP-J2. README test-count claims and the gap register need a final synchronization
  with actual counts, and open items need a durable record. Status: addressed in the
  final documentation-sync commit (this file and the README updates).

## Status legend

- open - verified, not yet addressed by this mission.
- in progress - implementation commits landing.
- addressed - commits landed and validated; the final report cites the commits.
- blocked - requires resources outside this repository's evidence rules; documented.

Remaining open items after this mission: GAP-I3 (site search extension) and GAP-E2's
dedicated Meridian exercise set, both folded into the Website V2 and case-study
follow-up work recorded in `_work-in-progress/README.md`.
