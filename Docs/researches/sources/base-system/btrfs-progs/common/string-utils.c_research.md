# Research: sources/base-system/btrfs-progs/common/string-utils.c

## Purpose
Implements small string and CLI numeric parsing helpers used across `btrfs-progs` command code. The file mixes pure utility functions and argument parsers that intentionally terminate on invalid input.

## Important Symbols/Config
- `string_is_numerical(const char *str)`: strict ASCII digit-only check.
- `string_has_prefix(const char *str, const char *prefix)`: returns `0` on prefix match, otherwise byte difference similar to `strcmp` polarity.
- `strncpy_null(...)`: `strncpy` wrapper that always writes trailing `\0` when `n > 0`.
- `string_print_escape_special_len(...)`: prints escaped content (C-style escapes, octal for non-printables) and returns output length.
- `arg_strtou64(...)`, `arg_strtou64_with_suffix(...)`: parse via `parse_u64*`; on error they print diagnostics and `exit(1)`.

## Dependencies
- `common/parse-utils.h` for parse routines.
- `common/messages.h` for `error(...)` reporting.
- libc I/O/ctype utilities.

## Integration Role
Shared by command handlers that need predictable numeric validation and safe string display in terminal output.

## Risks
- `arg_*` helpers are not library-safe in reusable contexts because they hard-exit.
- `string_has_prefix` contract is non-obvious (0 means success), easy to misuse.
- Escape printer writes directly to stdout, so it is side-effectful and non-reentrant for output stream selection.

## Study Notes
Prefer `arg_*` only in top-level CLI parsing paths. For deeper libraries, use `parse_u64*` directly and propagate errors.
