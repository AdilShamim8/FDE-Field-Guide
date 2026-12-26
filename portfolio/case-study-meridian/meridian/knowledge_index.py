"""Knowledge index: token-overlap retrieval over the synthetic policy corpus.

A deterministic retriever in the spirit of the reference project's approach
(no embedding model, no BM25): section text is tokenized, queries are scored by
overlap, and candidates are returned with their documents. The index receives
ALREADY scope-filtered documents (pre-retrieval filtering); it adds no
authorization of its own - the boundary lives in scope_resolver.

Honest limits: token overlap is a teaching retriever. It has no semantic
matching; its scores are frequency counts, not relevance probabilities.
"""

import re
from typing import Dict, List, Tuple

from meridian.synthetic_data import build_corpus

TOKEN_RE = re.compile(r"[a-z0-9]+")


def tokenize(text: str) -> List[str]:
    return TOKEN_RE.findall(text.lower())


class Section:
    """One retrievable unit: a (doc, section_id, text) triple."""

    __slots__ = ("doc_id", "doc_title", "section_id", "text")

    def __init__(self, doc_id, doc_title, section_id, text):
        self.doc_id = doc_id
        self.doc_title = doc_title
        self.section_id = section_id
        self.text = text

    def citation(self) -> str:
        return f"{self.doc_id} {self.section_id}"

    def token_set(self):
        return set(tokenize(self.text))

    def __repr__(self):
        return f"Section({self.citation()!r})"


class KnowledgeIndex:
    """Build over a corpus dict (see synthetic_data.build_corpus)."""

    def __init__(self, documents: List[Dict]):
        self.sections: List[Section] = []
        for doc in documents:
            for section_id, text in doc["sections"]:
                self.sections.append(Section(doc["doc_id"], doc["title"],
                                              section_id, text))

    @classmethod
    def from_corpus(cls, corpus=None):
        return cls((corpus or build_corpus())["documents"])

    def search(self, query: str, limit: int = 3) -> List[Tuple[float, Section]]:
        """Score sections by token overlap; returns (score, section) sorted desc.

        Empty query or zero overlap returns [] - the caller treats that as
        "no evidence in scope" and declines.
        """
        query_tokens = set(tokenize(query))
        if not query_tokens:
            return []
        scored = []
        for section in self.sections:
            overlap = len(query_tokens & section.token_set())
            if overlap > 0:
                scored.append((float(overlap), section))
        scored.sort(key=lambda pair: (-pair[0], pair[1].citation()))
        return scored[:limit]

    def contains_citation(self, citation: str) -> bool:
        return any(s.citation() == citation for s in self.sections)
