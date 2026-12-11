# Lesson 34 - Ground truth: building the measuring stick

This lesson is for people whose evaluations return numbers nobody trusts. You get where ground truth comes from at a real customer.

## The plain version

Ground truth is the answer key: known correct outputs for a sample of real cases. At a customer it comes from three places - their historical resolved cases, their domain experts labeling a sample you select, and their own downstream systems catching errors. The expert-sampling approach is the one you will run most: choose twenty to fifty real cases, have the customer's people mark what should have happened, and hold a portion back so nobody tunes to the whole key. This guide's expert practicum makes holdout discipline an explicit gate, and the audit trail shows the same practice applied to this repository's own datasets.

## In your work

Draft a one-page ground-truth plan for a hypothetical deployment: case source, labeler, sample size, holdout share, and refresh cadence. One page, real names for the labeler roles.
