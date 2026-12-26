"""OAuth 2.0 client-credentials token manager with refresh-ahead caching.

Teaching implementation of the token-lifecycle pattern from
engineering/02-apis-and-integrations.md: fetch a token from an authorization
server, cache it, refresh before expiry (never on the request path), stay
thread-safe, and fail closed on auth errors. No network is required: the
transport is injected, so tests run offline with a fake authorization server.

This is a locally tested teaching implementation, not a production client.
"""

import threading
import time
from typing import Callable, Optional


class OAuthConfigError(RuntimeError):
    """Configuration problem: missing endpoint, id, or secret. Never retried."""


class OAuthServerError(RuntimeError):
    """The authorization server failed; callers may retry with backoff."""


class TokenManager:
    """Caches client-credentials tokens and refreshes ahead of expiry.

    refresh_margin: refresh this many seconds before expiry so a request never
        holds a token that dies mid-flight (default 15% of TTL, min 5s).
    clock/sleep: injected for deterministic tests.
    transport: callable(url, params) -> dict with access_token and expires_in.
    """

    MIN_MARGIN = 5.0

    def __init__(self, token_url, client_id, client_secret, *, refresh_margin=None,
                 transport=None, clock=time.monotonic, sleep=time.sleep):
        if not token_url or not client_id or not client_secret:
            raise OAuthConfigError("token_url, client_id, and client_secret are required")
        self.token_url = token_url
        self.client_id = client_id
        self.client_secret = client_secret
        self.refresh_margin = refresh_margin
        self._transport = transport
        self._clock = clock
        self._sleep = sleep
        self._lock = threading.Lock()
        self._token: Optional[str] = None
        self._expiry = 0.0

    def _margin(self, ttl):
        if self.refresh_margin is not None:
            return self.refresh_margin
        return max(self.MIN_MARGIN, ttl * 0.15)

    def _fetch(self):
        if self._transport is None:
            raise OAuthConfigError("no transport configured for tests or use")
        params = {
            "grant_type": "client_credentials",
            "client_id": self.client_id,
            "client_secret": self.client_secret,
        }
        result = self._transport(self.token_url, params)
        token = result.get("access_token")
        ttl = result.get("expires_in")
        if not isinstance(token, str) or not token:
            raise OAuthServerError("authorization server returned no access_token")
        if not isinstance(ttl, (int, float)) or ttl <= 0:
            raise OAuthServerError("authorization server returned an invalid expires_in")
        return token, float(ttl)

    def get_token(self):
        """Return a valid token, refreshing early if required. Thread-safe."""
        with self._lock:
            now = self._clock()
            if self._token and now < self._expiry:
                return self._token
            token, ttl = self._fetch()
            self._token = token
            self._expiry = now + ttl - self._margin(ttl)
            return token

    def invalidate(self):
        """Drop the cached token (called after a 401). The next get refreshes."""
        with self._lock:
            self._token = None
            self._expiry = 0.0

    def time_until_refresh(self):
        """Seconds until a refresh would be needed (for observability)."""
        with self._lock:
            return max(0.0, self._expiry - self._clock())
