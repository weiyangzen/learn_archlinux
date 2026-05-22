# Research: sources/base-system/btrfs-progs/common/string-utils.h

## Purpose
Declares shared string and argument-conversion helpers for `btrfs-progs` common code.

## Important Symbols/Config
- Declarations for `string_is_numerical`, `string_has_prefix`, `strncpy_null`, and escape printing helpers.
- Inline helper `string_print_escape_special(const char *str)` delegates to `_len` form using `strlen`.
- Declares `arg_strtou64` and `arg_strtou64_with_suffix` with explicit comment that they may terminate process on invalid CLI arguments.

## Dependencies
- `kerncompat.h` for fixed-width types (`u64`) and compatibility definitions.
- Requires `strlen` visibility at include sites via standard headers brought by project includes.

## Integration Role
Serves as the API boundary for text/numeric helpers consumed by command implementations and reporting paths.

## Risks
- API does not encode the “may exit” behavior in type system; callers must respect documented usage.
- Header exports both pure helpers and side-effectful helpers, which can blur layering in new code.

## Study Notes
When extending this header, keep strict separation comments between pure string functions and argument-parsing functions that terminate.
