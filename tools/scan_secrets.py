#!/usr/bin/env python3
"""Secret-pattern scanner for CI and local use.

Fails on credential-shaped content in tracked files. Teaching-grade and
deliberately simple: a handful of well-explained pattern classes, an explicit
allowlist for the repo's documented placeholders, and a clear failure mode.

Usage:
    python3 tools/scan_secrets.py            # scan the working tree

Exit 0 = clean; exit 1 = findings, printed with file and line.
"""

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# Pattern classes. Each names the credential shape it detects.
PATTERNS = [
    # GitHub personal access tokens (classic and fine-grained)
    ("github-token", re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}")),
    # OpenAI-style API keys
    ("openai-key", re.compile(r"sk-[A-Za-z0-9]{20,}")),
    # AWS access key ids
    ("aws-access-key", re.compile(r"AKIA[0-9A-Z]{16}")),
    # Slack tokens
    ("slack-token", re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}")),
    # Google API keys
    ("google-api-key", re.compile(r"AIza[0-9A-Za-z_-]{35}")),
    # PEM private key blocks
    ("private-key", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |PGP |DSA )?PRIVATE KEY-----")),
    # Connection strings with embedded passwords
    ("conn-string-password", re.compile(r"[a-z][a-z0-9+.-]*://[^/\s:@]+:[^/\s:@]+@[\w.-]+")),
    # Env-style assignments of long high-entropy values. Numeric and boolean
    # config (THRESHOLD=0.85, RECURSIVE=true) is not a secret; the value must
    # contain letters beyond a bare dev-word to count.
    ("env-secret", re.compile(
        r"(?:PASSWORD|PASSPHRASE|SECRET|TOKEN|API_KEY|PRIVATE_KEY)[A-Z0-9_]*\s*[=:]\s*(?![0-9.]+\s|$)"
        r"(?!(?:true|false|yes|no)\s*$)[A-Za-z0-9_\-.]{16,}")),
]

# Documented placeholders the repository intentionally uses in teaching text.
ALLOWLIST = [
    re.compile(r"YOUR_TOKEN_HERE"),
    re.compile(r"<your-[a-z]+>"),
    re.compile(r"\$\{[A-Z_]+\}"),            # ${ENV_VAR} templates
    re.compile(r"os\.environ", re.IGNORECASE),  # env lookups, not values
    # Example/template env files are the documented way this repo shows config
    # shape; their values are placeholders by construction (e.g. the reference
    # project's .env.example: "dev-secret-key-change-in-production").
    re.compile(r"change[- ]in[- ]production", re.IGNORECASE),
]

# Files excluded wholesale: lock files, binaries, this scanner's own test
# fixtures (which contain detection patterns on purpose - testing a secret
# scanner requires strings that look like secrets), template env files, and
# the discipline chapter that NAMES the shapes it detects (teaching the
# patterns requires writing them down).
SKIP_SUFFIX = (".lock", ".png", ".jpg", ".zip", ".gz", ".woff", ".woff2")
SKIP_PREFIX = ("tools/tests/",)
SKIP_NAME = (".env.example", "env.example", "06-secret-management.md")


def is_allowlisted(line: str) -> bool:
    return any(p.search(line) for p in ALLOWLIST)


def scan_text(text: str, label: str):
    findings = []
    for kind, pattern in PATTERNS:
        for match in pattern.finditer(text):
            snippet = text[max(0, match.start() - 80):match.end() + 20]
            first_line = snippet.splitlines()[0] if snippet else ""
            if is_allowlisted(first_line):
                continue
            line_no = text.count("\n", 0, match.start()) + 1
            findings.append(f"{label}:{line_no}: {kind}: {first_line[:100]}")
    return findings


def tracked_files():
    out = subprocess.run(["git", "ls-files"], cwd=ROOT, check=True,
                         capture_output=True, text=True).stdout
    return [f for f in out.splitlines() if f.strip()]


def main():
    findings = []
    for name in tracked_files():
        if name.endswith(SKIP_SUFFIX) or name.startswith(SKIP_PREFIX):
            continue
        if Path(name).name in SKIP_NAME:
            continue
        path = ROOT / name
        if not path.is_file() or path.stat().st_size > 2_000_000:
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        findings.extend(scan_text(text, name))

    if findings:
        print("SECRET SCAN FAILED - credential-shaped content found:")
        for f in findings:
            print(" ", f)
        print()
        print("If these are documented placeholders, extend ALLOWLIST in "
              "tools/scan_secrets.py with the narrowest pattern that covers "
              "them, and say why in the commit message.")
        return 1
    print("Secret scan: clean across tracked files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
