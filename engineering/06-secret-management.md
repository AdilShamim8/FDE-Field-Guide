# Secret management discipline

Reviewed 2026-12-26. The repo's rule: no credential ever lives in the repository.
This document defines "credential" operationally and names the guard that
enforces the rule in CI.

## What counts as a secret

- API keys and tokens (provider prefixes like ghp_, sk-, AKIA, AIza, xoxb)
- PEM private-key blocks and SSH private keys
- Connection strings with embedded passwords (scheme://user:password@host)
- Environment assignment lines that look like real credentials
  (PASSWORD=, SECRET=, TOKEN=, KEY= with long high-entropy-looking values)
- .env files, credential stores, secrets-manager exports

## What this repo does instead

- All runnable code is offline and uses injected fakes; no test contacts an
  external service, so no test needs a real key.
- The git credential store used for pushes lives outside the repository
  directory and is never committed.
- Documents may show placeholder syntax (YOUR_TOKEN_HERE, angle-bracket
  placeholders, environment-variable lookups) - the scanner allowlists those
  patterns explicitly, and the allowlist is reviewed like code.

## The CI guard

[scan_secrets.py](../tools/scan_secrets.py) runs on every push and PR. It scans
tracked files with pattern classes for the secret shapes above and fails the
build on a hit. It is a teaching-grade scanner - deliberately simple,
deterministic, and explained line by line - not a replacement for a
professional secret scanner. Its value is the gate: a credential added by
mistake fails the build instead of living quietly in history.

## If a secret lands anyway

Rotate first (the credential is compromised the moment it is pushed), then
remove, then rewrite history only with the owner's explicit decision - the
repository's no-force-push rule applies, so the normal path is rotation plus a
documented incident note. Rotation is the actual remediation; deletion is
hygiene.
