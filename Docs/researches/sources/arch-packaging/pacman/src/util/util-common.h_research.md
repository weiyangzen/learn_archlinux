# Research: sources/arch-packaging/pacman/src/util/util-common.h

## Purpose
Declares the shared utility API surface implemented by `util-common.c` and consumed by other pacman/libalpm components.

## Important Symbols / Config
- Function prototypes:
  - `hex_representation`, `mbasename`, `mdirname`
  - `llstat`
  - `safe_fgets`
  - `wordsplit`, `wordsplit_free`
  - `strtrim`
  - conditional `strndup` declaration when `HAVE_STRNDUP` is unavailable
- Macro:
  - `ARRAYSIZE(a)` for compile-time element count of a static array.
- Include guard: `PM_UTIL_COMMON_H`.

## Dependencies
- Includes `stdio.h` (for `FILE`) and `sys/stat.h` (for `struct stat`).
- Compile-time feature macro dependency on `HAVE_STRNDUP` from build configuration.

## Integration Role
Defines a reusable contract for common helpers so multiple binaries/tools can share identical utility behavior without duplicate declarations.

## Risks
- `ARRAYSIZE` is unsafe for pointers passed as arrays; requires caller discipline.
- Conditional `strndup` prototype must match C library availability and definitions to avoid duplicate symbol/declaration conflicts.

## Study Notes
- Header intentionally remains narrow and C-only, indicating use across multiple C translation units.
- Function set balances portability (`strndup` fallback) and convenience helpers used in command-line tool code.
