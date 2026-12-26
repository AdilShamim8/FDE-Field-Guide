# Discovery call simulation

A deterministic, offline simulation of a first discovery conversation with an
operations lead at a synthetic logistics company. The scenario, stakeholder, and
numbers are authored teaching material, not a real customer.

## What it teaches

- Questions reveal verified facts; solution-first questions create assumptions.
- A problem statement is complete only when problem, evidence, frequency, outcome,
  and decider are all verified.
- Scores are reproducible: the same moves produce the same transcript and verdict.

## Run it

- Interactive, from this directory: `python3 discovery_sim.py`
- Scored programmatically:

```python
from customer.simulation.discovery_sim import Simulation

sim = Simulation()
for q in ("q_walkthrough", "q_frequency", "q_evidence", "q_outcome", "q_decider"):
    sim.ask(q)
print(sim.finish())
```

## Tests

`python3 -m pytest tests/test_discovery_sim.py -q` covers the fact ladder,
assumption penalties, missing-fact verdicts, and determinism.

## Related documents

- [The requested feature and the underlying problem](../06-request-vs-problem.md) - the skill this simulation drills
- [Discovery interview template](../templates/discovery-interview-template.md) - the real-world version of this call
