# Research: sources/arch-packaging/pacman/test/pacman/pmrule.py

## Purpose
Assertion engine for pactest rule strings (`KIND_CASE=args`) against pacman run results and filesystem/DB state.

## Important symbols/config
- `pmrule(rule)` stores raw rule, negation flag, result.
- `snapshots_needed()` requests pre-run snapshots for `FILE_MODIFIED` checks.
- `check(test)` dispatches by rule family:
  - `PACMAN_*`: return code/output grep
  - `PKG_*`: local DB package metadata checks
  - `FILE_*`, `DIR_*`, `LINK_*`: filesystem checks
  - `CACHE_*`: package cache presence and content checks
- Supports inversion with `!` prefix and value split by first `|`.

## Dependencies
- Internal: `tap`, `util`.
- Standard: `os`, `stat`.

## Integration role
- Implements the DSL documented in README and called by `pmtest.check()` to produce TAP pass/fail entries.

## Risks
- Rule parsing is string-split based and can fail unexpectedly if values contain unescaped delimiters.
- Unknown rules emit diagnostic and return `-1`, which may complicate strict pass/fail accounting.

## Study notes
- `PKG_OPTDEPENDS` logic matches depname before `:` description, mirroring pacman optdep text format.
