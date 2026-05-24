# Research: sources/base-system/shadow/lib/string/strcpy/strncat.h

Source group: `group-004457-925aca0f4c98`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/lib/string/strcpy/stpecpy.c`
- **Purpose:** Translation unit for `stpecpy`; emits an out-of-line definition when libc does not provide it (`!HAVE_STPECPY`).
- **Important symbols/config:** `HAVE_STPECPY`, `extern inline char *stpecpy(...)`.
- **Dependencies:** `config.h`, local header `string/strcpy/stpecpy.h`.
- **Integration role:** Supports portability and linkage behavior for inline helper functions.
- **Risks:** `extern inline` semantics can vary by compiler mode/standard flags; portability depends on project’s compile settings.
- **Study notes:** This file is mostly a linkage/ABI companion to the header implementation.

### `sources/base-system/shadow/lib/string/strcpy/stpecpy.h`
- **Purpose:** Defines `stpecpy`, a bounded copy helper returning the write-end pointer (`dst + copied_len`) on success.
- **Important symbols/config:** `stpecpy(dst, end, src)`, `ATTR_STRING(3)`, `HAVE_STPECPY`.
- **Dependencies:** `strtcpy.h`, `attr.h`, libc headers for errno/types/string ops.
- **Integration role:** Provides a chaining-friendly copy API built atop `strtcpy`, with truncation surfaced as `NULL`.
- **Risks:** Assumes `end >= dst` (uses `end - dst`); invalid pointer relationships are unsafe. Returns `NULL` on failure without setting new error itself (relies on `strtcpy` behavior).
- **Study notes:** Error model is “pointer-or-NULL”; callers likely inspect `errno` set by `strtcpy` (`E2BIG`).

### `sources/base-system/shadow/lib/string/strcpy/strncat.c`
- **Purpose:** Translation unit for project `strncat` wrapper macros/header exposure.
- **Important symbols/config:** Includes `string/strcpy/strncat.h`; no function body.
- **Dependencies:** `config.h`, local header.
- **Integration role:** Keeps consistent build structure for string helper modules.
- **Risks:** Minimal here; behavior is in header macros.
- **Study notes:** Likely exists for symmetry/packaging rather than logic.

### `sources/base-system/shadow/lib/string/strcpy/strncat.h`
- **Purpose:** Adds array-aware helper macro `strncat_a(dst, src)`.
- **Important symbols/config:** `#define strncat_a(dst, src) strncat(dst, src, countof(src))`.
- **Dependencies:** libc `strncat`, project `sizeof.h` for `countof`.
- **Integration role:** Convenience API for append operations where `src` is a fixed array.
- **Risks:** `countof(src)` is only correct for arrays, not pointers. Does not verify destination capacity; classic `strncat` overflow risks remain with undersized `dst`.
- **Study notes:** “_a” naming indicates compile-time array-size intent, not full safety.

### `sources/base-system/shadow/lib/string/strcpy/strncpy.c`
- **Purpose:** Translation unit for `strncpy` helper macro header.
- **Important symbols/config:** Includes `string/strcpy/strncpy.h`; no code logic.
- **Dependencies:** `config.h`, local header.
- **Integration role:** Build-system/module consistency.
- **Risks:** None in this unit; macro behavior lives in header.
- **Study notes:** Companion file pattern repeats across this directory.

### `sources/base-system/shadow/lib/string/strcpy/strncpy.h`
- **Purpose:** Defines array-size convenience macro `strncpy_a(dst, src)`.
- **Important symbols/config:** `#define strncpy_a(dst, src) strncpy(dst, src, countof(dst))`.
- **Dependencies:** libc `strncpy`, project `sizeof.h`.
- **Integration role:** Standardizes copy calls to use destination array extent when available.
- **Risks:** `strncpy` may leave `dst` unterminated when source is long; macro does not change that semantic. `countof(dst)` requires actual array object.
- **Study notes:** Useful for avoiding manual size literals, but not a safe-string replacement by itself.

### `sources/base-system/shadow/lib/string/strcpy/strtcpy.c`
- **Purpose:** Emits out-of-line definition for inline `strtcpy`.
- **Important symbols/config:** `extern inline ssize_t strtcpy(...)`.
- **Dependencies:** `string/strcpy/strtcpy.h`, type headers.
- **Integration role:** Ensures `strtcpy` symbol availability under chosen inline/linkage model.
- **Risks:** Same compiler/standard sensitivity around `extern inline`.
- **Study notes:** Logic is entirely in header; this file is linkage glue.

### `sources/base-system/shadow/lib/string/strcpy/strtcpy.h`
- **Purpose:** Core bounded copy primitive: copy `src` into `dst` of size `dsize`, always NUL-terminate when possible, return source length or `-1` on truncation.
- **Important symbols/config:** `strtcpy`, `strtcpy_a`, `ATTR_STRING(2)`.
- **Dependencies:** `strnlen`, `mempcpy`, `stpcpy`, `errno`, `E2BIG`, `abort`, `countof`.
- **Integration role:** Foundational routine used by higher-level helper `stpecpy`; centralizes truncation handling.
- **Risks:** Calls `abort()` when `dsize == 0` (hard fail). On truncation returns `-1` and sets `errno=E2BIG`; callers must handle both return and errno correctly. Requires GNU/POSIX functions like `mempcpy` availability via platform/config.
- **Study notes:** Implementation computes `dlen = slen - trunc`, copies only fit bytes, then appends `""` via `stpcpy(...)` to force terminator. Return value is full source length on success, making truncation detection explicit.

