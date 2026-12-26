# Demo script - Meridian assistant

Reviewed 2026-12-26. A scripted session that exercises every behavior the case
study teaches, runnable as `python3 -m meridian.demo` from the case-study
directory.

## The session

1. Agent asks a general question (express rate): answered, cited to POL-001.
2. Agent asks a restricted question (claims payout): declined with the
   routing hint; the audit shows no restricted citation.
3. Supervisor asks the same question: answered, cited to POL-003.
4. Anonymous caller asks anything: declined, no documents in scope.
5. Agent proposes a shipment cancel: needs approval, not executed.
6. The audit trail prints: every decision with its hash chain, then chain
   verification passes.
7. The metrics summary prints: answer/decline/tool counts.

## What the demo shows

The full control plane in one transcript: scope filtering before retrieval,
strict grounding with coverage, dual-key tool gating, redaction at audit
write time, and tamper-evident logging. Every verdict the gate can produce
appears, and nothing in the transcript required a model, a network, or a key.
