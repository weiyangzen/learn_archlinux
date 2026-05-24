# Research: sources/base-system/shadow/lib/string/sprintf/stprintf.c

Source group: `group-004454-593713adcf08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/lib/string/sprintf/aprintf.c`
- **Purpose:** Translation unit that provides `extern inline` declarations for `aprintf()`/`vaprintf()` whose inline bodies live in the header.
- **Important symbols/config:** `aprintf`, `vaprintf`; relies on compile-time inline model from `config.h`.
- **Dependencies:** `string/sprintf/aprintf.h`, `<stdarg.h>`.
- **Integration role:** Ensures linkable definitions exist when consumers include inline implementations from the header.
- **Risks:** Inline/extern-inline semantics differ across compilers/standards; misconfiguration can cause duplicate or missing symbols.
- **Study notes:** Check `config.h`/build flags for the project’s expected inline strategy.

### `sources/base-system/shadow/lib/string/sprintf/aprintf.h`
- **Purpose:** Small allocation-formatting API wrapping `vasprintf(3)` without exposing output length.
- **Important symbols/config:** `xaprintf(...)`, `aprintf`, `vaprintf`; `ATTR_MALLOC(free)` and `format_attr(...)` annotations; includes `exit_if_null.h`.
- **Dependencies:** `vasprintf` (GNU/POSIX extension), `<stdio.h>`, `<stdlib.h>`, `<stdarg.h>`, `attr.h`.
- **Integration role:** Convenience allocation formatting layer; `xaprintf` enforces project-wide “fail-fast on OOM” pattern.
- **Risks:** Ownership must be freed by caller; `xaprintf` can terminate process unexpectedly for library-style callers; portability depends on `vasprintf` availability.
- **Study notes:** Confirm `_GNU_SOURCE`/feature-test setup and where `exit_if_null()` policy is acceptable.

### `sources/base-system/shadow/lib/string/sprintf/seprintf.c`
- **Purpose:** Out-of-line `extern inline` carrier for `seprintf`/`vseprintf` when `HAVE_SEPRINTF` is not defined.
- **Important symbols/config:** `#if !defined(HAVE_SEPRINTF)` gates both declarations.
- **Dependencies:** `string/sprintf/seprintf.h`, `<stdarg.h>`, `config.h`.
- **Integration role:** Provides fallback symbol definitions only when system/project does not supply `seprintf`.
- **Risks:** Same inline linkage fragility as other `*.c` wrappers if compile mode mismatches.
- **Study notes:** Verify how `HAVE_SEPRINTF` is detected and whether any external implementation is ever linked.

### `sources/base-system/shadow/lib/string/sprintf/seprintf.h`
- **Purpose:** End-pointer formatting API: writes into `[dst, end)` and returns pointer to written end (`dst + len`).
- **Important symbols/config:** `seprintf`, `vseprintf`; guarded by `!HAVE_SEPRINTF`; uses `vstprintf()` internally.
- **Dependencies:** `string/sprintf/stprintf.h`, `<stdarg.h>`, `<stddef.h>`, `attr.h`.
- **Integration role:** Safer caller ergonomics for chained buffer writes using end pointers instead of repeated offset math.
- **Risks:** Assumes `dst` and `end` are valid related pointers; `size = end - dst` can be invalid/negative; negative `size` flows into `vstprintf` path and may convert badly at `vsnprintf` boundary.
- **Study notes:** Contract should explicitly require `dst <= end` in same object; audit callers for that invariant.

### `sources/base-system/shadow/lib/string/sprintf/stprintf.c`
- **Purpose:** Out-of-line `extern inline` carrier for `stprintf`/`vstprintf`.
- **Important symbols/config:** `stprintf`, `vstprintf`; signatures use `ssize_t size`.
- **Dependencies:** `string/sprintf/stprintf.h`, `<stdarg.h>`, `<sys/types.h>`, `config.h`.
- **Integration role:** Ensures one linkable definition path for header-inline formatted-print helpers.
- **Risks:** Potential ODR/linkage issues if compiler inline semantics differ from expected model.
- **Study notes:** Same as other wrappers: confirm toolchain flags and C standard mode assumptions.

### `sources/base-system/shadow/lib/string/sprintf/stprintf.h`
- **Purpose:** Truncation-checking `snprintf` wrapper that converts truncation into `-1` with `errno = E2BIG`.
- **Important symbols/config:** `stprintf_a` macro (array-count helper via `countof`), `stprintf`, `vstprintf`.
- **Dependencies:** `vsnprintf`, `<errno.h>`, `<stdio.h>`, `sizeof.h`, `attr.h`.
- **Integration role:** Core bounded-format primitive reused by higher-level helpers (`seprintf`); enforces strict “no truncation accepted” semantics.
- **Risks:** `size == 0` calls `abort()` (hard failure); `ssize_t size` allows negative values that are not rejected before passing to `vsnprintf` (signed-to-`size_t` conversion hazard); API differs from standard `snprintf` behavior.
- **Study notes:** Consider adding `size <= 0` validation and documenting abort/truncation policy prominently for callers.

