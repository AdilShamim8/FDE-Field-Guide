"""Tests for the CRM connector: mapping, quarantine, throttle, breaker guard."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from engineering.integrations.crm_connector import (
    CrmError, CrmConnector, RateLimiter, SchemaMap, normalize_country, normalize_email)
from engineering.integrations.oauth_token_manager import TokenManager


def make_connector(rate_per_s=100.0, burst=100, transport=None, clock=None, sleep=None):
    now = [0.0]
    server_calls = []

    def default_transport(path, token, payload):
        server_calls.append((path, token, payload))
        return {"status": "ok", "id": f"crm-{len(server_calls)}"}

    tm = TokenManager("https://auth.example/token", "id", "secret",
                      transport=lambda url, params: {"access_token": "t1", "expires_in": 3600},
                      clock=lambda: now[0])
    schema = SchemaMap({
        "email": ("email", normalize_email, True),
        "country_code": ("country", normalize_country, False),
        "account_name": ("company", str.title, True),
    })
    connector = CrmConnector(token_manager=tm, transport=transport or default_transport,
                             schema_map=schema, rate_per_s=rate_per_s, burst=burst,
                             clock=lambda: now[0], sleep=sleep or (lambda s: None))
    return connector, server_calls, now


def test_schema_map_applies_transforms():
    schema = SchemaMap({
        "email": ("email", normalize_email, True),
        "country_code": ("country", normalize_country, False),
    })
    out = schema.apply({"email": "  User@Example.COM ", "country": "uk"})
    assert out == {"email": "user@example.com", "country_code": "GB"}


def test_missing_required_field_reports_all_errors():
    schema = SchemaMap({"email": ("email", None, True), "name": ("name", None, True)})
    with pytest.raises(CrmError) as exc:
        schema.apply({"email": None, "name": None})
    assert "email" in str(exc.value) and "name" in str(exc.value)


def test_invalid_record_is_quarantined_not_raised():
    connector, calls, _ = make_connector()
    result = connector.push_record({"company": "acme", "email": None})
    assert result["status"] == "quarantined"
    assert connector.quarantine and "email" in connector.quarantine[0][1]
    assert calls == []                            # never sent to the CRM


def test_valid_record_upserts_with_bearer_token():
    connector, calls, _ = make_connector()
    result = connector.push_record({"email": "a@b.com", "company": "acme corp"})
    assert result["status"] == "ok"
    path, token, payload = calls[0]
    assert token == "t1" and payload["email"] == "a@b.com"


def test_rate_limiter_throttles_at_capacity_not_at_rate():
    connector, calls, _ = make_connector(rate_per_s=0.0, burst=2)
    assert connector.push_record({"email": "a@b.com", "company": "x"})["status"] == "ok"
    assert connector.push_record({"email": "c@d.com", "company": "x"})["status"] == "ok"
    result = connector.push_record({"email": "e@f.com", "company": "x"})
    assert result["status"] == "throttled"
    assert len(calls) == 2                         # third call never left the client


def test_breaker_guards_the_crm_and_reports_open():
    def flaky(path, token, payload):
        raise ConnectionError("crm down")
    connector, calls, _ = make_connector(transport=flaky)
    for _ in range(3):                             # threshold: 3 failures opens
        assert connector.push_record({"email": "a@b.com", "company": "x"})["status"] != "ok"
    result = connector.push_record({"email": "a@b.com", "company": "x"})
    assert result["status"] == "breaker-open"
    assert connector.breaker.state.value == "open"


def test_crm_rejection_quarantines_with_reason():
    def rejecting(path, token, payload):
        return {"status": "invalid", "reason": "duplicate website"}
    connector, _, _ = make_connector(transport=rejecting)
    result = connector.push_record({"email": "a@b.com", "company": "x"})
    assert result["status"] == "invalid"
    assert connector.quarantine[0][1] == "duplicate website"
