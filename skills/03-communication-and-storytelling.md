# Communication with engineering evidence

Explain the result, the evidence supporting it, and the decision needed from the reader. Reviewed 2026-10-09. The earlier customer volumes, private-cloud milestones, statutory fines, and production performance examples had no supporting artifacts and are withdrawn as observed claims.

## Translate the consequence without expanding the guarantee

| Engineering observation | Customer-facing consequence | Limit to disclose |
|---|---|---|
| Concurrent identical local requests execute classification once | Retries avoid repeated local processing inside one running service | This does not establish durable exactly-once effects across workers or restarts |
| No exact policy quote causes strict-mode review | The service withholds evidence-free dispatch | The policies are authored examples; review capacity and factual/legal support remain unmeasured |
| September has 127 matching rows and 91 distinct IDs | Location duplication changes the apparent number of opportunities | IDs can still represent repostings; this is one source's coverage |
| 25 known cases pass a regression gate | The exercised behaviors remain consistent with known expectations | Provenance is unverified and the cases are not an independent holdout |

## A decision brief a reviewer can challenge

Lead with a concrete recommendation. State the workflow and the consequence of getting it wrong. Link each observation to the source revision, acquisition window, transformation, or test. Give the alternative and the cost of your choice. End with the missing evidence and the condition that would change your recommendation.

For example, the current market refresh produces 212 cumulative title matches and 237 monthly-union matches. Recommend publishing both with the [reconciliation method](../job-market/dataset/README.md), rather than forcing agreement. The figures come from different source membership and title observations. A reviewer can reproduce the mismatch; an unexplained universal count would conceal it.

## Weekly update and incident communication

Separate completed work, observed blockers, next actions, and decisions needed. Do not describe a pending test as passed, a draft as published, or a retrieval date as a collection date. Use exact timestamps and time zones for an actual incident. Quantify affected records only when logs or a reproducible query support the number.

When impact is unknown, say so and state the next measurement. Name the mitigation, its owner, and the next update trigger. Do not promise zero data loss without storage and recovery evidence. Do not translate a pattern mask into an anonymization guarantee or a private endpoint into proof that every egress path is closed.

## Demonstrate the failure boundary

