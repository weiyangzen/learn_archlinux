# Research: sources/base-system/bluez/src/backtrace.c

## Purpose
Optional diagnostic backtrace helper with symbol/source resolution via elfutils, plus assertion reporting integration.

## Important symbols/config
- Feature guard: `HAVE_BACKTRACE_SUPPORT`.
- Init warm-up: `btd_backtrace_init()` pre-invokes `backtrace()` to avoid non-signal-safe allocator behavior later.
- Capture/report: `btd_backtrace(uint16_t index)` logs stack frames with module/symbol/source line when available.
- Assertion sink: `btd_assertion_message_expr` logs failure and triggers backtrace.

## Dependencies
- `execinfo.h` and `elfutils/libdwfl.h` when enabled; BlueZ logging API (`btd_error`).

## Integration role
- Used as a low-level diagnostic utility by assertion macro wrapper in header and potentially panic/error paths.

## Risks
- Diagnostic-only code still depends on dynamic symbol resolution; if broken, failure visibility degrades.
- Requires compile-time support; behavior differs between builds.

## Study notes
- Verify build config paths where `HAVE_BACKTRACE_SUPPORT` is disabled to ensure graceful no-op behavior.
