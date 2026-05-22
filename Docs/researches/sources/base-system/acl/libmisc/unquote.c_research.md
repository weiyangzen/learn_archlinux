# Research: sources/base-system/acl/libmisc/unquote.c

## Purpose
Implements in-place decoding for quoted ACL strings, reversing octal escapes and escaped backslashes.

## Important symbols/config
- `char *__acl_unquote(char *str)`
- Fast path: if no backslash found, returns original string unchanged.
- Decode rules in single pass with read/write pointers:
  - `\\ooo` (three octal digits) converted to one byte.
  - `\\\\` converted to single backslash.
  - Other sequences copied as-is.
- Macro `isoctal(c)` checks digit range `'0'..'7'`.

## Dependencies
- Standard C headers; no external runtime dependencies besides mutable input buffer.
- Designed as counterpart to `__acl_quote`.

## Integration role
Normalizes escaped textual ACL components back to raw form during parse/import workflows.

## Risks
- Operates in place; passing immutable memory (string literal, read-only mapping) is unsafe.
- Not validating ambiguous/partial escapes beyond explicit patterns; malformed sequences are mostly preserved literally.

## Study notes
- Logic is compact and symmetric with quote encoder conventions.
- Uses `do { ... } while (*s++ != '\0')` pattern to copy terminator correctly.
