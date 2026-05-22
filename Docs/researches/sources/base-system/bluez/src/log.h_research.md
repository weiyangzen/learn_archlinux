# Research: `sources/base-system/bluez/src/log.h`

## Purpose
Declares logging APIs and defines debug/error convenience macros used throughout bluetoothd sources.

## Important Symbols
- Function declarations with printf-format attributes for compile-time checking.
- `struct btd_debug_desc` and debug flags (`BTD_DEBUG_FLAG_*`) for section-based debug metadata.
- Macros:
  - `DBG_IDX` registers a per-file descriptor in `__debug` section and conditionally logs.
  - `DBG`, `error`, `warn` add file/function context.

## Dependencies
Requires `stdint.h`, `stdbool.h`; runtime implementation provided by `log.c`.

## Integration Role
Defines the standard tracing and error-reporting style for BlueZ daemon code.

## Risks
Macro-heavy interface can obscure control flow and side effects if used in complex expressions.

## Study Notes
`DBG_IDX` is the key mechanism connecting static callsites to runtime filter toggles.
