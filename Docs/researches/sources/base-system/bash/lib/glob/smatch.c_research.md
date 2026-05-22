# Research: sources/base-system/bash/lib/glob/smatch.c

## Purpose
`smatch.c` builds the concrete `strmatch` engines by wiring locale/collation helpers and including `sm_loop.c` for both byte and wide-char matching. It also implements conversion-driven dispatch (`xstrmatch`).

## Important symbols/config
- Globals: `glob_asciirange` (range behavior policy), `glob_recursion_depth`.
- Collation helpers:
- Byte path: `charcmp`, `rangecmp`, `collseqcmp`, `collsym`.
- Wide path: `charcmp_wc`, `rangecmp_wc`, `collseqcmp_wc`, `collwcsym`.
- Character class validation/testing: `is_valid_cclass`, `cclass_test`, `is_cclass`, `is_wcclass`.
- `posix_cclass_only` optimization decides when multibyte conversion can be skipped.
- `xstrmatch` chooses single-byte vs wide-char matcher based on locale/input convertibility.

## Dependencies
- Includes `collsyms.h` twice via macro remapping.
- Depends on `shmbutil` conversion helpers (`xdupmbstowcs`) and locale flags (`locale_utf8locale`).
- Optional `fnmatch` fallback for equivalence class checks (`FNMATCH_EQUIV_FALLBACK`).

## Integration role
- Semantic core for wildcard matching used by both shell pattern operators and filename globbing (`glob.c` through `strmatch`).
- Bridges POSIX/fnmatch-style flags to Bash-specific extensions and locale-aware behavior.

## Risks
- Locale-sensitive collation/range behavior can differ dramatically across environments.
- Dual-engine (byte/wide) dispatch plus fallback behavior increases test matrix complexity.
- UTF-8 single-byte short-circuit logic is subtle and can hide locale-specific corner cases.

## Study notes
- `glob_asciirange` is a key compatibility switch for `[A-Z]`-style behavior.
- For debugging mismatch issues, inspect `xstrmatch` dispatch path first (conversion success/failure determines engine).
