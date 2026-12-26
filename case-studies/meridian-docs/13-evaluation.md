# Evaluation plan - Meridian assistant

Reviewed 2026-12-26. The runnable harness is [evals.py](../../portfolio/case-study-meridian/meridian/evals.py);
run `python3 -m meridian.evals` from the case-study directory.

## The golden set

Ten cases covering the verdict matrix: five general-scope answers (rates,
dangerous goods, pickup, cold chain, driver hours), two restricted-question
declines for agents, two restricted-question answers for supervisors, one
unanswerable-in-scope probe. Each case pins required citations (must appear)
and forbidden citations (must never appear - the permission assertions).

## Automated checks

- Verdict correctness: the case's expected verdict.
- Citation presence: required documents in the citation list.
- Citation absence: forbidden documents not in the list - the leak check.
- Regression sensitivity: the tests plant a permission regression (agent
  granted supervisor scope) and a grounding regression (declines become
  guesses) and assert the harness FAILS them. A harness that cannot fail its
  own planted regressions is decoration.

## What these evals are not

Regression contracts on synthetic data. They prove the assistant's boundaries
hold; they do not measure real-world answer quality, because there is no real
corpus and no real askers here. A real deployment adds a sampled human review
of production answers on a published cadence, with disagreements feeding the
golden set - that loop is described in the improvement backlog.

## Cadence

The evals run in CI on every push (via the test suite) and before any corpus
change is merged; corpus changes without an eval pass are rejected by the
runbook's change rule.
