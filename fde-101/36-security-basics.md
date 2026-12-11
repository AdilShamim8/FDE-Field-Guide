# Lesson 36 - Security basics for deployments

This lesson is for people who will handle customer credentials and data. You get the minimum bar and the reference.

## The plain version

At a customer site you touch their credentials, their network, and their data rules. The minimum bar: secrets never in code or logs, least-privilege API keys, customer data stays inside the agreed boundary, and every access path documented. The OWASP GenAI LLM Top 10 is the standard reference for LLM-specific risks - prompt injection, sensitive-data disclosure, excessive agency. The guide's engineering section covers the same practices as chapters. This is also interview material: expect a scenario question about a leaked key or a poisoned document collection.

## In your work

Audit one project of yours against the OWASP Top 10 list and write the two worst gaps with fixes. Twenty minutes, and you will reuse the answer for years.
