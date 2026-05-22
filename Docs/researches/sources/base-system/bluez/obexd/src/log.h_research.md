# Research: sources/base-system/bluez/obexd/src/log.h

## Purpose
Declares logging APIs and defines the `DBG` macro infrastructure that registers per-callsite debug descriptors.

## Important symbols/config
- Public log APIs: `info`, `error`, `obex_debug`, init/cleanup/enable functions.
- `struct obex_debug_desc` with flags (`OBEX_DEBUG_FLAG_PRINT`).
- `DBG(fmt, ...)` places static descriptor in `__debug` ELF section and logs when enabled.

## Dependencies
- GCC/clang attributes (`format`, `section`, `aligned`, `used`).
- Runtime toggling via `log.c` section scanning.

## Integration role
Provides compile-time instrumentation points used by nearly all source modules for selective debug output.

## Risks
- Section/attribute behavior is toolchain and linker dependent.
- `__FILE__` strings can vary with build path style, affecting pattern matching.

## Study notes
- Macro keeps debug runtime cost low when flags are not set.
