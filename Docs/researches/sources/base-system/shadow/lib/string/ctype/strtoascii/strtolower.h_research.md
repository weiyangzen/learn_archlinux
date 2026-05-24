# Research: sources/base-system/shadow/lib/string/ctype/strtoascii/strtolower.h

Source group: `group-004452-d885328a36db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/lib/string/ctype/strtoascii/strtolower.c`

### Purpose
Out-of-line translation unit for `strtolower()`. It includes the header and declares:

- `extern inline char *strtolower(char *str);`

This pattern is commonly used so the inline definition in the header can also have a linkable external definition when needed by the build/link model.

### Important symbols / configuration
- `strtolower` (extern inline declaration)
- Includes `config.h` and `strtolower.h`

### Dependencies
- Header-provided implementation from `strtolower.h`
- Build/compiler inline semantics (C99/GNU inline behavior matters)

### Integration role
Acts as the `.c` companion for a header-inline utility, helping avoid missing-symbol issues across translation units and link modes.

### Risks
- Inline semantics are compiler/flags-sensitive; if project-wide inline conventions are inconsistent, symbol emission/linking behavior can be surprising.

### Study notes
- Verify project’s inline policy (`extern inline` vs `static inline`) and compiler flags in `config.h`/build system.

---

## FILE: `sources/base-system/shadow/lib/string/ctype/strtoascii/strtolower.h`

### Purpose
Defines `strtolower(char *str)`: in-place lowercase conversion for a full C string, returning the original pointer.

### Important symbols / configuration
- Include guard: `SHADOW_INCLUDE_LIB_STRING_CTYPE_STRTOASCII_STRTOLOWER_H_`
- Function:
  - Declaration: `inline char *strtolower(char *str);`
  - Definition: loops through string and applies `tolower()` per byte
- Loop condition uses `!streq(s, "")` to detect end of string.

### Dependencies
- `<ctype.h>` for `tolower`
- `"string/strcmp/streq.h"` for `streq`
- `"config.h"`

### Integration role
Reusable low-level string normalization helper in `lib/string/ctype/strtoascii`; likely used where case-folding of mutable ASCII-ish strings is needed.

### Risks
- Name/path says `strtoascii`, but implementation uses `tolower()` (locale-sensitive behavior), not explicit ASCII-only mapping.
- Requires writable buffer (`char *`), so passing string literals is unsafe.
- End-of-string test via `streq(s, "")` is unusual vs `*s != '\0'`; correctness depends on `streq` semantics/performance.

### Study notes
- Confirm whether project expects locale-aware lowercasing or strict ASCII normalization.
- Check `streq` implementation to ensure it is null-safe and not unexpectedly expensive in this loop.
- Consider whether API should accept/return `unsigned char` handling explicitly; current cast before `tolower` is correct and avoids UB for negative `char` values.

