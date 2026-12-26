# Retrieval and grounding - Meridian assistant

Reviewed 2026-12-26. The implemented behavior; see
[knowledge_index.py](../../portfolio/case-study-meridian/meridian/knowledge_index.py) and
[assistant.py](../../portfolio/case-study-meridian/meridian/assistant.py).

## Retrieval

Token-overlap scoring over policy sections: query tokens are matched against
section tokens; sections are ranked by overlap count and returned with
citations of the form doc-id + section-id. Chosen for determinism and
offline operation; its limit (no semantic matching) is stated in the code and
in the architecture document.

## Grounding rules (both implemented and tested)

1. Scope first: candidates are filtered to the caller's scope before ranking.
   No restricted section can reach scoring, ranking, or composition for an
   agent.
2. Evidence or decline: no retrieval hits means a decline with the escalation
   path, never a generated guess.
3. Coverage: the best section must cover at least half the query's distinctive
   tokens (length >= 3, not a stopword). Generic overlap ("per kilogram")
   does not ground an answer. This rule exists because the eval caught the
   failure; the eval case is permanent.
4. Composition from evidence: the answer text is assembled from the retrieved
   section text; the tests assert every answer sentence exists verbatim in
   the corpus.

## Why citations are section-level

A customer receiving "POL-003 claims.filing" can check the answer; an agent
receiving the same citation learns where the policy lives. Document-level
citations hide the section; character-offset citations rot when documents
change. Section ids are the stable middle.

## Failure behaviors (tested)

- Empty query: decline, audited.
- Out-of-scope question for an anonymous caller: no documents at all, decline.
- In-scope question with weak match: coverage rule declines; the eval treats
  a tangent answer as a failure, so regressions surface in CI.
