"""Tests: retrieval mechanics - scoring, ordering, honest empty results."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from meridian.knowledge_index import KnowledgeIndex, tokenize


def test_tokenize_lowercases_and_strips_punctuation():
    assert tokenize("Same-Day pickup, cutoff is 14:00!") == [
        "same", "day", "pickup", "cutoff", "is", "14", "00"]


def test_search_finds_relevant_sections():
    index = KnowledgeIndex.from_corpus()
    results = index.search("same day pickup cutoff", limit=2)
    assert results
    top = results[0][1]
    assert top.section_id.startswith("pickup.")


def test_search_scores_rank_relevant_above_tangential():
    index = KnowledgeIndex.from_corpus()
    results = index.search("dangerous goods packaging label", limit=3)
    ids = [s.section_id for _, s in results]
    assert "dg.packaging" in ids
    assert ids[0].startswith("dg.")


def test_no_overlap_returns_empty_not_garbage():
    index = KnowledgeIndex.from_corpus()
    assert index.search("zebra quantum tango") == []


def test_empty_query_returns_empty():
    index = KnowledgeIndex.from_corpus()
    assert index.search("   ") == []


def test_citation_lookup_exists():
    index = KnowledgeIndex.from_corpus()
    results = index.search("claims filing deadline")
    assert results
    assert index.contains_citation(results[0][1].citation())
    assert not index.contains_citation("POL-999 nope.missing")
