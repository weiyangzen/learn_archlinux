# Research: sources/arch-packaging/archinstall/tests/data/test_deprecated_creds_config.json

## Purpose
Legacy credentials fixture to verify deprecated plaintext-style credential keys are still accepted and converted.

## Important Symbols / Config
- Deprecated keys: `!root-password`, `!users`, and nested `!password`.
- User sample includes `username`, `sudo`, and `groups`.

## Dependencies
- Provided by `deprecated_creds_config` in `tests/conftest.py`.
- Parsed in `tests/test_args.py::test_deprecated_creds_config_parsing`.
- Expected mapping targets `Password(plaintext=...)` in assertions.

## Integration Role
- Migration/regression test vector for old credential schema ingestion.
- Confirms compatibility parser path still emits current auth model objects.

## Risks
- Deprecated field support can become security-sensitive if plaintext handling leaks into non-legacy paths.
- Coverage is narrow (single user, single group), so complex legacy files may still break.

## Study Notes
- This fixture intentionally uses plaintext fields to validate conversion, not storage best practices.
