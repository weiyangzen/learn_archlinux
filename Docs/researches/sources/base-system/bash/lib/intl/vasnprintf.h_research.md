# Research: sources/base-system/bash/lib/intl/vasnprintf.h

## Purpose
Declares narrow-character dynamic formatting APIs `asnprintf` and `vasnprintf`, including contract semantics for caller-provided buffers vs heap-allocated output.

## Important Symbols and Configuration
- Public functions:
  - `char *asnprintf(char *resultbuf, size_t *lengthp, const char *format, ...)`
  - `char *vasnprintf(char *resultbuf, size_t *lengthp, const char *format, va_list args)`
- GCC format-check attributes are conditionally defined for older compilers (`__attribute__`, `__format__`, `__printf__` compatibility macros).
- C++ linkage support via `extern "C"`.

## Dependencies
- Standard headers: `<stdarg.h>`, `<stddef.h>`.
- No local project headers required; designed as a stable API boundary.

## Integration Role
- Front-door header for code that wants printf-like formatting into dynamically managed strings.
- API contract explicitly supports stack/static caller buffer reuse with optional heap fallback.

## Risks and Edge Cases
- Caller must free returned pointer only when it differs from supplied `resultbuf`.
- `*lengthp` is both input capacity and output produced length; misuse can cause logic bugs in callers.
- Format attributes depend on compiler feature detection; degraded diagnostics on older toolchains.

## Study Notes
- The embedded usage example is important; it captures the intended ownership model and error handling pattern.
- Semantics mirror `snprintf` formatting but remove fixed-buffer size constraints from caller logic.
