# Research: sources/multimedia/libcamera/include/android/system/core/include/android/log.h

Source group: `group-025356-20e77e883bc7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/include/android/system/core/include/android/log.h`

### Purpose
Stable NDK-facing C header for Android native logging APIs (`liblog`), enabling components to emit logcat-visible messages with priority/tag/text, plus fatal assertions.

### Important symbols / configuration
- `android_LogPriority` enum:
  - `ANDROID_LOG_UNKNOWN` .. `ANDROID_LOG_FATAL`
  - `ANDROID_LOG_DEFAULT` and `ANDROID_LOG_SILENT` are specifically noted for min-priority control contexts.
- Core APIs:
  - `__android_log_write(int prio, const char *tag, const char *text)`
  - `__android_log_print(int prio, const char *tag, const char *fmt, ...)`
  - `__android_log_vprint(int prio, const char *tag, const char *fmt, va_list ap)`
  - `__android_log_assert(const char *cond, const char *tag, const char *fmt, ...)` (`noreturn`)
- Compiler format-safety attributes:
  - GCC `format(printf|gnu_printf, 3, 4)` for variadic functions.
  - `__USE_MINGW_ANSI_STDIO` branch adjusts format checker on MinGW.
- C/C++ boundary handling via `extern "C"` guards.

### Dependencies
- Standard: `<stdarg.h>` for `va_list`.
- Runtime contract: implementations must exist in `/system/lib/liblog.so`.

### Integration role
- Acts as ABI-stable interface layer for native modules (including third-party binaries) to Android logging.
- In this repo path (`libcamera` vendored Android headers), likely used to preserve Android compatibility when building camera/media components across environments/toolchains.

### Risks / constraints
- Header explicitly declares ABI freeze rules:
  - do not change enums/signatures/constants/struct layouts.
- Excessive logging can degrade performance and evict useful logs from small circular buffers.
- Message truncation is implementation-limited; newline behavior is auto-managed.
- Misuse of `__android_log_assert` will terminate process (intentional fatal path).

### Study notes
- Treat as platform contract, not project-owned API design surface.
- For call-site audits, focus on:
  - correct priority usage,
  - safe format strings/args,
  - avoiding verbose logs in production paths,
  - fatal assertion usage only for non-recoverable invariants.

