# Lesson 36 - Security basics for deployments

This lesson is for people who will handle customer credentials and data. You get the minimum bar and the reference.

## The plain version

At a customer site you touch their credentials, their network, and their data rules. The minimum bar: secrets never in code or logs, least-privilege API keys, customer data stays inside the agreed boundary, and every access path documented. The OWASP GenAI LLM Top 10 is the standard reference for LLM-specific risks - prompt injection, sensitive-data disclosure, excessive agency. The guide's engineering section covers the same practices as chapters. This is also interview material: expect a scenario question about a leaked key or a poisoned document collection.

## In your work

Audit one project of yours against the OWASP Top 10 list and write the two worst gaps with fixes. Twenty minutes, and you will reuse the answer for years.

## Related documents

- [Lesson 35](35-failure-modes.md) - the previous lesson in the course
- [Lesson 37](37-deployment-basics.md) - the next lesson in the course
- [FDE 101 home](../fde-101/README.md) - the course index and how the four parts connect
- [Glossary](../GLOSSARY.md) - plain definitions of the terms this lesson uses
- [Engineering section](../engineering/README.md) - the guide's security and infrastructure chapters

## Further reading

- [OWASP GenAI LLM Top 10](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10/tree/9253e38ade58e959b531c0c5c9a4842272c9cd0e) - the current security catalog, pinned in earlier ledgers

Sources for this lesson were verified 2026-12-11; where a figure carries its own date, that date governs.
