# Lesson 35 - Failure modes: what breaks at customers

This lesson for people who plan for success only. You get the standard failure catalog and where to practice handling it.

## The plain version

The recurring LLM-system failures: hallucinated specifics (names, numbers, quotes that never existed), silent degradation when upstream data shifts, overconfidence on out-of-scope questions, and latency or cost blowouts under real load. The guide's troubleshooting section covers diagnosis approaches, and its case-study collection includes a documented observed-failure investigation from this repository's own development. The professional rule: a deployment is defined by what it does when inputs are wrong, not when they are right.

## In your work

Take your Lesson 32 mini-retrieval build and attack it: ask about a document that is not there, corrupt one chunk, exceed the context. Write the behavior you want in each case, then implement the cheapest guardrail for the worst one.
