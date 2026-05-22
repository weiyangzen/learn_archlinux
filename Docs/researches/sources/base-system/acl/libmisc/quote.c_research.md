# Research: sources/base-system/acl/libmisc/quote.c

## Purpose
Implements `__acl_quote`, escaping selected characters and backslashes in ACL text fields using octal escape sequences.

## Important symbols/config
- `const char *__acl_quote(const char *str, const char *quote_chars)`
- Fast path: returns original `str` pointer unchanged when no escaping is required.
- Escape rules:
  - Any char present in `quote_chars` becomes `\\ooo` (3-digit octal).
  - Backslash `\\` becomes `\\\\`.
- Uses static output buffer:
  - `static char *quoted_str;`
  - `static size_t quoted_str_len;`
- Buffer sizing formula: `original_len + nonpr * 3 + 1` (extra 3 chars per escaped item beyond original char).

## Dependencies
- `strchr` from `<string.h>` for per-char quote set membership.
- `__acl_high_water_alloc` for dynamic static-buffer growth.
- Local declaration in `misc.h`.

## Integration role
Supports safe serialization of ACL-related identifiers/tokens where delimiters or special characters must be preserved unambiguously.

## Risks
- Return aliasing: may return original input pointer or internal static buffer, so ownership/lifetime assumptions can be subtle.
- Not thread-safe due to static mutable buffer.
- `quote_chars` must be valid non-NULL C string; no guard is present.

## Study notes
- Octal escaping stays ASCII-only and reversible by companion `__acl_unquote`.
- Two-pass approach (count then emit) avoids repeated realloc during encoding.
