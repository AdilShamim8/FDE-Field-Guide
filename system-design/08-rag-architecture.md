# Retrieval-augmented generation architecture

Reviewed 2026-12-26. RAG is the most requested FDE workload: connect the customer's
documents to a model so answers cite the source of truth. Most RAG failures are
architecture failures: permissions ignored at retrieval time, evaluation missing
entirely, or a corpus nobody owns. This chapter is the architecture layer; the
[reference implementation](../portfolio/reference-project/README.md) in this repository
implements the deterministic retrieval half (no model calls) with tested failure
boundaries.

## The pipeline as stages

Index: ingest, chunk, embed or index, store with metadata. Retrieve: query
transformation, candidate generation, ranking, assembly. Generate: prompt assembly
with citations, model call, response validation. Each stage has its own failure
modes and its own tests; a RAG system is a pipeline of small systems, not one
component.

## The five architecture decisions

1. Corpus governance before intelligence. Who owns each document set, what is its
   access scope, when is it stale? An answer citing a revoked document is a security
   incident, not a quality bug. The index stores the source's permission scope and
   the sync date; retrieval filters by the requester's scope before ranking.
2. Chunking follows retrieval goals, not storage convenience. Chunk on document
   structure (headings, sections), keep the parent reference so citations can show
   context, and test chunk boundaries on real documents - the reference project's
   chunker tests demonstrate the overlap-budget failure class.
3. Candidate generation matches the corpus. Dense retrieval needs an embedding
   model the customer's compliance boundary permits; sparse retrieval needs no
   model at all and is the honest baseline. Hybrid retrieval with reciprocal rank
   fusion is the default recommendation when the corpus is mixed. The reference
   project's token-overlap retriever exists precisely so the pipeline can be tested
   without a model.
4. Ranking and grounding are separate. Ranking orders candidates; grounding decides
   whether the answer is supported by what was retrieved. Strict grounding with no
   evidence routes to review - the reference project's strict-mode behavior - and
   that routing is a security control, not a quality knob.
5. Evaluation is part of the architecture. A golden set of question, expected
   documents, expected verdict (answerable, unanswerable, needs-review); automated
   checks for grounding and required citations; drift monitors on the corpus. The
   reference project's eval harness is the pattern: regression contracts, not vibes.

## Permission boundaries

Enforce permissions at retrieval, not generation: filter candidates by the
requester's scope before ranking, so a permitted answer cannot leak through a
permissive prompt. The [security chapter](../engineering/05-security-and-compliance.md)
covers the threat classes; the architecture rule is that the retrieval API takes the
requester's scope as a first-class input and the index carries scope metadata per
chunk.

## Cost and latency shape

Retrieval is cheap and scales with the corpus; generation dominates cost and
latency. Architect for the cache: repeated questions over a slow-changing corpus
benefit from answer caching keyed on the retrieval set, not on the raw question
string. Put the model spend in a model gateway (the next chapter in this section) so
budgets are enforceable.

## Related documents

- [Reference architectures](02-reference-architectures.md) - the shapes RAG lands in
- [Evaluation and testing](../ai/03-evaluation-and-testing.md) - the golden-set discipline
- [LLM application patterns](../ai/01-llm-application-patterns.md) - the generation half

## Further reading

- [AI Engineering](https://learning.oreilly.com/library/view/ai-engineering/9781098166298/) - Chip Huyen, O'Reilly; the evaluation-first RAG discipline
- [Designing Machine Learning Systems](https://www.oreilly.com/library/view/designing-machine-learning/9781098107956/) - O'Reilly; pipeline-stage thinking
