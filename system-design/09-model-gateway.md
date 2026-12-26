# Model gateway architecture

Reviewed 2026-12-26. Enterprise AI needs one chokepoint where model calls are
authenticated, budgeted, logged, and failed over. That chokepoint is the model
gateway. This chapter defines it as an architecture component; the case-study
implementation in this repository provides a runnable, tested teaching version.

## Why a gateway exists

Without a gateway, every module holds provider credentials, sets its own retries,
and answers to no budget. The enterprise consequences: leaked keys in application
config, one runaway loop consuming the month's inference budget, and no single
place to prove what was sent to which provider when compliance asks. The gateway
turns scattered provider calls into one governed boundary.

## Responsibilities

1. Credential custody. Provider keys live in the gateway's secret store only.
   Application code authenticates to the gateway with the customer's existing
   identity mechanism; the gateway never exposes provider credentials downstream.
2. Budget and rate enforcement. Per-team and per-workflow budgets with hard stops;
   per-identity rate limits with the same 429 contract as any other enterprise
   API. Budget exhaustion is a documented error, not a surprise bill.
3. Routing and fallback. Route by workload: classification to the small model,
   drafting to the frontier model, with an explicit fallback chain when a provider
   degrades. Routing rules are configuration, reviewed like code.
4. Audit logging. Every call logs identity, model, token counts, latency, and
   outcome, with redaction at write time. Logs answer the compliance question:
   what data went to which provider, when, under what authority.
5. Policy hooks. A pre-call hook for prompt screening and a post-call hook for
   output checks, so injection defenses and disclosure filters are enforced in one
   place rather than per module.

## Failure behavior

The gateway is on the critical path, so its own failure modes need design: reject
closed for authentication failures (no anonymous calls), fail open only for
non-generative utility routes, and degrade to the deterministic fallback chain
documented in the runbook. A gateway outage must not mean silent model access from
anywhere - that is the failure it exists to prevent.

## What a gateway is not

It is not a model router for its own sake, not a prompt template manager, and not
an evaluation harness; those are separate concerns with separate owners. The
smallest useful gateway is one that does custody, budget, and audit well.

## Related documents

- [RAG architecture](08-rag-architecture.md) - the workload a gateway fronts
- [Security and compliance](../engineering/05-security-and-compliance.md) - credential and audit discipline
- [Agents and tools](../ai/02-agents-and-tools.md) - the tool-execution boundary this pattern extends

## Further reading

- [OpenAI Agents SDK docs](https://openai.github.io/openai-agents-python/) - the provider-side interface a gateway fronts
- [OWASP GenAI project](https://genai.owasp.org/) - the threat classes the policy hooks address (page bot-blocks automated fetch; verified via search 2026-12-26)
