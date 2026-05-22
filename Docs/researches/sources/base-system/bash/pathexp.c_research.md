# Research: sources/base-system/bash/pathexp.c

## Purpose
`pathexp.c` is Bash's pathname expansion bridge over the glob library. It detects glob patterns, prepares quoting for glob/regex contexts, executes filename globbing, applies ignore rules (`GLOBIGNORE`), and sorts glob results (`GLOBSORT`).

## Important symbols/config
- Runtime controls:
  - `glob_dot_filenames` (whether wildcard can match dotfiles).
  - `extended_glob` (ksh-style extglob enablement).
  - `glob_star` (`**` handling).
- Pattern detection/utilities:
  - `unquoted_glob_pattern_p` (POSIX-aware unquoted glob check).
  - `glob_char_p`, `glob_quote_char`, `quote_globbing_chars`.
  - `quote_string_for_globbing` with `QGLOB_*` behaviors for filename/regex/dequote/null conversions.
- Globbing entrypoints:
  - `shell_glob_filename` (normal shell glob + ignore + sorting).
  - `noquote_glob_filename` (completion path, when built with readline programmable completion).
- Ignore-pattern subsystem:
  - `setup_glob_ignore`, `should_ignore_glob_matches`, `ignore_glob_matches`.
  - Internal parser for colon-delimited specs via `split_ignorespec`/`setup_ignore_patterns`.
- Sorting subsystem:
  - `setup_globsort` parses sort mode (with optional leading `-` for reverse).
  - Supports `name`, `size`, `mtime`, `atime`, `ctime`, `blocks`, `numeric`, `nosort`.
  - Builds `globsort_t` metadata from `stat` and applies `qsort` comparators.

## Dependencies
- Bash internals: `shell.h`, `flags.h`, `pathexp.h`, mb/locale helpers, i18n macros.
- Globbing/matching library headers: `<glob/glob.h>`, `<glob/strmatch.h>`.
- Filesystem metadata via `stat` wrappers (`posixstat.h`, `stat-time.h`).
- Uses shell variables through `get_string_value` and internal helpers (`strvec_*`, `skip_to_delim`, etc.).

## Integration role
- Sits between expansion engine and lower-level glob matcher.
- Ensures shell quoting semantics survive translation into glob library syntax.
- Enforces user-configured filtering and ordering of expansion results before command execution.

## Risks
- Quoting conversion (`CTLESC`/`CTLNUL`, regex vs glob flags) is subtle and error-prone; mistakes can change matching semantics or security properties.
- Locale/multibyte branches can yield platform-specific behavior differences.
- `GLOBIGNORE` and `GLOBSORT` parsing is stateful; stale caching or mis-parse impacts user-visible expansion behavior.
- Sorting by stat fields introduces extra filesystem calls and potential performance impact on large match sets.

## Study notes
- Key paths to trace for behavior changes:
  1. `quote_string_for_globbing` (semantic conversion core),
  2. `shell_glob_filename` (end-to-end expansion flow),
  3. `setup_ignore_patterns` and `setup_globsort` (variable-driven policy).
- Check compile-time gates (`EXTENDED_GLOB`, `READLINE`, `PROGRAMMABLE_COMPLETION`) when comparing builds.
