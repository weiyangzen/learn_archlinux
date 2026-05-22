# Research: sources/base-system/attr/libmisc/quote.c

## Purpose
Implements `quote(const char *str, const char *quote_chars)`, escaping selected characters (and backslash) into octal sequences for safe textual serialization.

## Important Symbols / Config
- `const char *quote(const char *str, const char *quote_chars)`.
- Escape format: `\\ooo` where `ooo` are octal digits derived from byte value.
- Two-pass behavior:
  - first pass counts escapable bytes (`\\` or in `quote_chars`),
  - second pass builds escaped output if needed.
- Uses static output buffer: `static char *quoted_str; static size_t quoted_str_len;`.

## Dependencies
- `high_water_alloc` for dynamic capacity.
- `<string.h>` for `strchr` and standard character processing.
- Called by `getfattr` and `setfattr` output formatting paths.

## Integration Role
Provides consistent reversible escaping shared by attr tools so attribute names/values can be printed and later parsed safely.

## Risks
- Non-thread-safe due to static buffer and shared mutable state.
- Returns original input pointer when no escaping required; callers must not assume returned pointer is always owned temp storage.
- Byte-wise logic assumes 8-bit char semantics.

## Study Notes
- Escapes only targeted characters, not all non-printables; behavior is policy-driven by `quote_chars`.
- Allocation formula includes worst-case expansion (`+ nonpr * 3`) over original bytes.
