# Interactive mock rounds

The runnable half of interview preparation (gap H2): scenario-driven practice
rounds that score your reasoning against rubrics, offline and deterministic.
The chapters provide the knowledge; the simulator drills the recall under
the same rubric wording a real interviewer would recognize.

- [Build versus buy chapter](../20-build-vs-buy-round.md) - the frame, worked prompts, mistakes, rubric
- [Business impact chapter](../21-business-impact-round.md) - the measurement-plan answer shape

Run from `interviews/simulators`:

```bash
python3 mock_round.py --list
python3 mock_round.py --scenario build-vs-buy
python3 mock_round.py --scenario build-vs-buy --reveal
python3 -m pytest tests/test_mock_round.py -q
```

The scenarios and rubric wording are authored practice material, following
the repository's standing boundary: no affiliation with or claim about any
company's actual interview process.
