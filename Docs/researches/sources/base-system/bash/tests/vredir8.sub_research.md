# Research: sources/base-system/bash/tests/vredir8.sub

## Purpose
Tests `shopt -s varredir_close` option, which should auto-close fds after command completion in varredir contexts.

## Important symbols/config
- Baseline (option off):
  - `: {fd}<>/dev/null`, write via `>&$fd`, manual close.
  - `: {fd}>&1`, write via `>&$fd`, manual close.
- Enable `varredir_close`.
- Post-option cases reopen via `: {fd}<>/dev/tty` and `: {fd}>&1`; subsequent writes expected to fail with bad-fd, then `unset fd`.

## Dependencies
- Bash `shopt varredir_close`, varredir command prefix form `: {fd}...`.

## Integration role
Verifies optional auto-close semantics and ensures stale fd variables cannot be reused incorrectly.

## Risks
- `/dev/tty` may be unavailable in non-interactive environments, affecting behavior.
- Error message text differs across systems.

## Study notes
- This file is the focused behavior switch test for the `varredir_close` feature.
