# When not to use AI

Reviewed 2026-12-26. FDEs are asked for AI by default. This chapter is a decision aid for
the cases where the honest answer is that AI is the wrong tool, the wrong cost, or an
unacceptable risk. It exists because the discipline's credibility depends on being
the person who says no with reasons.

## The four disqualifiers

Say no to an AI component when any of these is true and cannot be removed.

1. The task is deterministic. If a rule or a lookup produces the right answer, a rule
   or a lookup is cheaper to run, trivially testable, and auditable. AI earns its cost
   only where the input space cannot be enumerated. A routing table that can be
   written down should be written down.
2. Ground truth cannot be defined. If nobody can say what a correct output looks
   like, an evaluation set cannot exist, and without an evaluation set you cannot
   demonstrate the system works, only that it produces output. Deterministic
   alternatives with weaker claims are the honest choice.
3. The error cost is asymmetric and unbounded. If a wrong output can cause harm that
   a human cannot check cheaply, and the customer cannot staff a review loop, the
   system should not generate that output. A template plus a checklist is not a
   downgrade when it eliminates the failure class.
4. The data cannot be used. If the inputs are sensitive beyond what the agreed
   boundary permits, or their provenance is unknown, the AI component is a liability
   regardless of its accuracy. This is a boundary, not a model-quality problem.

## Cost and maintenance reality

An AI component carries standing costs a deterministic alternative does not: model
or inference spend that scales with usage, evaluation upkeep as inputs drift, prompt
and schema maintenance when providers change, and the operational risk of a
dependency outside the customer's control. For a workflow that runs ten times a day,
those standing costs routinely exceed the value. Compute the payback with the ROI
calculator before proposing, not after.

A useful test: if the customer's own engineers would maintain it after you leave,
would you have built it this way? If not, the design fails the handover test, and the
handover test outranks the demo.

## The downgrade conversation

Declining AI is a customer conversation, not an engineering veto. Three rules for it:

- Lead with the measured problem, not with the technology. The stakeholder asked for
  an outcome; show the cheaper path to the outcome first.
- Offer the deterministic design with its honest limits, then offer AI as a later
  phase gated on evidence: run the workflow, collect real examples, revisit when
  there is data to evaluate against.
- Put the decision in writing with its reasons. The recommendation is recorded, and
  the customer decides. See the [solution proposal template](templates/solution-proposal-template.md).

## Worked example

A customer asks for AI to classify inbound support tickets into twenty product
categories. Existing data: six months of tickets where agents assigned categories.
The honest design is a classifier trained or rule-built on that history, evaluated
against a holdout; if accuracy is inadequate, a retrieval step that shows the agent
the three most similar past tickets is usually more valuable per hour of engineering
than a generative component. The write-up records what was measured, and the AI
component is added only where the measurements say it pays.

## Related documents

- [The requested feature and the underlying problem](06-request-vs-problem.md) - the same discipline walking from request to problem
- [Solution proposal template](templates/solution-proposal-template.md) - where a no-AI recommendation is recorded for a decision
- [Evaluation and testing](../ai/03-evaluation-and-testing.md) - what an evaluation must contain before any AI claim

## Further reading

- [Fundamentals of DevOps and Software Delivery](https://www.oreilly.com/library/view/fundamentals-of-devops/9781098174583/) - delivery economics without AI assumptions, O'Reilly