Use the [reference project's commands](../portfolio/reference-project/README.md) to show one normal request, a payload-conflict replay, and an unrelated ticket routed to review. Run the regression evaluator and show its evidence-status field alongside its score. Explain that the five current CFPB metadata records have no ETISE outcome labels and do not establish classifier quality.

For a real customer pilot, present an independently labeled holdout, review workload, latency measured at the service boundary, total cost per accepted outcome, and a tested recovery plan. These artifacts remain required work; the local reference cannot stand in for them.

## The live demo framework

A demo is a decision instrument, not a performance. The framework below restores the five-act structure the previous version of this chapter described, rewritten around what the local reference can actually prove; it replaces the withdrawn version whose guarantees exceeded any demo's evidence.

- Act one, the quantified context - thirty seconds stating the operator problem in their numbers, sourced from discovery: ticket volume, review time, error cost. No numbers, no demo; unquantified context invites the audience to supply their own.
- Act two, ground-truth ingestion - two minutes running the pipeline on real or clearly labeled sample data, live, from the command the customer would run. Pre-loaded results are a slide, not a demo.
- Act three, the failure maneuver - three minutes breaking it on purpose: a malformed record, a duplicate submission, a denied role. Show the defect ledger and the refusal behavior. This act is the credibility core; audiences trust systems they have watched fail safely.
- Act four, the scorecard - two minutes running the evaluation harness and showing its evidence-status field next to its score, per [presenting projects](../portfolio/03-presenting-projects.md). A score presented without its boundary is a claim the audience will discount.
- Act five, the explicit ask - one minute naming the decision you want: proceed to a pilot, grant data access, schedule the security review. Demos that end without an ask end without a decision.

Rehearsal discipline: run the full five acts against the reference project's commands before any audience, and time each act. If act three cannot be made to fail on demand, the demo is not ready, because the first question after any demo is "what happens when it breaks".

## Write the one-page decision record

The technical decision record (TDR) is the written artifact that lets a reviewer challenge your engineering judgment without you in the room. The full six-field anatomy and worked examples live in [trade-offs and decision records](../system-design/03-trade-offs-and-decision-records.md); this section covers the writing discipline that makes one readable.

- One page, five parts - context, decision, negative consequences, rejected alternatives, and the revisit trigger. A record that omits consequences reads as advocacy; one that omits rejected alternatives cannot be audited.
- Write the negative consequences first - they are the part you will be tempted to soften, and they are the part reviewers trust. "This adds a second deployment surface the customer must patch" earns more credibility than any benefit paragraph.
- Date it and name the owner - a decision without a revisit trigger and a post-handover owner is a rule, not a decision; the [handover chapter](../customer/01-engagement-lifecycle.md) explains who inherits it.
- Link the executable - a decision record about retrieval that does not link the retrieval implementation and its tests is a claim about intent; see the [reference project's ADR](../portfolio/reference-project/docs/ADR-001.md) for the shape this repository uses.

We recommend writing the decision record before the demo, not after: the demo's act-four scorecard and the record's alternatives section then agree by construction rather than by editing.

## Explain probabilistic systems without overclaiming

Operators of deterministic software expect guarantees, and a quoted percentage will be heard as one. The rule this section restores from the earlier version: replace abstract accuracy percentages with case volumes and pair every probabilistic claim with its deterministic fallback.

- Convert percentages to volumes - "95% accurate" becomes "of the next thousand tickets, about fifty will need a human; here is the review queue that catches them". Volumes are checkable by the audience's own arithmetic; percentages are not.
- State the fallback before the number - what happens on the miss: routed to review, refused, or flagged. A system whose failures are contained can be trusted at any accuracy; one whose failures are silent cannot be trusted at any accuracy.
- Never promise zero - zero hallucination, zero PII leakage, zero downtime are claims no deployed system's operator can verify, and the customer's auditor will ask for the measurement. Say what is measured, per [evaluation and testing](../ai/03-evaluation-and-testing.md), and what remains unmeasured.
- Expect the question twice - the same stakeholder usually re-asks the accuracy question in the steering committee. The second answer must match the first, which is why the first one should have been a volume and a fallback rather than a number you will have to walk back.

The de-escalation scripts for the moment a customer hears "the system was wrong" live in [managing expectations](../customer/04-managing-expectations.md); the writing here is the preventive half of the same skill.

## A worked translation example

The translation habit is easiest to see in one before-and-after pair, authored for practice. The engineering observation: retrieval latency at p95 grew from 800 milliseconds to 2.1 seconds after the corpus doubled.

- Translation without discipline - "We are seeing p95 latency degradation due to corpus growth; we are evaluating chunking and reranking strategies to bring it back in line." (Jargon intact, no consequence, no owner, no decision.)
- Translation with discipline - "The slowest quarter of searches now take about two seconds, roughly double last quarter, because the document library has doubled. Concretely: a reviewer waiting on results loses about one minute per hour, and the queue depth grows at peak. Two options by Friday: pre-filter retrieval to the customer's own documents, which cuts the corpus ten-fold and costs a scope limit we should anyway want; or add a second-stage reranker, which restores speed for most queries and adds a component to operate. I recommend the first, and I will bring measured p95 for both options to Thursday's review." (One number with its basis, the consequence in the audience's units, two options with costs, a named recommendation and a date.)

The second version is one paragraph, took no longer to write than the first, and differs only in that every sentence survives the follow-up "how do you know?" - which is the actual test the translation habit exists to pass.

## Related documents

- [Specification exercise](../customer/02-requirements-to-spec.md) - acceptance inputs and current contracts
- [Expert practicum](../learning-paths/expert-fde-practicum.md) - required review artifacts
- [Reference project](../portfolio/reference-project/README.md) - bounded executable evidence

## Further reading

- [Google SRE incident management](https://sre.google/sre-book/managing-incidents/) - coordination and incident communication
- [Google SRE objectives](https://sre.google/sre-book/service-level-objectives/) - define the measurement before promising performance
