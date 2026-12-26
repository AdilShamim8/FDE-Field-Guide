"""Tests: the permission boundary - no scope, no documents, no leaks."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from meridian.scope_resolver import ScopeResolver
from meridian.synthetic_data import GENERAL_SCOPE, RESTRICTED_SCOPE, build_corpus


def make_resolver():
    resolver = ScopeResolver()
    resolver.set_role("agent-a", "agent")
    resolver.set_role("sup-s", "supervisor")
    return resolver


def test_agent_sees_only_general_scope():
    r = make_resolver()
    assert r.scopes_of("agent-a") == frozenset({GENERAL_SCOPE})


def test_supervisor_sees_both_scopes():
    r = make_resolver()
    assert RESTRICTED_SCOPE in r.scopes_of("sup-s")


def test_unknown_caller_is_anonymous_with_no_scope():
    r = make_resolver()
    assert r.role_of("nobody") == "anonymous"
    assert r.scopes_of("nobody") == frozenset()


def test_pre_retrieval_filter_removes_restricted_documents():
    r = make_resolver()
    docs = build_corpus()["documents"]
    visible = r.filter_documents("agent-a", docs)
    assert all(d["scope"] == GENERAL_SCOPE for d in visible)
    assert any(d["scope"] == RESTRICTED_SCOPE for d in docs)   # corpus had them


def test_supervisor_filter_keeps_restricted_documents():
    r = make_resolver()
    docs = build_corpus()["documents"]
    visible = r.filter_documents("sup-s", docs)
    assert any(d["scope"] == RESTRICTED_SCOPE for d in visible)


def test_no_caller_ever_sees_documents_outside_declared_scopes():
    r = make_resolver()
    docs = build_corpus()["documents"]
    for caller in ("agent-a", "sup-s", "total-stranger"):
        for d in r.filter_documents(caller, docs):
            assert r.can_access(caller, d["scope"])
