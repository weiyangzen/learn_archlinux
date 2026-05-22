# Research: sources/arch-packaging/aurweb/test/test_captcha.py

## Purpose
Unit tests for captcha token/challenge generation and sanitization filters.

## Important Symbols / Config
- Validates random salt generation uniqueness assumptions.
- Tests token generation and challenge-answer matching.
- Tests input filters for salt and command-line values.
- Uses hashing expectations (`hashlib`) for deterministic assertions.

## Dependencies
- Module under test: `aurweb.captcha`.
- Pytest fixtures with DB reset baseline.

## Integration Role
Protects anti-automation controls used in registration and other public forms.

## Risks
- Pure unit tests may not cover replay/timing attack behavior in end-to-end forms.

## Study Notes
- Includes both generation and sanitization paths, useful for security hardening audits.
