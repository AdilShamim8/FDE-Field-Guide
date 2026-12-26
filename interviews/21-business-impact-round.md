# Interview chapter: defending business impact

Practice material for the business-impact round (gap H1): the interviewer
hands you a hypothetical deployment and asks what it was worth. The trap is
the invented number; the competency is the measurement plan.

## The answer shape that scores

1. Refuse to state a value before a baseline: "what does the ticket data
   say today?" Name the query you would run and the date you would run it.
2. Separate the two benefit classes the guide recognizes: measured movement
   (handle time, escalation rate, error counts - each with its extraction
   query) and adoption movement (weekly active usage of the new workflow).
3. Cost side from the [four cost lines](../customer/07-deployment-economics.md),
   with the sensitivity band: a point payback hides the assumption that
   dominates it.
4. Close with the attribution rule: report handle time WITH escalation rate
   and citation rate, because speed gained by guessing shows up as quality
   lost. State what would falsify your claim.

## Worked prompt

- Prompt: "You delivered a document assistant to a 200-person back office.
  The sponsor asks you in the steering meeting: what did we get for the
  money? You have the ticket system and two weeks." Strong answer: baseline
  extraction plan first (searches per document, minutes per case, before and
  after windows), adoption metric second (weekly active users among the
  200), cost actuals third, and the honest uncertainty statement: "the
  first measured comparison is available on the 15th; here is the range and
  what moves it." Weak answer: any dollar figure in the first minute.

## Common mistakes

- Quoting industry benchmarks as if they were the customer's numbers. A
  benchmark is a hypothesis about this customer, not a measurement of them.
- Claiming cost savings nobody owns: money returned only counts if a budget
  line actually shrinks.
- Reporting benefits without the measurement date. A number without its
  window is marketing.

## Rubric (each 0-2)

- Baseline discipline: asks for the data before the number.
- Measurement plan: named queries, named windows, named owner.
- Attribution: co-reports the quality metric alongside the speed metric.
- Uncertainty: states the sensitivity band and what would falsify the claim.

## Related documents

- [Deployment economics](../customer/07-deployment-economics.md) - the cost model this round borrows
- [Customer impact report template](../customer/templates/customer-impact-report-template.md) - the artifact this round produces
- [ROI calculator](../customer/roi/roi_calculator.py) - the arithmetic, sourced

## Further reading

- [Fundamentals of DevOps and Software Delivery](https://www.oreilly.com/library/view/fundamentals-of-devops/9781098174583/) - O'Reilly; delivery economics without AI exceptions
