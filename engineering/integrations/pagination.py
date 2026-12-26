"""Pagination strategies for enterprise list endpoints.

Offset pagination is simple but unstable under concurrent writes; cursor
(keyset) pagination pages by a stable ordering key so rows inserted mid-crawl
cannot shift earlier pages. Both are taught in system-design/05-api-architecture.md.
This module implements both against an injected store so tests run offline.
"""

from typing import Any, Callable, Dict, List, Optional, Tuple

Page = List[Dict[str, Any]]


def offset_page(store, offset=0, limit=100):
    """One page by row offset. Duplicates/misses are possible on live data."""
    return store[offset:offset + limit]


class CursorPager:
    """Keyset pagination over a store ordered by (sort_key, id).

    encode/decode: injectable cursor codecs (tests use the built-ins).
    The cursor is opaque to the caller and stable across inserts that sort
    after it.
    """

    def __init__(self, sort_key="updated_at", tiebreaker="id", limit=100):
        self.sort_key = sort_key
        self.tiebreaker = tiebreaker
        self.limit = limit

    def encode(self, row):
        return f"{row[self.sort_key]}|{row[self.tiebreaker]}"

    def decode(self, cursor):
        sort_value, tie = cursor.split("|", 1)
        if self.tiebreaker == "id":
            tie = int(tie)
        return sort_value, tie

    def page(self, store: Page, cursor: Optional[str] = None):
        """Return (rows, next_cursor). next_cursor is None when exhausted."""
        if cursor:
            sort_value, tie = self.decode(cursor)
            rows = [r for r in store
                    if (r[self.sort_key], r[self.tiebreaker]) > (sort_value, tie)]
        else:
            rows = list(store)
        rows.sort(key=lambda r: (r[self.sort_key], r[self.tiebreaker]))
        window = rows[:self.limit]
        next_cursor = self.encode(window[-1]) if len(rows) > self.limit else None
        return window, next_cursor

    def crawl(self, store: Page, max_pages=1000):
        """Yield every page until exhausted; guards against cursor loops."""
        cursor = None
        seen_cursors = set()
        for _ in range(max_pages):
            rows, cursor = self.page(store, cursor)
            if not rows:
                return
            yield rows
            if cursor is None:
                return            # final page reached; nothing left after it
            if cursor in seen_cursors:
                raise RuntimeError("pagination loop detected")
            seen_cursors.add(cursor)
        raise RuntimeError("pagination exceeded max_pages; store too large or cursor broken")
