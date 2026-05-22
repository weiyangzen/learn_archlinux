# Research: sources/arch-packaging/packages/gnupg/0003-tests-add-test-cases-for-import-without-uid.patch

## Purpose
Add regression tests and fixtures for importing incomplete certificates without user IDs.

## Important Symbols/Config
- Adds `tests/openpgp/import-incomplete.scm` to `XTESTS`.
- Introduces five fixture `.asc` inputs modeling primary/subkey/revocation combinations.
- Validates expected `--with-colons` outputs for `sub`, `sub:r`, and `pub:r` states.

## Dependencies
- GPG SCM test framework (`gpgscm`, `defs.scm`, `pipe:gpg`).

## Integration Role
Provides coverage for import behavior changed by patches `0001`/`0002`.

## Risks
- Fixtures encode specific key IDs and output patterns; upstream output format drift can break tests.

## Study Notes
- Commit explicitly says test fails pre-fix; useful historical evidence for why behavior patch exists.
