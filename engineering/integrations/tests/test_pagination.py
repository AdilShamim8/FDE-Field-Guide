"""Tests for pagination: stability, exhaustion, loop guarding."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from engineering.integrations.pagination import CursorPager, offset_page


def store_of(n, seed_updated=0):
    return [{"id": i, "updated_at": f"2026-12-{seed_updated + i:02d}"} for i in range(n)]


def test_offset_page_slices_store():
    store = store_of(250)
    assert len(offset_page(store, 0, 100)) == 100
    assert len(offset_page(store, 100, 100)) == 100
    assert len(offset_page(store, 200, 100)) == 50


def test_offset_page_unstable_under_insert():
    """The classic failure: an insert mid-crawl shifts every later page."""
    store = [{"id": i, "updated_at": f"d{i:03d}"} for i in range(1, 6)]
    page1 = offset_page(store, 0, 2)              # ids [1, 2]
    store.insert(0, {"id": 0, "updated_at": "d000"})   # new row lands before page 2
    page2 = offset_page(store, 2, 2)              # now ids [2, 3]
    ids_p2 = {r["id"] for r in page2}
    assert ids_p2 == {2, 3}             # id 2 duplicated from page 1; ids 4-5 never seen


def test_cursor_pages_are_insert_stable():
    store = [{"id": i, "updated_at": f"d{i:03d}"} for i in range(1, 6)]
    pager = CursorPager(limit=2)
    seen = []
    cursor = None
    pages = 0
    while True:
        rows, next_cursor = pager.page(store, cursor)
        if not rows:
            break
        seen.extend(r["id"] for r in rows)
        pages += 1
        store.insert(0, {"id": 100 + pages, "updated_at": "d000"})  # inserts mid-crawl
        if next_cursor is None:
            break                       # final partial page reached
        cursor = next_cursor
    assert seen == [1, 2, 3, 4, 5]       # no duplicates, no misses
    assert pages == 3


def test_cursor_exhaustion_returns_none():
    pager = CursorPager(limit=10)
    rows, cursor = pager.page(store_of(5))
    assert len(rows) == 5 and cursor is None


def test_crawl_yields_all_rows_and_guards_loops():
    pager = CursorPager(limit=3)
    total = [r["id"] for page in pager.crawl(store_of(10)) for r in page]
    assert total == list(range(10))
    # loop guard: a codec that always returns the same cursor must stop, not hang
    class Broken(pager.__class__):
        def encode(self, row):
            return "x|1"
        def decode(self, cursor):
            return "0", 0               # sorts before every "2026-.." row: same page forever
    broken_pager = Broken(limit=3)
    try:
        list(broken_pager.crawl(store_of(10)))
        raise AssertionError("expected loop guard")
    except RuntimeError as exc:
        assert "loop" in str(exc)
