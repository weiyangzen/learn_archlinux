# Research: sources/base-system/bluez/gobex/gobex-debug.h

## Purpose
Defines debug categories and lightweight logging/hex-dump helpers for the gobex subsystem.

## Important symbols/config
- Debug mask bits:
  - `G_OBEX_DEBUG_ERROR`, `COMMAND`, `TRANSFER`, `HEADER`, `PACKET`, `DATA`, `APPARAM`.
- Global flag:
  - `extern guint gobex_debug;`
- Macro logger:
  - `g_obex_debug(level, format, ...)` -> `g_log("gobex", G_LOG_LEVEL_DEBUG, ...)`.
- Inline dumper:
  - `g_obex_dump(level, prefix, buf, len)` prints offset + hex + ASCII rows.

## Dependencies
- GLib logging/types.
- stdio/ctype for dump output.

## Integration role
- Included broadly across `gobex*.c` for runtime tracing.
- Enables protocol-level observability without hard dependency on external tracing framework.

## Risks
- `g_obex_dump()` uses `printf` directly (not `g_log`), so output channel differs from structured logs.
- Macro form is not wrapped in `do { } while (0)`, so callers rely on careful statement usage.

## Study notes
- Debug behavior is centrally controlled by `gobex_debug` and `GOBEX_DEBUG` env parsing in `gobex.c`.
