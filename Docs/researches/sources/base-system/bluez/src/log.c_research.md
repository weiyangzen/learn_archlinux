# Research: `sources/base-system/bluez/src/log.c`

## Purpose
Implements daemon logging wrappers that mirror messages to syslog and BlueZ monitor logging, and configures runtime debug filtering.

## Important Symbols
- Public log APIs: `info`, `btd_log`, `btd_error`, `btd_warn`, `btd_info`, `btd_debug`.
- Debug descriptor section toggling:
  - `__btd_enable_debug(start, stop)`
  - `__btd_toggle_debug()`
- Lifecycle:
  - `__btd_log_init(debug, detach)` initializes split debug patterns and opens syslog/monitor.
  - `__btd_log_cleanup()` closes resources.

## Dependencies
- Syslog, GLib pattern matching, BlueZ shared logger (`bt_log_*`).
- Linker section symbols `__start___debug` / `__stop___debug`.

## Integration Role
Centralizes daemon observability and debug-on-demand behavior used across all `DBG`/`error` macros.

## Risks
- Pattern-based debug enabling depends on `__FILE__` matches; refactors can silently change debug selection behavior.
- Toggle path only sets print bit; no runtime disable path.

## Study Notes
Understand with `log.h` macros together; section-based descriptors are populated by each `DBG` callsite.
