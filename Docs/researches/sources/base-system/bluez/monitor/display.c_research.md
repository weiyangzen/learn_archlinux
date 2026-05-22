# Research: sources/base-system/bluez/monitor/display.c

## Purpose
Terminal/pager presentation utility for monitor output, including color policy and pager subprocess control.

## Important Symbols / Config
- Globals:
- `default_pager_num_columns` (fallback width), `setting_monitor_color`, `pager_pid`.
- Policy APIs: `set_monitor_color()`, `use_color()`, `set_default_pager_num_columns()`, `num_columns()`.
- Pager lifecycle: `open_pager()`, `close_pager()`.
- Uses `LESS=FRSX` and supports `$PAGER` override.

## Dependencies
- POSIX process/signal/ioctl primitives, `display.h` macros and color enum.

## Integration Role
- Shared formatting layer consumed by all decoders via print macros in `display.h`.
- Improves readability for long traces by piping to pager when stdout is interactive.

## Risks
- Global cached color/column values can become stale if terminal context changes during runtime.
- Pager forking/dup2 path can fail and silently degrade to direct stdout.

## Study Notes
- `use_color()` auto-enables colors when piping through pager (`pager_pid > 0`), not only TTY direct output.
