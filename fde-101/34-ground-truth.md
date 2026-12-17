# Lesson 34 - Ground truth: building the measuring stick

This lesson is for people whose evaluations return numbers nobody trusts. You get where ground truth comes from at a real customer.

## The plain version

Ground truth is the answer key: known correct outputs for a sample of real cases. At a customer it comes from three places - their historical resolved cases, their domain experts labeling a sample you select, and their own downstream systems catching errors. The expert-sampling approach is the one you will run most: choose twenty to fifty real cases, have the customer's people mark what should have happened, and hold a portion back so nobody tunes to the whole key. This guide's expert practicum makes holdout discipline an explicit gate, and the audit trail shows the same practice applied to this repository's own datasets.

## In your work

Draft a one-page ground-truth plan for a hypothetical deployment: case source, labeler, sample size, holdout share, and refresh cadence. One page, real names for the labeler roles.

## Related documents

- [Lesson 33](33-evaluation-core.md) - the previous lesson in the course
- [Lesson 35](35-failure-modes.md) - the next lesson in the course
- [FDE 101 home](../fde-101/README.md) - the course index and how the four parts connect
- [Glossary](../GLOSSARY.md) - plain definitions of the terms this lesson uses
- [Expert practicum](../learning-paths/expert-fde-practicum.md) - the guide's holdout and evaluation gates

## Further reading

- [OpenAI Evals](https://github.com/openai/evals/tree/8eac7a7de5215c907fbddc30efdaf316913eccdd) - evaluation framework and data practices, accessed in earlier ledgers

Sources for this lesson were verified 2026-12-11; where a figure carries its own date, that date governs.
