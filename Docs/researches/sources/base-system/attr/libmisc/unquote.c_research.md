# Research: sources/base-system/attr/libmisc/unquote.c

## Purpose
Implements in-place decoding of backslash-octal escapes produced by `quote`.

## Important Symbols / Config
- `char *unquote(char *str)` modifies input buffer directly.
- Recognizes only exact `\\[0-7][0-7][0-7]` patterns.
- Decoding writes compacted bytes through a second pointer (`t`) while scanning with `s`.
- Macro: `isoctal(c)` guards octal digits.

## Dependencies
- Standard C only; declared in `misc.h`.
- Used in `setfattr` parsing flow when reading serialized entries.

## Integration Role
Completes round-trip encoding/decoding contract with `quote`, enabling text transport of special characters in file/attribute names.

## Risks
- In-place mutation requires writable buffer; passing string literals is unsafe.
- Non-octal backslash sequences are left as-is, which may surprise callers expecting C-style escapes.
- No explicit UTF-8 awareness; operates on raw bytes.

## Study Notes
- Fast path exits early if no backslash exists.
- Function preserves unknown escape text rather than failing, favoring tolerant parsing.
