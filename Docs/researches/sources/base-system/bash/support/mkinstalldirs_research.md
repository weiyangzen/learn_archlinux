# Research: sources/base-system/bash/support/mkinstalldirs

## Purpose
Directory hierarchy creator script (public domain) used by old build systems; supports optional mode setting.

## Important symbols/config
- CLI: `-h|--help`, `-m mode`, `--`.
- Fast path: attempts `mkdir -p` (with mode if requested).
- Fallback: manual path component loop with per-component `mkdir` and optional `chmod`.
- Tracks and returns first non-zero style failure via `errstatus`.

## Dependencies
- Shell utilities: `mkdir`, `chmod`, `sed`.
- Works with and without POSIX `mkdir -p` support.

## Integration role
Portable directory bootstrap helper for install/build phases on heterogeneous systems.

## Risks
- Legacy parsing/quoting model; unusual path characters can still be tricky.
- Echoes operations but does not provide structured logging.

## Study notes
- Overlaps with `install-sh -d`; reflects layered historical portability strategy.
- Public-domain status differs from most GPL support scripts here.
