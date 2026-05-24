# Research: sources/base-system/curl/src/toolx/tool_time.c

Source group: `group-001372-eeeaf011d663`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/curl/src/toolx/tool_time.c`

**Purpose**
- Provides `toolx_localtime()`, a portability wrapper around platform-specific local time conversion APIs.
- Centralizes all `localtime*` usage so other curl tool code avoids direct, non-portable/thread-safety-sensitive calls.

**Important symbols / configuration**
- `CURLcode toolx_localtime(time_t intime, struct tm *store)`
  - Returns `CURLE_OK` on success.
  - Returns `CURLE_BAD_FUNCTION_ARGUMENT` on conversion failure.
- Compile-time branching:
  - `_WIN32`: uses `localtime_s(store, &intime)` (thread-safe).
  - `HAVE_LOCALTIME_R`: uses `localtime_r(&intime, store)` (thread-safe).
  - Fallback: `localtime(&intime)` then copies result into `*store` (not thread-safe).
- MinGW compatibility block:
  - For old MinGW-w64 (`__MINGW32__` and `__MINGW64_VERSION_MAJOR <= 3`), maps `localtime_s` to `_localtime32_s` or `_localtime64_s` based on `_USE_32BIT_TIME_T`.

**Dependencies**
- Header: `toolx/tool_time.h`.
- Pulls platform and type definitions from `curl_setup.h` via header.
- Relies on CRT/POSIX time functions: `localtime_s`, `localtime_r`, `localtime`.

**Integration role**
- Low-level utility in `toolx` layer for curl command-line tool code.
- Enforces a single API (`toolx_localtime`) for local-time conversion and error normalization to `CURLcode`.

**Risks**
- Fallback `localtime()` path is explicitly not thread-safe; concurrent usage on platforms lacking `localtime_r` can race.
- Behavior depends on compile-time feature detection/macros; misconfigured build flags could pick a less-safe path.
- Time-width differences on older MinGW (`32-bit time_t` path) may affect dates outside 32-bit range.

**Study notes**
- This file is a “portability choke point”: audit here when investigating time conversion bugs across OS/toolchains.
- `checksrc` suppression indicates `localtime` is intentionally allowed only in this isolated fallback.

---

## FILE: `sources/base-system/curl/src/toolx/tool_time.h`

**Purpose**
- Declares the portable local-time wrapper API for tool-side code.

**Important symbols / configuration**
- Include guard: `HEADER_TOOLX_TOOL_TIME_H`.
- Includes `curl_setup.h` for `CURLcode`, `time_t`, and `struct tm` prerequisites.
- Declaration: `CURLcode toolx_localtime(time_t intime, struct tm *store);`

**Dependencies**
- Direct dependency on curl’s setup/config header (`curl_setup.h`).
- Indirectly ties callers to time/CURL types.

**Integration role**
- Public interface for `tool_time.c` within the curl tool source tree.
- Encourages consistent error handling (`CURLcode`) instead of raw libc return conventions.

**Risks**
- Minimal; correctness risk is mainly in implementation file and caller handling of `store` and return code.

**Study notes**
- Good entry point to trace all tool-side local time usage: find references to `toolx_localtime` to map call sites and threading contexts.

