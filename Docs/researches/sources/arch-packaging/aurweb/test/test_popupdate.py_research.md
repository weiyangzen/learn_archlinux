# Research: sources/arch-packaging/aurweb/test/test_popupdate.py

## Purpose
Smoke test for popularity update script entrypoint.

## Important symbols/config
- Single test: `test_popupdate` calling `popupdate.main()`.
- Autouse DB setup fixture only.

## Dependencies
- `aurweb.scripts.popupdate` module.

## Integration role
Ensures script can run in test environment without crashing.

## Risks and gaps
- No assertions on data correctness or side effects.
- Detects only hard failures, not logical regressions.

## Study notes
- Minimal harness; pair with implementation-level tests if popularity math changes.
