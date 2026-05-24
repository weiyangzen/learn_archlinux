# Research: sources/gaming/wine/libs/mpg123/src/compat/compat_str.c

Source group: `group-020170-ff39b7cf080d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/mpg123/src/compat/compat.c`

**Purpose**
- Implements cross-platform filesystem, directory, env, signal, and uninterruptible I/O wrappers used to hide libc/OS differences from the rest of mpg123.

**Important symbols/config**
- `INT123_compat_getenv`, `INT123_compat_open`, `INT123_compat_fopen`, `INT123_compat_fdopen`, `INT123_compat_close`, `INT123_compat_binmode`.
- Path/directory helpers: `INT123_compat_catpath`, `INT123_compat_isdir`, `INT123_compat_diropen`, `INT123_compat_nextfile`, `INT123_compat_nextdir`.
- Robust I/O loops: `INT123_unintr_write`, `INT123_unintr_read`, `INT123_unintr_fwrite`.
- Optional signal wrapper: `INT123_catchsignal`.
- Key compile switches: `WANT_WIN32_UNICODE`, `WINDOWS_UWP`, `MPG123_COMPAT_MSVCRT_IO`, `NO_CATCHSIGNAL`, `DONT_CATCH_SIGNALS`, `HAVE_*`.

**Dependencies**
- Internal: `compat.h`, `wpathconv.h`, `../common/debug.h`.
- Platform APIs: POSIX (`open/read/write/stat/dirent/sigaction`) and Win32 wide-char APIs (`_wopen/_wfopen`, `FindFirstFileW`, `PathCombineW`, `PathAllocCombine` via `GetProcAddress`).

**Integration role**
- Core abstraction boundary for all higher-level mpg123 code that needs file/path/env/signal behavior without per-platform branches.
- Shared utility object between `mpg123` and `libmpg123` (explicitly noted in header comments).

**Risks**
- `INT123_unintr_write`: if `write()` returns `0` with remaining bytes, loop does not progress and can spin forever.
- Windows path combine path uses dynamic `PathAllocCombine` lookup and fallback behavior; branch differences may be hard to test uniformly.
- Directory iteration returns file/dir names only; callers must join with base path themselves.

**Study notes**
- Compare call sites to ensure all env/path strings returned here are freed by caller.
- Verify assumptions around `EAGAIN/EWOULDBLOCK` with blocking vs non-blocking descriptors.
- Trace `INT123_compat_catpath` semantics on POSIX (`/` absolute detection) vs Windows (normalization/long-path handling).

---

## `sources/gaming/wine/libs/mpg123/src/compat/compat.h`

**Purpose**
- Central compatibility header that standardizes includes, fallback constants/macros, and public prototypes for compat utilities.

**Important symbols/config**
- Numeric fallback macros: `SIZE_MAX`, `SSIZE_MAX`, `PTRDIFF_MAX`, `INT64_*`, `INT32_*`.
- Utility macros: `SATURATE_ADD`, `SATURATE_SUB`, `INT123_compat_strtok` selection.
- Windows CRT detection: `MPG123_COMPAT_MSVCRT_IO`, `MPG123_COMPAT_MSVCRT_IO_64`.
- Public API declarations for memory/string/path/file/uninterruptible I/O/signal wrappers.

**Dependencies**
- Relies heavily on generated/configured feature macros from `config.h` (`HAVE_*`, platform IDs).
- Pulls many libc/system headers conditionally; includes `../common/true.h`.

**Integration role**
- Intended as the “one-stop include” for code that should avoid direct dependence on fragile/legacy libc feature availability.
- Defines API contract implemented by `compat.c` and `compat_str.c`.

**Risks**
- Broad header surface can leak platform macro behavior globally; include order may matter in legacy code.
- `INT123_compat_strtok` maps to different implementations/prototypes by platform, which can hide subtle behavioral differences.
- Fallback max-value defines assume common integer models; generally fine, but legacy/odd toolchains are the target here.

**Study notes**
- Good entry point for understanding portability policy and expected caller ownership rules (many returned strings must be freed).
- Track how `WANT_WIN32_UNICODE` propagates through build config to see which APIs are active.

---

## `sources/gaming/wine/libs/mpg123/src/compat/compat_str.c`

**Purpose**
- Implements memory/string compatibility helpers and Windows UTF-8/UTF-16 conversion helpers.

**Important symbols/config**
- `INT123_safe_realloc`, `INT123_safer_realloc`, `INT123_strerror`, `INT123_compat_strdup`.
- Windows conversion APIs: `INT123_win32_wide_utf8`, `INT123_win32_wide_utf7`, `INT123_win32_utf8_wide` via `WideCharToMultiByte` / `MultiByteToWideChar`.
- Locale-sensitive error string path guarded by `HAVE_STRERROR_L` and `HAVE_USELOCALE`.

**Dependencies**
- `compat.h`, optional `<locale.h>`, Win32 headers when `_WIN32`/`__CYGWIN__`.

**Integration role**
- Supplies foundational helpers used by filesystem/path wrappers and other subsystems needing safe allocation and string conversion.

**Risks**
- Conversion helpers set trailing element to `'0'` / `L'0'` instead of null terminator literal; often masked by API-written terminator/calloc, but confusing and error-prone.
- `INT123_safer_realloc` frees original pointer on failure by design; callers must not assume old pointer remains valid.

**Study notes**
- Audit all callers of `INT123_safer_realloc` for correct assignment pattern (`ptr = ...`) to avoid use-after-free.
- Validate Windows conversion behavior on invalid UTF-8 and empty strings.

---

## `sources/gaming/wine/libs/mpg123/src/compat/wpathconv.h`

**Purpose**
- Internal static helper fragment for UTF-8 POSIX-like path ↔ wide Win32 path conversion and long-path (`\\?\`) handling.

**Important symbols/config**
- `u2wpath`, `w2upath`, `wpath_need_elongation`, `wlongpath`, `u2wlongpath`.
- Conditional behavior split by `WANT_WIN32_UNICODE` and `WINDOWS_UWP`.

**Dependencies**
- Requires conversion functions declared in `compat.h` and Win32 path helpers (`PathIsRelativeW`, `PathIsUNCW`).
- Included directly into compat sources (not standalone compilation unit).

**Integration role**
- Provides the path normalization layer used by `INT123_compat_open/fopen/catpath/isdir` and directory traversal for Windows Unicode support and long-path compatibility.

**Risks**
- `wlongpath` allocation expression `malloc(len+1*sizeof(wchar_t))` is precedence-sensitive and likely under-allocates (`len + sizeof(wchar_t)` bytes) instead of `(len+1)*sizeof(wchar_t)`.
- Heavy allocate/copy strategy is intentional but increases churn and lifetime-management burden.
- Behavior diverges under `WINDOWS_UWP` fallback branch (reduced helper set), so feature parity may differ.

**Study notes**
- This file is a high-value audit target: path correctness, long-path prefixes, UNC conversion, and memory sizing.
- Because helpers are `static` in a header, each includer gets its own copy; check for duplicated logic drift if split evolves.

