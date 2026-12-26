"""Tests for the secret scanner: detection, allowlist, clean repo.

These fixtures contain credential-shaped strings on purpose; the scanner
skips tools/tests/ wholesale for exactly that reason (documented in the tool).
"""

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from tools.scan_secrets import is_allowlisted, scan_text


def test_detects_github_token():
    hits = scan_text("token = ghp_" + "a1B2c3D4e5F6g7H8i9J0k1L2m3N4o5P6q7", "x.py")
    assert hits and "github-token" in hits[0]


def test_detects_private_key_block():
    text = "-----BEGIN RSA PRIVATE KEY-----\nMIIEomitted\n-----END RSA PRIVATE KEY-----"
    hits = scan_text(text, "id_rsa.txt")
    assert any("private-key" in h for h in hits)


def test_detects_connection_string_password():
    hits = scan_text("url = postgres://admin:S3cretpass1@db.internal:5432/app", "config")
    assert any("conn-string-password" in h for h in hits)


def test_detects_env_secret_assignment():
    hits = scan_text("API_TOKEN=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.payload.sig", "env")
    assert any("env-secret" in h for h in hits)


def test_placeholders_are_allowlisted():
    assert is_allowlisted("api_key = YOUR_TOKEN_HERE")
    assert is_allowlisted("password = <your-password>")
    assert is_allowlisted("export SECRET_TOKEN=${VAULT_SECRET}")
    assert is_allowlisted("key = os.environ[EXAMPLE_KEY]")


def test_normal_text_is_clean():
    text = "The token bucket rate limiter refills at 5 requests per second."
    assert scan_text(text, "doc.md") == []


def test_scanner_passes_on_this_repo():
    """The guard must hold on the actual repository content."""
    root = Path(__file__).resolve().parents[2]
    result = subprocess.run(
        ["python3", "tools/scan_secrets.py"], cwd=root,
        capture_output=True, text=True)
    assert result.returncode == 0, result.stdout
