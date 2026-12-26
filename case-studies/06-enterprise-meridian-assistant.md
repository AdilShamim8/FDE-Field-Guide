# The Meridian assistant: a complete enterprise deployment case study

Reviewed 2026-12-26. This is the repository's flagship runnable case study. Meridian
Logistics Group is a synthetic regional freight carrier; every document, datum,
and customer in it is authored teaching material. What is real is the
discipline: the lifecycle below is the one the guide teaches, and every artifact
it names exists here as a file you can read and code you can run.

## Why a synthetic case study

The repository withdrew an earlier manufacturing case for uncorroborated claims
(see the [evidence review](05-enterprise-manufacturing-vaayu-pumps.md)). The
lesson applied here: a teaching case study can be invented, but it must say so
on every page, and its value comes from the completeness of its engineering
lifecycle, not from pretending to be a customer record.

## The scenario

Meridian, a regional freight carrier (synthetic), runs dispatch and customer
service from eight policy documents, a customer records system, and a shipment
tracker. Contact-center agents answer policy questions from memory; new agents
take weeks to ramp. The ops director wants an assistant that answers policy
questions with citations, enforces who may see which policies, escalates
unanswerable questions to supervisors, and logs every interaction for
compliance.

## The lifecycle, mapped to files

1. Discovery: [discovery notes](meridian-docs/01-discovery-notes.md)
2. Problem definition: [problem statement](meridian-docs/02-problem-statement.md)
3. Stakeholder analysis: [stakeholder register](meridian-docs/03-stakeholder-register.md)
4. Requirements: [requirements](meridian-docs/04-requirements.md)
5. Success metrics: [success metrics](meridian-docs/05-success-metrics.md)
6. Data assessment: [data assessment](meridian-docs/06-data-assessment.md)
7. Solution architecture: [architecture](meridian-docs/07-architecture.md)
8. Rapid prototype: [prototype notes](meridian-docs/08-prototype.md)
9. Enterprise integration: [integration design](meridian-docs/09-integration.md)
10. Retrieval and generation: [the retriever and grounding rules](meridian-docs/10-retrieval-and-grounding.md)
11. Controlled tool execution: [tool gate design](meridian-docs/11-tool-execution.md)
12. Human approval: [approval workflow](meridian-docs/12-human-approval.md)
13. Evaluation: [evaluation plan](meridian-docs/13-evaluation.md) and the runnable [evals](../portfolio/case-study-meridian/meridian/evals.py)
14. Security validation: [security review](meridian-docs/14-security-review.md)
15. Deployment: [deployment plan](meridian-docs/15-deployment.md)
16. Monitoring: [monitoring design](meridian-docs/16-monitoring.md)
17. User acceptance testing: [UAT script](meridian-docs/17-uat.md)
18. Business impact: [impact measurement](meridian-docs/18-business-impact.md)
19. Handover: [handover package](meridian-docs/19-handover.md)
20. Continuous improvement: [improvement backlog](meridian-docs/20-improvement.md)

## Run the implementation

From `portfolio/case-study-meridian`:

```bash
python3 -m pytest meridian/tests/ -q
python3 -m meridian.evals
```

36 tests and 10 golden eval cases pass offline, deterministically, with no model
calls and no network. The [runbook](meridian-docs/runbook.md) documents
operations; the [demo script](meridian-docs/demo.md) walks a full session.

## What this case study does not claim

No real customer, no measured productivity gain, no production deployment.
The business-impact document defines what would be measured in a real
engagement and marks every number here as a scenario input. The security
boundary is a simulated role registry, not authenticated identity - see
[AUDIT.md](../AUDIT.md) for the production boundary that does not change.
