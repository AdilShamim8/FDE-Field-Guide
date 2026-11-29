# Present projects with evidence a reviewer can reproduce

Reviewed 2026-10-09. Explain what runs, which decisions it supports, and what evidence is missing. The former example pitch claimed authenticated CFPB/Bitext fixtures, deployed private-cloud controls, automatic schema repair, and measured customer outcomes that this repository does not establish; those claims are withdrawn.

## Lead with a bounded result

State the workflow, implementation, and strongest observed result in a few sentences. For ETISE, say that it is a deterministic local ticket-intake reference. It checks typed inputs, applicable sample-policy quotes, replay conflicts, and review paths. It does not invoke a model or mutate a customer's systems.

For the market observatory, state the source revision and counting method. The cumulative filter produces 212 IDs; the monthly matching union produces 237. Show the reconciliation rather than hiding it. The underlying observations end September 23, even though the sources were retrieved October 9.

## Organize the repository for review

1. Put the supported quick-start and exact verification commands near the top.
2. Link the source manifest, transformations, permissions scope, and observation dates.
3. Explain the architecture boundary and one consequential decision with alternatives.
4. Publish a report with test scope, failure cases, and limitations alongside its scores.
5. Include a runbook an operator can execute, including state-loss and recovery behavior.

Do not claim a database, model, cloud resource, or authentication control merely because it appears in a diagram. Do not claim an imagined customer signed a specification. Record optional packaging and deployment checks as unrun until executed.

## Demonstrate three concrete boundaries

Use the [reference commands](reference-project/README.md) to show normal billing intake, replay of the same request, and a payload conflict returning 409. Then show a compliance request without access to its applicable policy routing to review, followed by the simulated compliance-role path. Explain that role headers are not authentication and all state disappears on restart.

Run [regression evaluation](reference-project/evals/run_evals.py) and display evidence status as well as category, severity, routing, required-document, and quote checks. Known fixtures can prevent regressions but cannot measure unseen customer quality. Engine CPU timings exclude HTTP, inference, queueing, and operator review.

## Answer difficult follow-up questions honestly

| Reviewer question | Evidence to present |
|---|---|
| Where did the data come from? | Stable source IDs, pinned revision or response hash, transformations, and permissions scope |
| How do you know it generalizes? | Independently collected and adjudicated holdout; otherwise state that generalization is unmeasured |
| What happens on a retry or restart? | Replay/conflict/expiry tests plus a recovery demonstration; ETISE currently loses state on restart |
| What prevents unauthorized actions? | Authenticated identity and authorization tests; these are missing from the reference |
| What does it cost per accepted outcome? | Declared workload, infrastructure/inference/review cost, and counterfactual baseline; not an invented ROI number |

## Data hygiene

The [five CFPB records](reference-project/evals/real_data/cfpb_metadata_2026-10-09.json) are actual categorical metadata received today, without narratives or ETISE outcome labels. The old 25-case file has unverified origins. Bitext is publisher-described hybrid synthetic and excluded from real-only evidence. Public availability does not grant unrestricted reuse; read the [provenance contract](reference-project/evals/DATASET_PROVENANCE.md).

## A worked write-up example

The skeleton below shows the shape of a project write-up a reviewer can audit; the content is a template with placeholder structure, not a claim about any real project. Fill every bracket with your own measured facts, and delete any section whose number you cannot source - a shorter honest write-up outperforms a longer padded one.

```markdown
# Ticket triage assistant

One paragraph: the problem, the operator it serves, and the boundary of the claim.
Example shape: "Classifies inbound support tickets and drafts responses for
review. Serves a queue of about N tickets per day. The assistant never
auto-sends; every draft goes to a human reviewer."

## What it does
- Ingests CSV/JSON exports with a defect ledger (no silent drops)
- Classifies into N agreed categories with confidence routing
- Routes below-threshold items to a review queue

## Evidence
- Evaluation: N labeled cases (describe labeling and adjudication)
- Category accuracy X% with the basis; refusal rate Y%
- Latency: p50/p95 measured at the service boundary under load Z

## What it does not do
- No authentication; single-tenant; restart clears state
- No production SLA; the regression set is not a holdout

## Running it
- Exact commands: install, test, run, evaluate
- One failure demo command and its expected output

## Decisions
- Link to the decision record with alternatives and consequences
```

Reviewers read the "What it does not do" section first, because it is the credibility test: candidates who state boundaries precisely are believed everywhere else in the document. The [reference project's README](reference-project/README.md) and [dataset provenance](reference-project/evals/DATASET_PROVENANCE.md) are the working examples this skeleton abstracts.

## Walk a reviewer through a live demo

A portfolio walkthrough is a demo with a technical reviewer as the audience, and the same five-act structure applies: quantified context, ground-truth ingestion, the failure maneuver, the scorecard with its boundary, and the explicit ask. The full framework lives in [the live demo framework](../skills/03-communication-and-storytelling.md); the portfolio-specific additions:

- Rehearse the failure maneuver hardest - reviewers probe exactly where demos break, and a candidate who breaks their own system on purpose and shows the ledger turns the probe into a strength.
- Time-box to the reviewer's attention: ten minutes of demo, then questions; the question phase is where senior candidates are actually scored.
- Have the commands printed - a reviewer watching you hunt through shell history is gathering evidence about the operator experience of your repository.
- Close by handing over the repository: "clone it, run these two commands, the tests and the eval both execute" - and make sure both do, from a clean clone, before the interview.

## Related documents

- [Reference project](reference-project/README.md) - runnable implementation and limits
- [Expert practicum](../learning-paths/expert-fde-practicum.md) - deliverable and rejection gates
- [Market method](../job-market/dataset/README.md) - reproducible count reconciliation

## Further reading

- [CFPB official catalog](https://www.consumerfinance.gov/data-research/consumer-complaints/) - data and interpretation limits
- [Google SRE objectives](https://sre.google/sre-book/service-level-objectives/) - define meaningful service measurements
