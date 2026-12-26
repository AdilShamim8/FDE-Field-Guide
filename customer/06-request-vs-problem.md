# The requested feature and the underlying problem

Reviewed 2026-12-26. This chapter teaches the highest-leverage skill in customer
discovery: separating what a customer asks for from the problem that made them ask.
It is a practice document with worked examples, not a report of a specific engagement.

## Why the skill matters

Customers arrive with solutions. A stakeholder who says "we need a chatbot on the
intranet" has already done design work, usually without the constraints an engineer
would have applied. Taking the request at face value commits you to a solution that
may not touch the real problem; rejecting it bluntly burns the trust you need to ask
the questions that find it.

The discipline is to treat the request as evidence. A request tells you three things:
something in the work is painful enough to mention, the stakeholder has a mental model
of what a fix looks like, and there is a budget or an audience for change. The job is
to walk from the request back to the observable problem, then forward to a solution
that may or may not be the requested one.

## The five-question ladder

Run this ladder in the conversation, not after it. Each rung either produces a
verifiable statement or stops you from building the wrong thing.

1. What happens today? Get the concrete sequence, with the systems and people named.
2. Where does it hurt? Find the step with the cost: time, errors, missed deadlines,
   or a workaround someone has to maintain.
3. How do you know? Ask for the source: ticket volume, a log, a report, a date. An
   unquantified pain is still a pain; it is just an unmeasured one, and the write-up
   records it as unverified rather than inflated.
4. What would change for you if the pain were gone? This is the outcome the
   stakeholder actually values, and it is frequently not the requested feature.
5. Who agrees, and who decides? Separate the people who feel the problem from the
   person who can approve work on it.

## Worked example one: the intranet chatbot

A customer asks for an intranet chatbot. Running the ladder:

1. Today: new hires ask their buddy or search a wiki that is six months stale.
2. Hurt: the first week of productivity, and buddy time taken from senior engineers.
3. Source: onboarding tickets and a survey the customer can produce next week.
4. Outcome wanted: new hires self-serve accurate answers in week one.
5. Decider: the onboarding lead, not the IT director who made the request.

The underlying problem is answerable stale-documentation, with a measurable symptom
(ticket volume, time-to-first-task). A chatbot is one candidate; a curation workflow
with a small retrieval tool may deliver the outcome at a fraction of the cost, and it
measures itself. The write-up records both, with the decision left to the customer.

## Worked example two: the export nobody needs

A team requests a nightly CSV export from a ticketing system. The ladder shows the
actual pain: one analyst re-keys two fields into a finance model every Monday, taking
an hour. The export would work, but it would also create a new data pipeline to
maintain for one consumer. The cheapest fix measured against the actual pain is a
two-field API pull into the analyst's own notebook. The lesson: the size of the
request is not the size of the problem.

## When the request is the problem

Sometimes the ladder confirms the request. When the stakeholder can state the
observable problem, its source, and the outcome, and the requested feature is the
natural remedy under the constraints, say so and build it. The ladder is not a
delaying tactic; it is due diligence, and it is recorded in the problem statement
either way.

## Writing it down

The output feeds the customer problem statement template: the problem in the
customer's words, the evidence with sources, the outcome they value, and the request
as one candidate solution among others. The discovery interview template captures
the raw quotes; this chapter is how those quotes become an engineering decision.

## Related documents

- [Discovery interview template](templates/discovery-interview-template.md) - run the conversation that feeds this analysis
- [Customer problem statement template](templates/problem-statement-template.md) - where the verified problem is recorded
- [When not to use AI](05-when-not-to-use-ai.md) - the same discipline applied to solution choice
- [Managing expectations](04-managing-expectations.md) - handling the conversation when the answer is not the request

## Further reading

- [The Forward Deployed Engineer](https://www.oreilly.com/library/view/the-forward-deployed/0642572416485/) - Paden Gayle, O'Reilly, in early release as of 2026-12-26; the customer-relationship craft this chapter practices
