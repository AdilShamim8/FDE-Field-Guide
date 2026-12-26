# Exercise 1: the email-to-SAP bridge

A synthetic scenario for practice. Produce the listed outputs, then compare with the
[worked solution](solutions/01-email-to-sap-solution.md).

## Scenario

A mid-size manufacturer (synthetic) receives purchase-order confirmations from
roughly 60 suppliers as emails with attachments: CSV, PDF exports from the
suppliers' own systems, and occasionally free text. A clerk opens each email, types
the header fields into SAP, and files the attachment. Volume is around 120 emails per
day; a peak day reaches 300. The clerk role has had three people in two years; each
trained the next informally.

Constraints, as verified in the scenario's discovery:

- SAP access exists through a tested RFC interface with a 30-connection pool and a
  hard 3-second per-call budget shared with two existing integrations.
- The mail system can push new-mail webhooks; it cannot host any code.
- Supplier CSVs drift: columns reorder, names change case, and one supplier
  concatenates the currency into the amount field.
- The plant runs a 22:00-02:00 batch window; uploads must finish inside it.
- No supplier will change their export format. This was asked; the answer was no.

## Required outputs

1. A boundary diagram: mail system, your component, SAP, and the failure paths.
2. A requirements list (numbered, testable) covering the happy path, the malformed
   CSV, the duplicate email, and the batch window.
3. A decision record for the parse-and-transform approach, with one rejected
   alternative and the specific reason.
4. A failure-and-recovery matrix: what breaks, how it is detected, what happens to
   the in-flight email.

## Grading notes

The strong solution does the arithmetic on the connection pool before choosing an
architecture (120-300 items against a shared 3-second budget), handles the duplicate
email with an idempotency key rather than optimism, and puts the malformed supplier
row in front of a human instead of a heuristic. It states what it does not know and
how it would measure it.
