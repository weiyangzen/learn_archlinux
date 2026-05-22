# Research: sources/arch-packaging/pacman/src/common/ini.c

## Purpose
Implements `parse_ini`, a pacman-style INI parser that streams file lines to a caller-provided callback. It is designed for config ingestion with section boundary notifications and early-stop behavior controlled by callback return values.

## Important Symbols and Behavior
- `int parse_ini(const char *file, ini_parser_fn cb, void *data)`:
  - Opens config file and loops with `safe_fgets`.
  - Trims each line via `strtrim`.
  - Ignores empty lines and `#` comments.
  - Detects sections as `[section]`; duplicates section name via `strdup`, removes trailing `]`, and calls callback with `key == NULL`, `value == NULL`.
  - Parses directives via `strsep(&value, "=")`, then trims key/value and dispatches callback.
  - Stops immediately on non-zero callback return.
  - On open/read/allocation issues, signals through callback using `NULL` section/key/value and current `errno` semantics documented in comments.

## Dependencies
- Internal headers:
  - `ini.h` for callback type and API declaration.
  - `util-common.h` for `safe_fgets` and `strtrim`.
- C/POSIX APIs: `fopen`, `fclose`, `strdup`, `strsep`, `free`, `PATH_MAX`.

## Integration Role
This file is a low-level shared parsing utility used by higher-level pacman config consumers. It separates lexical parsing from policy/validation by delegating all semantic interpretation to callback handlers.

## Risks and Edge Cases
- `PATH_MAX`-bounded line buffer can truncate overlong lines; parser behavior then depends on line fragmentation.
- Section parsing assumes well-formed trailing `]` once bracket check passes.
- Directive parsing with missing `=` yields empty/partial value path; semantic validation must happen in callback.
- Error signaling via callback requires callers to correctly interpret `NULL` tokens and `errno`.

## Study Notes
- Callback contract is central: section-start events and fatal-error events are both encoded as structured callback invocations.
- Memory lifecycle is explicit: section names are replaced per new section and freed at cleanup.
- This parser is intentionally minimal and permissive; strict config rules live outside this module.
