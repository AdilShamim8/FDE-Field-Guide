# Deployment economics for FDEs

Reviewed 2026-12-26. The gap register found zero business-impact tooling in the
repository (G1, G2): ROI appeared only as scattered prose. This chapter is the
home of the economics discipline; the [calculator](roi/roi_calculator.py) and
the [business case](templates/business-case-template.md) and
[customer report](templates/customer-impact-report-template.md) templates
operationalize it.

## The four cost lines

1. Implementation: engineering weeks times loaded rate. The estimate basis is
   stated (analogy, bottom-up, or quote); a range beats a point.
2. Run: infrastructure plus model inference. Inference is the line that
   surprises: it scales with usage, and usage grows when the tool succeeds.
   A [model gateway](../system-design/09-model-gateway.md) with budgets is
   the control.
3. Maintenance: corpus review, eval upkeep, prompt and schema drift. Estimate
   hours per month and name the owner. This line is why "handover" is a
   cost decision, not a ceremony.
4. The do-nothing line: what the current process already costs. Only
   measured current costs belong here - it is the baseline the ticket data
   gives you, not an invented catastrophe.

## The benefit lines that survive scrutiny

- Handle-time savings: minutes saved times volume times loaded rate, every
  factor sourced from the ticket system.
- Escalation relief: supervisor minutes returned, from the escalation rate.
- Error-rate change: only where errors are counted today.
- Anything else a stakeholder proposes goes in the business case as a
  hypothesis with a measurement plan, not as a number.

## The three honesty rules

1. Every input carries its source: measured (from a named system on a named
   date), scenario (a teaching case input), or estimate (with its basis).
   Unsourced numbers are removed, not debated.
2. The output is a range, not a point. The sensitivity band shows which
   assumption dominates; if the band straddles never, the decision is a
   judgment call and the document says so.
3. Measured outcomes and hypothetical projections never share a table. The
   customer-impact report template has separate sections for each, and the
   projection section links the baseline it would be measured against.

## Worked example

The [Meridian business impact document](../case-studies/meridian-docs/18-business-impact.md)
works the scenario inputs end to end, and running
`python3 customer/roi/roi_calculator.py` prints the same arithmetic with every
source label attached. The numbers are scenario inputs; the discipline is the
deliverable.
