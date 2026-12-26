"""Tests: the synthetic corpus is deterministic, complete, and labeled synthetic."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from meridian.synthetic_data import (
    GENERAL_SCOPE, RESTRICTED_SCOPE, build_corpus, build_customers, to_json)


def test_corpus_is_deterministic():
    first, second = build_corpus(), build_corpus()
    assert first == second
    assert to_json() == to_json()


def test_corpus_carries_synthetic_labels():
    meta = build_corpus()["meta"]
    assert "synthetic" in meta["company"]
    assert "teaching material" in meta["note"]


def test_every_document_section_has_doc_scope_and_text():
    for doc in build_corpus()["documents"]:
        assert doc["scope"] in (GENERAL_SCOPE, RESTRICTED_SCOPE)
        for section_id, text in doc["sections"]:
            assert section_id and text


def test_restricted_corpus_exists_but_is_minority():
    scopes = [d["scope"] for d in build_corpus()["documents"]]
    assert scopes.count(RESTRICTED_SCOPE) >= 2
    assert scopes.count(RESTRICTED_SCOPE) < scopes.count(GENERAL_SCOPE)


def test_customers_and_shipments_are_generated():
    corpus = build_corpus()
    assert len(corpus["customers"]) == 8
    assert len(corpus["shipments"]) == 40
    ids = {c["customer_id"] for c in corpus["customers"]}
    assert all(s["customer_id"] in ids for s in corpus["shipments"])
