# Research: sources/arch-packaging/archinstall/archinstall/__main__.py

## Purpose
Implements module execution behavior (`python -m archinstall`) and exits with the status code returned by main runtime logic.

## Important symbols/config
- Imports `main` from `archinstall.main`.
- Guard: `if __name__ == '__main__': sys.exit(main())`.

## Dependencies
- Standard library: `sys`.
- Internal dependency: `archinstall.main.main`.

## Integration role
Provides the canonical module entrypoint that delegates all installer orchestration to `archinstall/main.py`.

## Risks
- Any exception escaping `main()` changes UX to an abrupt module crash (mitigated by error handling in `main.py`).
- Entry behavior is fully dependent on `archinstall.main` stability.

## Study notes
- This file is a thin launcher by design; all logic is centralized in `main.py`.
- Exit code propagation is clean and CLI-friendly.
