"""Scope resolution: the caller-role to document-scope authorization model.

Implements the pre-retrieval filtering architecture from
system-design/08-rag-architecture.md and exercise 02: the requester's resolved
scope is applied to the candidate set BEFORE ranking, so an out-of-scope
document can never reach generation or a citation. Roles here are a simulated
registry for offline teaching - in a real deployment this resolves from
authenticated identity (see AUDIT.md for the boundary).
"""

from typing import Dict, FrozenSet, Optional

from meridian.synthetic_data import GENERAL_SCOPE, RESTRICTED_SCOPE

ROLE_SCOPES: Dict[str, FrozenSet[str]] = {
    "agent": frozenset({GENERAL_SCOPE}),
    "supervisor": frozenset({GENERAL_SCOPE, RESTRICTED_SCOPE}),
    "admin": frozenset({GENERAL_SCOPE, RESTRICTED_SCOPE}),
    # "anonymous" intentionally absent: no scope, no documents.
}


class ScopeResolver:
    """Resolves a caller's role to the set of document scopes they may see."""

    def __init__(self, role_registry: Optional[Dict[str, str]] = None):
        self._registry = dict(role_registry or {})

    def set_role(self, caller: str, role: str) -> None:
        self._registry[caller] = role

    def role_of(self, caller: str) -> str:
        return self._registry.get(caller, "anonymous")

    def scopes_of(self, caller: str) -> FrozenSet[str]:
        return ROLE_SCOPES.get(self.role_of(caller), frozenset())

    def can_access(self, caller: str, doc_scope: str) -> bool:
        """The single enforcement point: scope membership is checked here."""
        return doc_scope in self.scopes_of(caller)

    def filter_documents(self, caller: str, documents):
        """Pre-retrieval filtering: only in-scope documents pass to the index."""
        return [d for d in documents if self.can_access(caller, d["scope"])]
