"""Tests for the OAuth token manager: caching, refresh-ahead, thread safety."""

import threading

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from engineering.integrations.oauth_token_manager import (
    OAuthConfigError, OAuthServerError, TokenManager)


class FakeAuthServer:
    """Offline stand-in for an authorization server with a call log."""

    def __init__(self, ttl=3600, fail_first=0):
        self.calls = 0
        self.ttl = ttl
        self.fail_first = fail_first

    def __call__(self, url, params):
        self.calls += 1
        if self.calls <= self.fail_first:
            raise OAuthServerError("server unavailable")
        return {"access_token": f"tok-{self.calls}", "expires_in": self.ttl}


def make(manager_cls=TokenManager, **kw):
    server = FakeAuthServer(**kw)
    now = [1000.0]
    tm = manager_cls("https://auth.example/token", "id", "secret",
                     transport=server, clock=lambda: now[0])
    return tm, server, now


def test_first_get_fetches_once_and_caches():
    tm, server, _ = make()
    assert tm.get_token() == "tok-1"
    assert tm.get_token() == "tok-1"  # cached
    assert server.calls == 1


def test_refreshes_ahead_of_expiry_not_at():
    tm, server, now = make(ttl=1000)
    tm.get_token()                     # margin = max(5, 150) = 150 -> refresh at 850
    now[0] += 849
    assert tm.get_token() == "tok-1"   # still cached
    now[0] += 2
    assert tm.get_token() == "tok-2"   # refreshed ahead of real expiry
    assert server.calls == 2


def test_short_ttl_uses_minimum_margin():
    tm, server, now = make(ttl=10)
    tm.get_token()                     # margin = max(5, 1.5) = 5 -> refresh at 5
    now[0] += 6
    assert tm.get_token() == "tok-2"


def test_invalidate_forces_refetch():
    tm, server, _ = make()
    first = tm.get_token()
    tm.invalidate()
    assert tm.get_token() != first
    assert server.calls == 2


def test_config_error_needs_all_fields():
    for args in (("", "id", "sec"), ("url", "", "sec"), ("url", "id", "")):
        try:
            TokenManager(*args)
            raise AssertionError("expected OAuthConfigError")
        except OAuthConfigError:
            pass


def test_server_error_propagates_for_caller_retry():
    tm, server, _ = make(fail_first=1)
    try:
        tm.get_token()
        raise AssertionError("expected OAuthServerError")
    except OAuthServerError:
        pass
    assert tm.get_token() == "tok-2"   # retry succeeds; state stayed clean


def test_thread_safe_single_fetch_under_contention():
    tm, server, _ = make(ttl=3600)
    results = []
    threads = [threading.Thread(target=lambda: results.append(tm.get_token()))
               for _ in range(20)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert len(set(results)) == 1      # one token, one fetch
    assert server.calls == 1
