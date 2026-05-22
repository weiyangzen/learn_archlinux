# Research: sources/arch-packaging/pacman/test/pacman/util.py

## Purpose
Shared constants and filesystem/hash helper utilities for pactest modules.

## Important symbols/config
- Path/constants:
  - ALPM roots: `PM_DBPATH`, `PM_SYNCDBPATH`, `PM_LOCK`, `PM_CACHEDIR`, `PM_EXT_PKG`, `PM_HOOKDIR`
  - Pactest paths: `PACCONF`, `TMPDIR`, `SYNCREPO`, `LOGFILE`
  - `SELFPATH` for local resource lookup (e.g., `ldconfig.stub`)
- Logging helper: `vprint()` gated by global `verbose`.
- File descriptor parsing/generation:
  - `getfileinfo()` parses markers for changed (`*`), symlink (` -> `), mode (`|0755`), dir (`/`).
  - `mkfile()`, `writedata()` for deterministic fixture creation.
  - `mkcfgfile()` writes `pacman.conf` options and sorted repo blocks with inferred SigLevel.
- Hash helpers: `getmd5sum()`, `mkmd5sum()`.
- Misc: `which()`, `grep()`, `mkdir()`.

## Dependencies
- Internal: `tap` (for verbose diagnostics).
- Standard: `os`, `re`, `hashlib`.

## Integration role
- Foundation module imported by most of the harness (`pmpkg`, `pmdb`, `pmtest`, `pmrule`, `pmfile`, `pactest`).

## Risks
- `which()` checks existence, not executability, so later exec checks are still required (and done in `pmtest`).
- Marker grammar is compact but can be ambiguous if literal filenames contain delimiter sequences.

## Study notes
- Sorting repos in `mkcfgfile()` avoids historical nondeterminism from dict iteration order.
