# Lesson 35 - Failure modes: what breaks at customers

This lesson for people who plan for success only. You get the standard failure catalog and where to practice handling it.

## The plain version

The recurring LLM-system failures: hallucinated specifics (names, numbers, quotes that never existed), silent degradation when upstream data shifts, overconfidence on out-of-scope questions, and latency or cost blowouts under real load. The guide's troubleshooting section covers diagnosis approaches, and its case-study collection includes a documented observed-failure investigation from this repository's own development. The professional rule: a deployment is defined by what it does when inputs are wrong, not when they are right.

## In your work

Take your Lesson 32 mini-retrieval build and attack it: ask about a document that is not there, corrupt one chunk, exceed the context. Write the behavior you want in each case, then implement the cheapest guardrail for the worst one.

## Related documents

- [Lesson 34](34-ground-truth.md) - the previous lesson in the course
- [Lesson 36](36-security-basics.md) - the next lesson in the course
- [FDE 101 home](../fde-101/README.md) - the course index and how the four parts connect
- [Glossary](../GLOSSARY.md) - plain definitions of the terms this lesson uses
- [Troubleshooting](../troubleshooting/README.md) - the guide's diagnosis and incident-response chapters
- [Failure stories](../case-studies/03-failure-stories.md) - a real observed-failure investigation

## Further reading

- [OWASP GenAI LLM Top 10](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10/tree/9253e38ade58e959b531c0c5c9a4842272c9cd0e) - the security failure catalog for LLM apps, pinned in earlier ledgers

Sources for this lesson were verified 2026-12-11; where a figure carries its own date, that date governs.
