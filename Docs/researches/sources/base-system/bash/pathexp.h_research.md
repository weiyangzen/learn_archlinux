# Research: sources/base-system/bash/pathexp.h

## Purpose
`pathexp.h` declares the pathname expansion interface and shared constants/macros used by Bash components interacting with globbing, pattern quoting, ignore filters, and glob sorting.

## Important symbols/config
- Failure macro: `GLOB_FAILED(glist)` compares against `glob_error_return` sentinel.
- Quote flags for `quote_string_for_globbing`:
  - `QGLOB_CVTNULL`, `QGLOB_FILENAME`, `QGLOB_REGEXP`, `QGLOB_CTLESC`, `QGLOB_DEQUOTE`.
- Match behavior macros:
  - `FNMATCH_EXTFLAG` (enabled by `extended_glob` when compiled with `EXTENDED_GLOB`).
  - `FNMATCH_IGNCASE` and `FNMATCH_NOCASEGLOB` for case-folded matching modes.
- Extern toggles/vars: `glob_dot_filenames`, `extended_glob`, `glob_star`, `match_ignore_case`.
- Core APIs:
  - pattern detection/quoting: `unquoted_glob_pattern_p`, `quote_string_for_globbing`, `glob_char_p`, `quote_globbing_chars`.
  - expansion: `shell_glob_filename`, `noquote_glob_filename`.
  - ignore management: `setup_glob_ignore`, `should_ignore_glob_matches`, `ignore_glob_matches`, `setup_ignore_patterns`.
  - sort management: `setup_globsort`.
- Ignore data structures:
  - `struct ign` (one ignore pattern),
  - `struct ignorevar` (variable-backed ignore set cache).
- Sort constants: `SORT_*` plus `SORT_REVERSE` bit.

## Dependencies
- Relies on external globals/functions from globbing subsystem (`pathexp.c` and related modules).
- Coupled with compile-time feature macro `EXTENDED_GLOB` and fnmatch constants.

## Integration role
- Header contract for expansion/parser/completion code that needs consistent glob quoting and filtering behavior.
- Normalizes ignore/sort subsystem interfaces across multiple variable-driven features (e.g., `GLOBIGNORE`, `EXECIGNORE`).

## Risks
- Macro semantics (especially `FNMATCH_EXTFLAG`) depend on runtime globals; misuse can produce inconsistent matching behavior.
- Shared structures (`ignorevar`) are mutable caches and require careful lifecycle handling in implementation.

## Study notes
- Use this header as the index for locating glob behavior in `pathexp.c`.
- When adding glob features, extend constants and function contracts here first to keep subsystem boundaries clear.
