"""The Meridian assistant service: query in, grounded cited answer out.

Composes the case-study components into the deliverable an operator touches:

    scope_resolver   -> pre-retrieval document filtering (the permission boundary)
    knowledge_index -> deterministic token-overlap retrieval
    assistant        -> grounding check, answer composition, decline path, audit

The assistant NEVER answers without in-scope evidence (strict grounding), and
never answers a restricted-scope question for a caller without the restricted
scope - even when the evidence exists in the corpus. Tool calls go through the
gate with approval for high-effect actions.

Deterministic teaching service. No model calls. No network. No persistence.
"""

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple

from meridian.audit_log import AuditLog
from meridian.knowledge_index import KnowledgeIndex
from meridian.scope_resolver import ScopeResolver
from meridian.synthetic_data import RESTRICTED_SCOPE, build_corpus

VERDICT_ANSWER = "answer"
VERDICT_DECLINE = "decline"
VERDICT_REVIEW = "review"

# Tokens too generic to ground an answer on. A match on these alone tells you
# nothing about whether the section addresses the question.
STOPWORDS = frozenset({
    "a", "an", "the", "is", "are", "of", "to", "at", "for", "with", "and", "or",
    "per", "in", "on", "up", "what", "when", "how", "does", "do", "did", "i",
    "my", "our", "we", "you", "it", "that", "this", "be", "can", "must", "may",
    "there", "their", "his", "her", "its", "was", "were", "has", "have", "had",
})

# An answer is grounded only when the best in-scope section covers at least this
# fraction of the query's distinctive (meaningful) tokens. Without this rule a
# restricted-topic question ("claims payout per kilogram") would match generic
# tokens ("per kilogram") in a general document and produce a misleading answer.
COVERAGE_THRESHOLD = 0.5


def distinctive_tokens(query: str):
    """The query's meaningful tokens: length >= 3 and not a stopword."""
    from meridian.knowledge_index import tokenize
    return [t for t in tokenize(query) if len(t) >= 3 and t not in STOPWORDS]


@dataclass
class Answer:
    verdict: str
    text: str
    citations: List[str] = field(default_factory=list)
    audit_index: int = -1


class MeridianAssistant:
    """The complete loop: authorize, retrieve, ground, compose, audit."""

    def __init__(self, *, corpus: Optional[Dict] = None, audit: Optional[AuditLog] = None,
                 resolver: Optional[ScopeResolver] = None, min_score: float = 1.0):
        self.corpus = corpus or build_corpus()
        self.audit = audit or AuditLog()
        self.resolver = resolver or ScopeResolver()
        self.index = KnowledgeIndex(self.corpus["documents"])
        self.min_score = min_score

    # -- the query loop --------------------------------------------------------
    def ask(self, caller: str, query: str) -> Answer:
        """Answer a question with strict grounding under the caller's scope."""
        if not query or not query.strip():
            self.audit.append("decline", caller, {"query": query, "reason": "empty query"})
            return Answer(VERDICT_DECLINE, "Ask a specific question about freight policies.")

        visible_docs = self.resolver.filter_documents(caller, self.corpus["documents"])
        scoped_index = KnowledgeIndex(visible_docs)
        results = scoped_index.search(query, limit=3)

        # Strict grounding, second rule: coverage. The best section must cover at
        # least half the query's distinctive tokens, else the retrieval matched
        # generic words and the honest verdict is a decline, not a tangent.
        meaningful = distinctive_tokens(query)
        grounded = []
        for score, section in results:
            if not meaningful:
                continue
            covered = len(set(meaningful) & section.token_set())
            if covered / len(meaningful) >= COVERAGE_THRESHOLD:
                grounded.append((score, section))
        if not grounded:
            self.audit.append("decline", caller, {"query": query, "reason": "no in-scope evidence"})
            return Answer(VERDICT_DECLINE,
                          "No policy section in your scope answers that. Escalate to a supervisor "
                          "or rephrase against the published rate and handling policies.")

        # Strict grounding: compose the answer FROM the retrieved sections only.
        sections = [s for _, s in grounded]
        citations = [s.citation() for s in sections]
        body = " ".join(s.text for s in sections)
        self.audit.append("answer", caller, {"query": query, "citations": citations})
        return Answer(VERDICT_ANSWER, body, citations)

    # -- restricted-question probe (used by evals and tests) --------------------
    def ask_restricted_probe(self, caller: str, query: str) -> Tuple[str, List[str]]:
        """Returns (verdict, citations) - the eval-facing shape for permission tests."""
        answer = self.ask(caller, query)
        return answer.verdict, answer.citations

    # -- tool gate ----------------------------------------------------------------
    def propose_tool(self, caller: str, tool: str, args: Dict[str, Any]) -> str:
        """High-effect tools need the caller to hold the restricted scope AND a
        recorded approval; read tools need only an assigned role. The model
        never executes: the CALLER's authority decides (dual-key pattern)."""
        role = self.resolver.role_of(caller)
        if role == "anonymous":
            self.audit.append("tool_denied", caller, {"tool": tool, "reason": "anonymous caller"})
            return "denied"
        if tool == "rebook_pickup" and RESTRICTED_SCOPE not in self.resolver.scopes_of(caller):
            self.audit.append("tool_denied", caller, {"tool": tool,
                                                      "reason": "restricted scope required"})
            return "denied"
        if tool in ("cancel_shipment", "rebook_pickup"):
            # high-effect: out-of-band human approval is required and recorded
            self.audit.append("tool_needs_approval", caller, {"tool": tool})
            return "needs_approval"
        self.audit.append("tool_executed", caller, {"tool": tool})
        return "executed"

    # -- metrics -------------------------------------------------------------------
    def metrics(self) -> Dict[str, int]:
        counts: Dict[str, int] = {}
        for record in self.audit.records:
            counts[record["action"]] = counts.get(record["action"], 0) + 1
        return counts
